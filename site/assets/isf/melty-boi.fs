/*{
    "CREDIT": "",
    "DESCRIPTION": "Fullscreen melt with controllable parameters",
    "CATEGORIES": [ "generator" ],
    "INPUTS": [
        {
            "NAME": "speed",
            "TYPE": "float",
            "DEFAULT": 1.0,
            "MIN": 0.0,
            "MAX": 5.0
        },
        {
            "NAME": "noiseIntensity",
            "TYPE": "float",
            "DEFAULT": 6.0,
            "MIN": 0.0,
            "MAX": 10.0
        },
        {
            "NAME": "noiseScale",
            "TYPE": "point2D",
            "DEFAULT": [5.5, 3.5],
            "MIN": [0.1, 0.1],
            "MAX": [10.0, 10.0]
        },
        {
            "NAME": "waveStrength",
            "TYPE": "float",
            "DEFAULT": 18.0,
            "MIN": 0.0,
            "MAX": 30.0
        },
        {
            "NAME": "vignetteStrength",
            "TYPE": "float",
            "DEFAULT": 1.0,
            "MIN": 0.0,
            "MAX": 2.0
        },
        {
            "NAME": "overallIntensity",
            "TYPE": "float",
            "DEFAULT": 1.0,
            "MIN": 0.0,
            "MAX": 3.0
        }
    ]
}*/

#define PI 3.1415926535
float TWO_PI = PI*2.;

float map(float x, float in_min, float in_max, float out_min, float out_max) {
  return (x - in_min) * (out_max - out_min) / (in_max - in_min) + out_min;
}

float ease(float p, float g){
  if (p < 0.5)
    return 0.5 * pow(2.*p, g);
  else
    return 1. - 0.5 * pow(2.*(1. - p), g);
}

// ---- noise helpers (unchanged) ----
// (everything below is untouched except parameter usage)

float hash(float p) { p = fract(p * 0.011); p *= p + 7.5; p *= p + p; return fract(p); }
float hash(vec2 p) {vec3 p3 = fract(vec3(p.xyx) * 0.13); p3 += dot(p3, p3.yzx + 3.333); return fract((p3.x + p3.y) * p3.z); }

float noise(float x) {
    float i = floor(x);
    float f = fract(x);
    float u = f * f * (3.0 - 2.0 * f);
    return mix(hash(i), hash(i + 1.0), u);
}

vec2 random2(vec2 st){
    st = vec2( dot(st,vec2(127.1,311.7)),
              dot(st,vec2(269.5,183.3)) );
    return -1.0 + 2.0*fract(sin(st)*493958.5453123);
}

float noise(vec2 x) {
    vec2 i = floor(x);
    vec2 f = fract(x);
    vec2 u = f * f * (3.0 - 2.0 * f);
    return mix(hash(i), hash(i + vec2(1.0, 0.0)), u.x)
         + (hash(i + vec2(0.0, 1.0)) - hash(i)) * u.y * (1.0 - u.x)
         + (hash(i + vec2(1.0, 1.0)) - hash(i + vec2(1.0, 0.0))) * u.x * u.y;
}

#define NUM_NOISE_OCTAVES 3

float fbm(vec2 x) {
	float v = 0.0;
	float a = 0.5;
	vec2 shift = vec2(100);
	for (int i = 0; i < NUM_NOISE_OCTAVES; ++i) {
		v += a * noise(x);
		x = x * 2.0 + shift;
		a *= 0.5;
	}
	return v;
}

float distFromCenter(vec2 uv){
    vec2 p = uv - vec2(.5,.5);
	p.x *= RENDERSIZE.x / RENDERSIZE.y;
	return length(p);
}

float upwelling(vec2 uv, float t, float phase){
    
    float uvNoise = fbm(uv * noiseScale * fbm(vec2(uv * noiseScale))) * noiseIntensity;
    float noiseOffset = uvNoise * smoothstep(0.32, 0.22, distFromCenter(uv));
    float waveOffset = smoothstep(0.8, 0.001, distFromCenter(uv)) * waveStrength;
    
    float waveform1 = sin(TWO_PI * (t + noiseOffset + waveOffset + phase));
    return map(waveform1, -1., 1., 0., 1.);
}

vec4 fullscreenMelt(vec2 uv, float t){
    
    float diminishingPhaseShift = smoothstep(0.5, 1., 1. - distFromCenter(uv));
    
    float r = upwelling(uv, t, 0.1 * diminishingPhaseShift);
    float g = upwelling(uv, t, 0.3 * diminishingPhaseShift);
    float b = upwelling(uv, t, 0.6 * diminishingPhaseShift);
    
    return vec4(r, g, b, 1.0);
}

void main() {
	vec2 uv = gl_FragCoord.xy / RENDERSIZE.xy;

	float t = TIME * speed;

    float fadeFromCenter = 1. - min(ease(distFromCenter(uv) + 0.2, 20.), 1.);
    vec4 vignette = vec4(vec3(fadeFromCenter * vignetteStrength), 1.);

    gl_FragColor = fullscreenMelt(uv, t) * vignette * overallIntensity;
}
