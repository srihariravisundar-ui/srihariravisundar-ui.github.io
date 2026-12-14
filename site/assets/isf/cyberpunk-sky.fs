/*
{
  "CATEGORIES": [ "Generator" ],
  "DESCRIPTION": "Cyberpunk sky – original logic, correct ISF parameters",
  "ISFVSN": "2",
  "INPUTS": [
    { "NAME": "speed", "TYPE": "float", "MIN": 0.0, "MAX": 2.0, "DEFAULT": 1.0 },

    { "NAME": "skyTint", "TYPE": "color", "DEFAULT": [0.9, 0.5, 0.8, 1.0] },
    { "NAME": "horizonTint", "TYPE": "color", "DEFAULT": [1.0, 0.4, 0.8, 1.0] },
    { "NAME": "sunTint", "TYPE": "color", "DEFAULT": [8.0, 2.0, 6.0, 1.0] },
    { "NAME": "accentTint", "TYPE": "color", "DEFAULT": [0.6, 0.2, 0.5, 1.0] },

    { "NAME": "gridAmount", "TYPE": "float", "MIN": 0.0, "MAX": 2.0, "DEFAULT": 1.0 },
    { "NAME": "noiseAmount", "TYPE": "float", "MIN": 0.0, "MAX": 2.0, "DEFAULT": 1.0 },
    { "NAME": "scanlineAmount", "TYPE": "float", "MIN": 0.0, "MAX": 2.0, "DEFAULT": 1.0 },
    { "NAME": "vignetteAmount", "TYPE": "float", "MIN": 0.0, "MAX": 2.0, "DEFAULT": 1.0 }
  ],
  "CREDIT": "Original shader, parameters exposed safely"
}
*/

const float PI = 3.141592654;

// --------------------------------------------------
// Procedural 3D noise (UNCHANGED)
// --------------------------------------------------
float n3D(vec3 p){
    const vec3 s = vec3(7.0, 157.0, 113.0);
    vec3 ip = floor(p); p -= ip;
    vec4 h = vec4(0.0, s.yz, s.y + s.z) + dot(ip, s);
    p = p * p * (3.0 - 2.0 * p);
    h = mix(fract(sin(mod(h, 6.2831853)) * 43758.5453),
            fract(sin(mod(h + s.x, 6.2831853)) * 43758.5453), p.x);
    h.xy = mix(h.xz, h.yw, p.y);
    return mix(h.x, h.y, p.z);
}

float fbm(vec3 x) {
    float n = 0.0, a = 0.5, f = 1.0;
    for(int i = 0; i < 4; i++) {
        n += a * n3D(x * f);
        f *= 2.0;
        a *= 0.5;
    }
    return n;
}

// --------------------------------------------------
float map(vec3 p) {
    vec3 q = p + 0.2 * vec3(3.0, 0.3, 5.0) * mod(TIME * speed, 3600.0) * 2.0;
    float n = 0.0, f = 0.5;
    n += f * n3D(q); q *= 3.001; f *= 0.333;
    n += f * n3D(q); q *= 3.002; f *= 0.332;
    n += f * n3D(q);
    return n;
}

float scene(vec3 p) {
    return p.y + 2.0 - 0.003 * map(vec3(p.x, 0.0, p.z));
}

vec3 normal(vec3 p, float d) {
    float e = 0.05;
    return normalize(vec3(
        scene(vec3(e,0,0)+p)-d,
        scene(vec3(0,e,0)+p)-d,
        scene(vec3(0,0,e)+p)-d
    ));
}

