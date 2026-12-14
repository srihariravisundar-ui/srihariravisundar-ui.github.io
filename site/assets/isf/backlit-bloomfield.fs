/*{
	"CATEGORIES": ["Generator", "Organic"],
	"DESCRIPTION": "Original procedural flowering meadow band - petal-shaped blooms in drifting color patches, backlit, with wind sway. For LED backdrop use.",
	"CREDIT": "custom",
	"ISFVSN": "2",
	"INPUTS": [
		{ "NAME": "density",     "TYPE": "float", "DEFAULT": 0.55, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "bloomSize",   "TYPE": "float", "DEFAULT": 0.45, "MIN": 0.1,  "MAX": 1.0 },
		{ "NAME": "petalDetail", "TYPE": "float", "DEFAULT": 5.0,  "MIN": 3.0,  "MAX": 9.0 },
		{ "NAME": "driftSpeed",  "TYPE": "float", "DEFAULT": 0.12, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "swayAmount",  "TYPE": "float", "DEFAULT": 0.35, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "swaySpeed",   "TYPE": "float", "DEFAULT": 0.6,  "MIN": 0.05, "MAX": 3.0 },
		{ "NAME": "patchScale",  "TYPE": "float", "DEFAULT": 1.4,  "MIN": 0.4,  "MAX": 4.0 },
		{ "NAME": "bandAngle",   "TYPE": "float", "DEFAULT": 0.35, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "bandWidth",   "TYPE": "float", "DEFAULT": 0.55, "MIN": 0.05, "MAX": 1.0 },
		{ "NAME": "bandFeather", "TYPE": "float", "DEFAULT": 0.12, "MIN": 0.01, "MAX": 0.4 },
		{ "NAME": "glow",        "TYPE": "float", "DEFAULT": 0.5,  "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "meadowColor", "TYPE": "color", "DEFAULT": [0.09, 0.22, 0.07, 1.0] },
		{ "NAME": "voidColor",   "TYPE": "color", "DEFAULT": [0.01, 0.01, 0.015, 1.0] },
		{ "NAME": "warmColor",   "TYPE": "color", "DEFAULT": [0.85, 0.22, 0.14, 1.0] },
		{ "NAME": "coolColor",   "TYPE": "color", "DEFAULT": [0.30, 0.26, 0.70, 1.0] },
		{ "NAME": "paleColor",   "TYPE": "color", "DEFAULT": [0.95, 0.90, 0.78, 1.0] }
	]
}*/

// ---------- hashing / noise ----------
vec2 hash2(vec2 p) {
	p = vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)));
	return fract(sin(p) * 43758.5453123);
}
float hash1(vec2 p) {
	return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453);
}
float valueNoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	vec2 u = f * f * (3.0 - 2.0 * f);
	float a = hash1(i);
	float b = hash1(i + vec2(1.0, 0.0));
	float c = hash1(i + vec2(0.0, 1.0));
	float d = hash1(i + vec2(1.0, 1.0));
	return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}
float fbm(vec2 p) {
	float v = 0.0;
	float amp = 0.5;
	for (int i = 0; i < 4; i++) {
		v += amp * valueNoise(p);
		p *= 2.02;
		amp *= 0.5;
	}
	return v;
}

// ---------- nearest bloom point (with sway baked in) ----------
float bloomCell(vec2 p, float t, out vec2 localVec, out float idHash, out float sizeJitter, out float spawn) {
	vec2 ip = floor(p);
	vec2 fp = fract(p);
	float minDist = 8.0;
	vec2 bestId = vec2(0.0);

	for (int y = -1; y <= 1; y++) {
		for (int x = -1; x <= 1; x++) {
			vec2 neighbor = vec2(float(x), float(y));
			vec2 id = ip + neighbor;
			vec2 rnd = hash2(id);
			vec2 sway = swayAmount * 0.4 * vec2(
				sin(t * swaySpeed + hash1(id) * 6.2831),
				cos(t * swaySpeed * 1.3 + hash1(id + 5.1) * 6.2831)
			);
			vec2 pt = neighbor + rnd + sway - fp;
			float d = length(pt);
			if (d < minDist) {
				minDist = d;
				bestId = id;
			}
		}
	}

	vec2 rnd = hash2(bestId);
	vec2 sway = swayAmount * 0.4 * vec2(
		sin(t * swaySpeed + hash1(bestId) * 6.2831),
		cos(t * swaySpeed * 1.3 + hash1(bestId + 5.1) * 6.2831)
	);
	localVec = (bestId - ip) + rnd + sway - fp;
	idHash = hash1(bestId + 17.0);
	sizeJitter = mix(0.55, 1.5, rnd.x);
	spawn = hash1(bestId + 91.0);
	return minDist;
}

