/*{
	"DESCRIPTION": "Perlin noise generator for Resolume Wire with controls for scale, speed, octaves, and persistence.",
	"CREDIT": "Generated for Resolume Wire",
	"VSN": "1.0",
	"CATEGORIES": ["Generator"],
	"INPUTS": [
		{"NAME": "scale", "TYPE": "float", "DEFAULT": 5.0, "MIN": 0.1, "MAX": 20.0},
		{"NAME": "speed", "TYPE": "float", "DEFAULT": 0.5, "MIN": 0.0, "MAX": 2.0},
		{"NAME": "octaves", "TYPE": "float", "DEFAULT": 4.0, "MIN": 1.0, "MAX": 8.0},
		{"NAME": "persistence", "TYPE": "float", "DEFAULT": 0.5, "MIN": 0.1, "MAX": 1.0},
		{"NAME": "seed", "TYPE": "float", "DEFAULT": 0.0, "MIN": 0.0, "MAX": 10.0},
		{"NAME": "color_mode", "TYPE": "float", "DEFAULT": 0.0, "MIN": 0.0, "MAX": 3.0, "LABEL": "0:Greyscale|1:Color|2:Hue Shift|3:Rainbow"}
	],
	"PASSES": [{"TARGET": "image", "WIDTH": 1024, "HEIGHT": 1024}]
}*/

float rand(vec2 co){
    return fract(sin(dot(co.xy ,vec2(12.9898,78.233))) * 43758.5453);
}

vec2 fade(vec2 t) { return t*t*t*(t*(t*6.0-15.0)+10.0); }

float grad(vec2 p, vec2 grad, vec2 off) {
    return dot(grad, off);
}

float pnoise(vec2 p, float seed) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    vec2 u = fade(f);
    
    float a = rand(i + vec2(0.0, 0.0) + seed);
    float b = rand(i + vec2(1.0, 0.0) + seed);
    float c = rand(i + vec2(0.0, 1.0) + seed);
    float d = rand(i + vec2(1.0, 1.0) + seed);
    
    float x1 = mix(a, b, u.x);
    float x2 = mix(c, d, u.x);
    return mix(x1, x2, u.y) * 2.0 - 1.0;
}

float fbm(vec2 p, float oct, float pers, float seed) {
    float value = 0.0;
    float amp = 0.5;
    float freq = 1.0;
    
    for(float i = 0.0; i < oct; i++) {
        value += amp * pnoise(p * freq + seed, seed);
        amp *= pers;
        freq *= 2.0;
    }
    return value;
}

vec3 hsv2rgb(vec3 c) {
    vec4 K = vec4(1.0, 2.0 / 3.0, 1.0 / 3.0, 3.0);
    vec3 p = abs(fract(c.xxx + K.xyz) * 6.0 - K.www);
    return c.z * mix(K.xxx, clamp(p - K.xxx, 0.0, 1.0), c.y);
}

void main() {
    vec2 uv = gl_FragCoord.xy / RENDERSIZE.xy;
    vec2 pos = uv * scale;
    
    float time = TIME * speed;
    float noise = fbm(pos + vec2(time, time * 0.7) + seed, octaves, persistence, seed);
    
    vec3 color;
    float n = noise * 0.5 + 0.5; // Normalize to 0-1
    
    if(color_mode < 1.5) {
        color = vec3(n); // Greyscale
    } else if(color_mode < 2.5) {
        color = vec3(n, n * 0.8, n * 0.5); // Warm color
    } else if(color_mode < 3.5) {
        vec3 hsv = vec3(fract(time * 0.1 + n * 0.5), 1.0, 1.0);
        color = hsv2rgb(hsv); // Rainbow hue shift
    }
    
    gl_FragColor = vec4(color, 1.0);
}
