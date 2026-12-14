/*{
	"DESCRIPTION": "Light Refractions - dark, sparse, fibrous crumpled-foil light-refraction shader for acoustic/ambient sets. A ridged-noise crease field (not smooth liquid noise) lit by a slowly rotating directional light, masked by a large-scale coverage field so most of the frame stays true black. Duotone base color with a contrasting streak-highlight accent color. Inspired by Sunday Screens' Light Refractions worship visual pack. Params are prefixed lr_ so this single engine can be aliased to song-specific TouchOSC pages (e.g. map lr_speed to a song1 page fader, lr_colorPrimary to another, etc).",
	"CREDIT": "Pradeep Kumar Live / Resolume ISF Studio",
	"CATEGORIES": ["Generator", "Ambient", "Duotone"],
	"INPUTS": [
		{
			"NAME": "lr_speed",
			"TYPE": "float",
			"DEFAULT": 0.15,
			"MIN": 0.0,
			"MAX": 0.6
		},
		{
			"NAME": "lr_lightSpeed",
			"TYPE": "float",
			"DEFAULT": 0.08,
			"MIN": 0.0,
			"MAX": 0.5
		},
		{
			"NAME": "lr_scale",
			"TYPE": "float",
			"DEFAULT": 1.6,
			"MIN": 0.5,
			"MAX": 4.0
		},
		{
			"NAME": "lr_warp",
			"TYPE": "float",
			"DEFAULT": 0.8,
			"MIN": 0.0,
			"MAX": 2.5
		},
		{
			"NAME": "lr_coverage",
			"TYPE": "float",
			"DEFAULT": 0.5,
			"MIN": 0.0,
			"MAX": 1.0
		},
		{
			"NAME": "lr_colorBg",
			"TYPE": "color",
			"DEFAULT": [0.015, 0.015, 0.02, 1.0]
		},
		{
			"NAME": "lr_colorPrimary",
			"TYPE": "color",
			"DEFAULT": [0.42, 0.48, 0.58, 1.0]
		},
		{
			"NAME": "lr_colorAccent",
			"TYPE": "color",
			"DEFAULT": [1.0, 0.78, 0.45, 1.0]
		},
		{
			"NAME": "lr_brightness",
			"TYPE": "float",
			"DEFAULT": 1.0,
			"MIN": 0.0,
			"MAX": 2.0
		},
		{
			"NAME": "lr_diffuseAmount",
			"TYPE": "float",
			"DEFAULT": 0.5,
			"MIN": 0.0,
			"MAX": 1.5
		},
		{
			"NAME": "lr_specAmount",
			"TYPE": "float",
			"DEFAULT": 0.85,
			"MIN": 0.0,
			"MAX": 2.0
		},
		{
			"NAME": "lr_specPower",
			"TYPE": "float",
			"DEFAULT": 32.0,
			"MIN": 4.0,
			"MAX": 64.0
		},
		{
			"NAME": "lr_contrast",
			"TYPE": "float",
			"DEFAULT": 1.25,
			"MIN": 0.4,
			"MAX": 2.5
		},
		{
			"NAME": "lr_vignette",
			"TYPE": "float",
			"DEFAULT": 0.75,
			"MIN": 0.0,
			"MAX": 1.5
		}
	]
}*/

float hash21(vec2 p) {
	p = fract(p * vec2(123.34, 456.21));
	p += dot(p, p + 45.32);
	return fract(p.x * p.y);
}

mat2 rot2(float a) {
	float c = cos(a);
	float s = sin(a);
	return mat2(c, -s, s, c);
}

float valueNoise(vec2 p) {
	vec2 i = floor(p);
	vec2 f = fract(p);
	float a = hash21(i);
	float b = hash21(i + vec2(1.0, 0.0));
	float c = hash21(i + vec2(0.0, 1.0));
	float d = hash21(i + vec2(1.0, 1.0));
	vec2 u = f * f * (3.0 - 2.0 * f);
	return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}

float fbm(vec2 p) {
	float sum = 0.0;
	float amp = 0.5;
	mat2 m = rot2(0.5);
	for (int i = 0; i < 5; i++) {
		sum += amp * valueNoise(p);
		p = m * p * 2.02;
		amp *= 0.5;
	}
	return sum;
}

float ridgedNoise(vec2 p) {
	float n = valueNoise(p);
	n = 1.0 - abs(n * 2.0 - 1.0);
	return n * n;
}

float ridgedFbm(vec2 p) {
	float sum = 0.0;
	float amp = 0.5;
	mat2 m = rot2(0.5);
	for (int i = 0; i < 5; i++) {
		sum += amp * ridgedNoise(p);
		p = m * p * 2.05;
		amp *= 0.52;
	}
	return sum;
}

float foilHeight(vec2 p, float t) {
	vec2 driftA = vec2(t * 0.6, -t * 0.35);
	vec2 driftB = vec2(-t * 0.45, t * 0.5);
	vec2 q = vec2(fbm(p + driftA), fbm(p + driftA + vec2(3.7, 1.2)));
	vec2 r = vec2(
		fbm(p + lr_warp * q + driftB),
		fbm(p + lr_warp * q + driftB + vec2(5.1, 2.6))
	);
	return ridgedFbm(p + lr_warp * r);
}

vec3 foilNormal(vec2 p, float t, float eps) {
	float hL = foilHeight(p - vec2(eps, 0.0), t);
	float hR = foilHeight(p + vec2(eps, 0.0), t);
	float hD = foilHeight(p - vec2(0.0, eps), t);
	float hU = foilHeight(p + vec2(0.0, eps), t);
	float dHdx = (hR - hL) / (2.0 * eps);
	float dHdy = (hU - hD) / (2.0 * eps);
	return normalize(vec3(-dHdx, -dHdy, 0.45));
}

void main() {
	vec2 aspectUv = (isf_FragNormCoord - 0.5) * vec2(RENDERSIZE.x / RENDERSIZE.y, 1.0) + 0.5;

	float t = TIME * lr_speed;
	vec2 p = (aspectUv - 0.5) * lr_scale * 3.0;

	vec3 N = foilNormal(p, t, 0.008);

	float lightAngle = TIME * lr_lightSpeed;
	vec3 L = normalize(vec3(cos(lightAngle), sin(lightAngle) * 0.6, 0.5));

	float diffuse = max(dot(N, L), 0.0);
	float diffuseShaped = smoothstep(0.1, 0.9, diffuse);
	float spec = pow(diffuse, lr_specPower);

	float macroField = fbm(p * 0.18 + vec2(t * 0.05, -t * 0.04));
	float edge = 1.0 - clamp(lr_coverage, 0.0, 1.0);
	float macro = smoothstep(edge - 0.22, edge + 0.22, macroField);

	vec3 col = mix(lr_colorBg.rgb, lr_colorPrimary.rgb, diffuseShaped * lr_diffuseAmount * macro);
	col += lr_colorAccent.rgb * spec * lr_specAmount * macro;

	float d = length(aspectUv - 0.5);
	float vig = smoothstep(0.9, 0.2, d);
	col *= mix(1.0, vig, clamp(lr_vignette, 0.0, 1.0));

	col *= lr_brightness;
	col = pow(max(col, vec3(0.0)), vec3(lr_contrast));

	gl_FragColor = vec4(col, 1.0);
}
