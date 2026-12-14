/*{
	"CATEGORIES": ["Generator", "3D", "Ambient"],
	"DESCRIPTION": "Raymarched glowing orb drifting in volumetric fog. Analytic sphere + 3D-noise fog raymarch. Heavier than 2D generators - good GPU benchmark.",
	"CREDIT": "custom",
	"ISFVSN": "2",
	"INPUTS": [
		{ "NAME": "orbRadius",     "TYPE": "float", "DEFAULT": 1.0,  "MIN": 0.3, "MAX": 2.0 },
		{ "NAME": "glowStrength",  "TYPE": "float", "DEFAULT": 0.9,  "MIN": 0.0, "MAX": 2.0 },
		{ "NAME": "fogDensity",    "TYPE": "float", "DEFAULT": 0.35, "MIN": 0.0, "MAX": 1.0 },
		{ "NAME": "driftSpeed",    "TYPE": "float", "DEFAULT": 0.15, "MIN": 0.0, "MAX": 1.0 },
		{ "NAME": "camOrbitSpeed", "TYPE": "float", "DEFAULT": 0.05, "MIN": 0.0, "MAX": 0.5 },
		{ "NAME": "camDist",       "TYPE": "float", "DEFAULT": 4.5,  "MIN": 2.0, "MAX": 9.0 },
		{ "NAME": "lightElev",     "TYPE": "float", "DEFAULT": 0.6,  "MIN": 0.0, "MAX": 1.5 },
		{ "NAME": "lightAzim",     "TYPE": "float", "DEFAULT": 1.0,  "MIN": 0.0, "MAX": 6.28 },
		{ "NAME": "orbColor",  "TYPE": "color", "DEFAULT": [0.95, 0.75, 0.45, 1.0] },
		{ "NAME": "fogColor",  "TYPE": "color", "DEFAULT": [0.20, 0.14, 0.30, 1.0] },
		{ "NAME": "bgColor",   "TYPE": "color", "DEFAULT": [0.01, 0.01, 0.02, 1.0] }
	]
}*/

// ---------- 3D hash / noise / fbm ----------
float hash3(vec3 p) {
	p = fract(p * 0.3183 + vec3(0.1, 0.2, 0.3));
	p *= 17.0;
	return fract(p.x * p.y * p.z * (p.x + p.y + p.z));
}

float noise3(vec3 p) {
	vec3 i = floor(p);
	vec3 f = fract(p);
	f = f * f * (3.0 - 2.0 * f);

	float n000 = hash3(i + vec3(0.0, 0.0, 0.0));
	float n100 = hash3(i + vec3(1.0, 0.0, 0.0));
	float n010 = hash3(i + vec3(0.0, 1.0, 0.0));
	float n110 = hash3(i + vec3(1.0, 1.0, 0.0));
	float n001 = hash3(i + vec3(0.0, 0.0, 1.0));
	float n101 = hash3(i + vec3(1.0, 0.0, 1.0));
	float n011 = hash3(i + vec3(0.0, 1.0, 1.0));
	float n111 = hash3(i + vec3(1.0, 1.0, 1.0));

	float nx00 = mix(n000, n100, f.x);
	float nx10 = mix(n010, n110, f.x);
	float nx01 = mix(n001, n101, f.x);
	float nx11 = mix(n011, n111, f.x);

	float nxy0 = mix(nx00, nx10, f.y);
	float nxy1 = mix(nx01, nx11, f.y);

	return mix(nxy0, nxy1, f.z);
}

float fbm3(vec3 p) {
	float v = 0.0;
	float amp = 0.5;
	for (int i = 0; i < 4; i++) {
		v += amp * noise3(p);
		p *= 2.0;
		amp *= 0.5;
	}
	return v;
}

// ---------- ray / sphere ----------
// returns near hit distance, or -1.0 if no hit
float sphereHit(vec3 ro, vec3 rd, vec3 center, float r) {
	vec3 oc = ro - center;
	float b = dot(oc, rd);
	float c = dot(oc, oc) - r * r;
	float h = b * b - c;
	if (h < 0.0) return -1.0;
	h = sqrt(h);
	float tNear = -b - h;
	if (tNear > 0.0) return tNear;
	float tFar = -b + h;
	if (tFar > 0.0) return tFar;
	return -1.0;
}