// --------------------------------------------------
// Background shading (LOGIC UNCHANGED)
// --------------------------------------------------
vec3 shadeBg(vec3 nml, vec2 fragCoord) {
    vec3 bgLight = normalize(vec3(
        sin(TIME * speed * 0.5) * 0.1,
        cos(TIME * speed * 0.1) * 0.6 - 0.3,
        -1.0
    ));

    float sunD = dot(bgLight, nml) > 0.995 ? 1.0 : 0.0;
    float skyPow = dot(nml, vec3(0.0, -1.0, 0.0));
    float horizonPow = pow(1.0 - abs(skyPow), 3.0) * 5.0;
    float sp = max(dot(nml, bgLight), 0.0);

    vec3 bgCol = max(0.0, skyPow) * 2.0 * skyTint.rgb;
    bgCol += 0.5 * horizonTint.rgb * horizonPow;
    bgCol += sunTint.rgb * (sunD + pow(sp, max(128.0, abs(bgLight.y) * 512.0)));
    bgCol += accentTint.rgb *
             (pow(sp, 8.0) + pow(sp, max(8.0, abs(bgLight.y) * 128.0)));

    float scattering = clamp(1.0 - abs(2.0 * (-bgLight.y)), 0.0, 1.0);
    bgCol *= mix(skyTint.rgb, horizonTint.rgb, scattering);
    bgCol *= 1.0 - clamp(bgLight.y * 3.0, 0.0, 0.6);

    float cloudFac = pow(abs(skyPow), 0.8);
    float cc = 0.4;
    float cloud = 0.0;
    cloud += (1.0 - smoothstep(0.0, cc, map(nml / nml.y))) * 0.4;
    cloud += (1.0 - smoothstep(0.0, cc, map(nml * 1.03 / nml.y))) * 0.4;
    cloud += (1.0 - smoothstep(0.0, cc, map(nml * 3.0 / nml.y))) * 0.3;

    bgCol *= 1.0 + cloudFac * cloud;

    vec2 g = fragCoord / RENDERSIZE.xy;
    float grid = 0.05 * (sin(g.x * 50.0) + sin(g.y * 50.0));
    bgCol += vec3(0.0,1.0,1.0) * grid * gridAmount;

    return pow(max(vec3(0.0), bgCol), vec3(2.2));
}

// --------------------------------------------------
mat3 rotationXY(vec2 a) {
    float cp = cos(a.x), sp = sin(a.x);
    float cy = cos(a.y), sy = sin(a.y);
    return mat3(
        cy,-sy,0, sy,cy,0, 0,0,1
    ) * mat3(
        cp,0,-sp, 0,1,0, sp,0,cp
    );
}

// --------------------------------------------------
void main() {
    vec2 fc = gl_FragCoord.xy;
    vec2 uv = (2.0 * fc / RENDERSIZE.xy - 1.0) *
              vec2(RENDERSIZE.x / RENDERSIZE.y, 1.0);

    mat3 rot = rotationXY(vec2(
        0.2 + 0.2 * cos(0.5 * TIME * speed),
        -0.15 * sin(0.5 + 0.5 * TIME * speed)
    ));

    vec3 d = rot * normalize(vec3(uv, 1.0));
    vec3 p = vec3(uv * -2.0, -9.5);
    vec3 tr = vec3(1.0);

    if (d.y < 0.0) {
        float dist = -2.0 / d.y - p.y / d.y;
        p += d * dist;
        vec3 nml = normal(p, 0.0);
        float f = pow(1.0 - dot(d, -vec3(0,1,0)), 5.0);
        nml = mix(nml, vec3(0,1,0), f);
        d = reflect(d, nml);
        tr *= mix(vec3(0.8,0.5,0.9)*0.5, vec3(1.0), f);
    }

    vec3 col = tr * shadeBg(-d, fc);

    float n = (n3D(vec3(fc / RENDERSIZE.xy * 256.0, TIME * speed)) - 0.5) / 64.0;
    col += vec3(n) * noiseAmount;

    col += sin(fc.y * 0.5 + TIME * speed * 10.0) * 0.02 * scanlineAmount;

    vec4 outCol = pow(vec4(1.0 - exp(-1.3 * col), 1.0), vec4(1.2));

    vec2 v = fc / RENDERSIZE.xy;
    outCol.rgb *= mix(1.0,
        smoothstep(0.5, 0.35, max(abs(v.x - 0.5), abs(v.y - 0.5))),
        vignetteAmount
    );

    gl_FragColor = outCol;
}
