/*
{
  "DESCRIPTION" : "Perlin noise flowing lines with anemone-like motion",
  "CATEGORIES" : [ "Generator", "Flow", "Lines" ],
  "INPUTS" : [
    {
      "NAME" : "speed",
      "TYPE" : "float",
      "MIN" : 0.0,
      "MAX" : 1.0,
      "DEFAULT" : 0.15
    },
    {
      "NAME" : "scale",
      "TYPE" : "float",
      "MIN" : 0.5,
      "MAX" : 4.0,
      "DEFAULT" : 1.5
    },
    {
      "NAME" : "lineDensity",
      "TYPE" : "float",
      "MIN" : 5.0,
      "MAX" : 40.0,
      "DEFAULT" : 18.0
    },
    {
      "NAME" : "lineThickness",
      "TYPE" : "float",
      "MIN" : 0.001,
      "MAX" : 0.02,
      "DEFAULT" : 0.006
    },
    {
      "NAME" : "flowStrength",
      "TYPE" : "float",
      "MIN" : 0.1,
      "MAX" : 3.0,
      "DEFAULT" : 1.2
    },
    {
      "NAME" : "brightness",
      "TYPE" : "float",
      "MIN" : 0.0,
      "MAX" : 2.0,
      "DEFAULT" : 1.2
    }
  ],
  "ISFVSN" : "2"
}
*/

#define PI 3.14159265359

float accTime = 0.0;
float lastTime = 0.0;

// Hash
float hash(vec2 p) {
    return fract(sin(dot(p, vec2(127.1, 311.7))) * 43758.5453123);
}

// 2D Perlin-style noise
float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f*f*(3.0-2.0*f);

    float a = hash(i);
    float b = hash(i + vec2(1.0, 0.0));
    float c = hash(i + vec2(0.0, 1.0));
    float d = hash(i + vec2(1.0, 1.0));

    return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
}

// Curl noise → swirling flow
vec2 curlNoise(vec2 p) {
    float e = 0.001;
    float n1 = noise(p + vec2(0.0, e));
    float n2 = noise(p + vec2(0.0, -e));
    float n3 = noise(p + vec2(e, 0.0));
    float n4 = noise(p + vec2(-e, 0.0));

    float dx = n1 - n2;
    float dy = n3 - n4;

    return normalize(vec2(dx, -dy));
}

void main() {

    vec2 uv = gl_FragCoord.xy / RENDERSIZE.xy;
    uv -= 0.5;
    uv.x *= RENDERSIZE.x / RENDERSIZE.y;

    // ---- time ----
    float dt = TIME - lastTime;
    lastTime = TIME;
    accTime += speed * dt;

    // ---- flow field ----
    vec2 p = uv * scale;
    vec2 flow = curlNoise(p + accTime * 0.4) * flowStrength;

    // ---- warp space (anemone sway) ----
    p += flow * 0.25;

    // ---- line field ----
    float lines = abs(sin((p.x + p.y) * lineDensity));
    lines = smoothstep(lineThickness, 0.0, lines);

    // ---- depth falloff ----
    float fade = smoothstep(0.6, 0.1, length(uv));
    lines *= fade;

    // ---- color (deep ocean blue) ----
    vec3 col = vec3(
        0.05,
        0.3,
        0.8
    ) * lines * brightness;

    gl_FragColor = vec4(col, 1.0);
}