// petal-lobed flower silhouette
float flowerShape(vec2 localVec, float baseRadius, float rot) {
	float d = length(localVec);
	float ang = atan(localVec.y, localVec.x) - rot;
	float lobe = 0.55 + 0.45 * cos(petalDetail * ang);
	float r = baseRadius * lobe;
	return 1.0 - smoothstep(r * 0.55, r, d);
}

void main() {
	vec2 uv = isf_FragNormCoord;
	vec2 aspectUV = uv;
	aspectUV.x *= RENDERSIZE.x / RENDERSIZE.y;

	float t = TIME * driftSpeed;

	// --- organic, wavy band boundary (wind-warped diagonal) ---
	vec2 warp = vec2(
		fbm(aspectUV * 1.1 + vec2(t * 0.5, 11.0)) - 0.5,
		fbm(aspectUV * 1.1 + vec2(31.0, t * 0.4)) - 0.5
	) * 0.22;
	vec2 warpedUV = aspectUV + warp;

	float ang = (bandAngle - 0.5) * 3.14159 * 0.6;
	vec2 dir = vec2(cos(ang), sin(ang));
	float bandCoord = dot(warpedUV - vec2(0.0, 0.5), vec2(-dir.y, dir.x));
	float halfWidth = bandWidth * 0.6;
	float band = 1.0 - smoothstep(halfWidth - bandFeather, halfWidth + bandFeather, abs(bandCoord));
	band = clamp(band, 0.0, 1.0);

	// meadow base texture
	float grassTex = fbm(aspectUV * 7.0 + vec2(t * 0.6, 0.0));
	vec3 grass = meadowColor.rgb * (0.7 + 0.5 * grassTex);
	vec3 col = mix(voidColor.rgb, grass, band);

	// --- color patches (large-scale, drifting) so blooms cluster by hue ---
	float patchN = fbm(aspectUV * patchScale + vec2(t * 0.35, t * 0.1));
	vec3 patchColorA = mix(warmColor.rgb, paleColor.rgb, smoothstep(0.35, 0.55, patchN));
	vec3 regionColor = mix(patchColorA, coolColor.rgb, smoothstep(0.6, 0.8, patchN));

	// --- bloom field ---
	float cellScale = mix(7.0, 13.0, density);
	vec2 driftUV = aspectUV * cellScale + vec2(t * 1.1, t * 0.25);

	vec2 localVec;
	float idHash, sizeJitter, spawn;
	float cellDist = bloomCell(driftUV, t, localVec, idHash, sizeJitter, spawn);
	localVec /= cellScale; // back to screen-ish scale so radius reads consistently

	float presence = step(spawn, mix(0.35, 0.95, density));
	presence *= smoothstep(-0.15, 0.3, band);

	float baseRadius = bloomSize * 0.09 * sizeJitter;
	float rot = idHash * 6.2831;

	float petal = flowerShape(localVec, baseRadius, rot) * presence;
	float core = (1.0 - smoothstep(0.0, baseRadius * 0.32, length(localVec))) * presence;
	float halo = (1.0 - smoothstep(0.0, baseRadius * (2.2 + glow * 2.0), length(localVec))) * presence;

	// slight per-flower color variation within its patch color
	vec3 bloomColor = mix(regionColor, paleColor.rgb, idHash * 0.25);

	col += bloomColor * halo * glow * 0.45;
	col = mix(col, bloomColor, petal);
	col = mix(col, paleColor.rgb * 1.25, core * 0.85);

	// gentle backlight lift near top of the band
	float lift = smoothstep(0.0, 1.0, uv.y) * 0.06;
	col += lift * mix(warmColor.rgb, coolColor.rgb, 0.5) * band;

	gl_FragColor = vec4(col, 1.0);
}
