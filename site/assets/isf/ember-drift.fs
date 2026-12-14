/*{
	"CATEGORIES": ["Generator", "Ambient"],
	"DESCRIPTION": "Ember Drift - slow rising embers in a warm dark field, with a gentle breathing pulse. For acoustic-set LED backdrop use.",
	"CREDIT": "custom",
	"ISFVSN": "2",
	"INPUTS": [
		{ "NAME": "emberDensity",  "TYPE": "float", "DEFAULT": 0.45, "MIN": 0.05, "MAX": 1.0 },
		{ "NAME": "particleSize",  "TYPE": "float", "DEFAULT": 0.35, "MIN": 0.05, "MAX": 1.0 },
		{ "NAME": "riseSpeed",     "TYPE": "float", "DEFAULT": 0.06, "MIN": 0.0,  "MAX": 0.5 },
		{ "NAME": "swayAmount",    "TYPE": "float", "DEFAULT": 0.4,  "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "breatheSpeed",  "TYPE": "float", "DEFAULT": 0.15, "MIN": 0.02, "MAX": 1.0 },
		{ "NAME": "breatheAmount", "TYPE": "float", "DEFAULT": 0.25, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "coolFraction",  "TYPE": "float", "DEFAULT": 0.15, "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "glow",          "TYPE": "float", "DEFAULT": 0.6,  "MIN": 0.0,  "MAX": 1.0 },
		{ "NAME": "bgColor",       "TYPE": "color", "DEFAULT": [0.02, 0.012, 0.01, 1.0] },
		{ "NAME": "warmColor",     "TYPE": "color", "DEFAULT": [0.95, 0.45, 0.12, 1.0] },
		{ "NAME": "coolColor",     "TYPE": "color", "DEFAULT": [0.25, 0.35, 0.65, 1.0] }
	]
}*/

float hash1(vec2 p) {
	return fract(sin(dot(p, vec2(41.3, 289.1))) * 43758.5453);
}
vec2 hash2(vec2 p) {
	p = vec2(dot(p, vec2(127.1, 311.7)), dot(p, vec2(269.5, 183.3)));
	return fract(sin(p) * 43758.5453);
}

// one layer of drifting embers at a given depth (scale = size of grid, speedMul/sizeMul = depth parallax)
vec3 emberLayer(vec2 uv, float t, float scale, float speedMul, float sizeMul) {
	vec2 p = uv * scale;
	p.y -= t * riseSpeed * speedMul * scale; // rise upward
	vec2 ip = floor(p);
	vec2 fp = fract(p);

	vec3 accum = vec3(0.0);

	for (int y = -1; y <= 1; y++) {
		for (int x = -1; x <= 1; x++) {
			vec2 n = vec2(float(x), float(y));
			vec2 id = ip + n;
			vec2 rnd = hash2(id);
			float spawnRoll = hash1(id + 3.7);

			// gentle horizontal sway, unique phase per ember
			float sway = swayAmount * 0.35 * sin(t * 1.3 + hash1(id) * 6.2831);

			vec2 pt = n + rnd + vec2(sway, 0.0) - fp;
			float d = length(pt);

			float present = step(spawnRoll, emberDensity);
			float r = particleSize * 0.12 * sizeMul * mix(0.5, 1.3, rnd.x);

			// soft glowing dot, brighter core
			float core = 1.0 - smoothstep(0.0, r * 0.4, d);
			float halo = 1.0 - smoothstep(0.0, r * (1.6 + glow * 1.8), d);

			float isCool = step(1.0 - coolFraction, hash1(id + 51.0));
			vec3 emberColor = mix(warmColor.rgb, coolColor.rgb, isCool);

			// gentle per-ember flicker
			float flicker = 0.75 + 0.25 * sin(t * (2.0 + rnd.y * 3.0) + hash1(id + 9.0) * 6.2831);

			accum += emberColor * (halo * 0.35 + core * 0.9) * present * flicker;
		}
	}
	return accum;
}

void main() {
	vec2 uv = isf_FragNormCoord;
	vec2 aspectUV = uv;
	aspectUV.x *= RENDERSIZE.x / RENDERSIZE.y;

	float t = TIME;

	// slow breathing pulse - like a held breath under a sustained note
	float breathe = 1.0 + breatheAmount * 0.5 * (sin(t * breatheSpeed * 6.2831 / 6.0) * 0.5 + 0.5) * 2.0 - breatheAmount * 0.5;
	// simpler: smooth sine 0..1 mapped to a gentle multiplier around 1.0
	breathe = 1.0 + breatheAmount * (sin(t * breatheSpeed) * 0.5);

	// warm glow rising from the bottom, like stage light from below
	float bottomGlow = smoothstep(1.0, 0.0, uv.y) * 0.18;
	vec3 col = bgColor.rgb + warmColor.rgb * bottomGlow;

	// three parallax depths: far/small/slow, mid, near/large/fast
	col += emberLayer(aspectUV, t, 6.0,  0.5, 0.6) * 0.5;
	col += emberLayer(aspectUV, t, 10.0, 1.0, 1.0) * 0.8;
	col += emberLayer(aspectUV, t, 16.0, 1.7, 1.4) * 1.0;

	col *= breathe;

	// gentle vignette
	float vig = smoothstep(1.1, 0.3, length(uv - 0.5));
	col *= mix(0.8, 1.0, vig);

	gl_FragColor = vec4(col, 1.0);
}