void main() {
	vec2 uv = (isf_FragNormCoord - 0.5);
	uv.x *= RENDERSIZE.x / RENDERSIZE.y;

	float t = TIME;

	// --- camera: slow orbit around origin ---
	float camAngle = t * camOrbitSpeed;
	vec3 ro = vec3(sin(camAngle) * camDist, 0.6, cos(camAngle) * camDist);
	vec3 target = vec3(0.0, 0.15, 0.0);

	vec3 fwd = normalize(target - ro);
	vec3 right = normalize(cross(fwd, vec3(0.0, 1.0, 0.0)));
	vec3 up = cross(right, fwd);
	vec3 rd = normalize(fwd * 1.6 + uv.x * right + uv.y * up);

	// --- orb: slow vertical bob ---
	vec3 orbCenter = vec3(0.0, sin(t * driftSpeed) * 0.3, 0.0);

	// --- light direction ---
	vec3 lightDir = normalize(vec3(
		cos(lightAzim) * cos(lightElev),
		sin(lightElev),
		sin(lightAzim) * cos(lightElev)
	));

	float hitDist = sphereHit(ro, rd, orbCenter, orbRadius);
	float maxDist = 14.0;
	float marchLimit = (hitDist > 0.0) ? hitDist : maxDist;

	// --- volumetric fog raymarch (front to back) ---
	vec3 fogAccum = vec3(0.0);
	float fogAlpha = 0.0;
	const int STEPS = 32;
	float stepSize = marchLimit / float(STEPS);

	for (int i = 0; i < STEPS; i++) {
		float dist = (float(i) + 0.5) * stepSize;
		if (dist >= marchLimit) break;
		vec3 p = ro + rd * dist;

		vec3 samplePos = p * 0.6 + vec3(0.0, -t * driftSpeed * 0.4, t * 0.05);
		float n = fbm3(samplePos);
		float density = smoothstep(0.35, 0.9, n) * fogDensity;

		// crude in-scatter toward light
		float lightSample = fbm3(p * 0.6 + lightDir * 0.3 + vec3(0.0, -t * driftSpeed * 0.4, t * 0.05));
		float scatter = smoothstep(0.6, 0.2, lightSample);
		vec3 litFog = mix(fogColor.rgb, orbColor.rgb, scatter * 0.5);

		float absorb = density * stepSize * 0.9;
		fogAccum += (1.0 - fogAlpha) * litFog * absorb;
		fogAlpha += (1.0 - fogAlpha) * absorb;
		fogAlpha = clamp(fogAlpha, 0.0, 1.0);
	}

	vec3 col = mix(bgColor.rgb, fogAccum, 1.0);
	col = bgColor.rgb * (1.0 - fogAlpha) + fogAccum;

	// --- shade the orb if hit ---
	if (hitDist > 0.0 && hitDist < maxDist) {
		vec3 hitPoint = ro + rd * hitDist;
		vec3 normal = normalize(hitPoint - orbCenter);
		float diffuse = max(dot(normal, lightDir), 0.0);
		float fresnel = pow(1.0 - max(dot(normal, -rd), 0.0), 3.0);

		vec3 shaded = orbColor.rgb * (0.25 + 0.85 * diffuse);
		shaded += orbColor.rgb * fresnel * (0.8 + glowStrength * 0.6);

		col = mix(shaded, col, fogAlpha * 0.6);
	}

	// --- soft halo around the orb, visible even where the ray misses it ---
	vec3 toCenter = orbCenter - ro;
	float axisDist = length(toCenter - dot(toCenter, rd) * rd);
	float haloMask = (hitDist > 0.0) ? 0.0 : 1.0;
	float halo = exp(-axisDist * axisDist * 2.2) * glowStrength * haloMask;
	col += orbColor.rgb * halo * 0.6;

	// gentle vignette
	float vig = smoothstep(1.2, 0.3, length(uv));
	col *= mix(0.75, 1.0, vig);

	gl_FragColor = vec4(col, 1.0);
}
