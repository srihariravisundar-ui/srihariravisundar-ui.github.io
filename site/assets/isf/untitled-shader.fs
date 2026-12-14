/*{
    "DESCRIPTION": "Starry Night inspired generative sky (correct ISF usage)",
    "CATEGORIES": [ "Generator", "Art", "Stylized" ],
    "INPUTS": [
        { "NAME": "SkyIntensity", "TYPE": "float", "DEFAULT": 1.0, "MIN": 0.4, "MAX": 2.0 },
        { "NAME": "StarIntensity", "TYPE": "float", "DEFAULT": 1.2, "MIN": 0.0, "MAX": 3.0 },
        { "NAME": "SwirlStrength", "TYPE": "float", "DEFAULT": 1.0, "MIN": 0.0, "MAX": 3.0 },
        { "NAME": "StrokeDensity", "TYPE": "float", "DEFAULT": 1.0, "MIN": 0.3, "MAX": 2.5 },
        { "NAME": "Speed", "TYPE": "float", "DEFAULT": 1.0, "MIN": 0.1, "MAX": 3.0 },
        { "NAME": "Twinkle", "TYPE": "float", "DEFAULT": 0.6, "MIN": 0.0, "MAX": 2.0 },

        { "NAME": "DeepBlue", "TYPE": "color", "DEFAULT": [0.02, 0.04, 0.12, 1.0] },
        { "NAME": "MidBlue",  "TYPE": "color", "DEFAULT": [0.03, 0.10, 0.28, 1.0] },
        { "NAME": "TopTeal",  "TYPE": "color", "DEFAULT": [0.05, 0.20, 0.34, 1.0] },

        { "NAME": "StarColor", "TYPE": "color", "DEFAULT": [0.98, 0.88, 0.45, 1.0] },
        { "NAME": "StrokeTint1", "TYPE": "color", "DEFAULT": [0.02, 0.10, 0.22, 1.0] },
        { "NAME": "StrokeTint2", "TYPE": "color", "DEFAULT": [0.08, 0.18, 0.30, 1.0] }
    ]
}*/

// ----------------------------
// Noise (UNCHANGED)
// ----------------------------
float hash(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    float a = hash(i);
    float b = hash(i + vec2(1.0, 0.0));
    float c = hash(i + vec2(0.0, 1.0));
    float d = hash(i + vec2(1.0, 1.0));
    vec2 u = f * f * (3.0 - 2.0 * f);
    return mix(mix(a, b, u.x), mix(c, d, u.x), u.y);
}

// ----------------------------
vec2 swirlField(vec2 p, float t) {
    vec2 c1 = vec2(-0.2, 0.2);
    vec2 c2 = vec2(0.35, 0.35);
    vec2 c3 = vec2(0.1, 0.7);

    vec2 d1 = p - c1;
    vec2 d2 = p - c2;
    vec2 d3 = p - c3;

    vec2 v =
        vec2(-d1.y, d1.x) / max(dot(d1,d1), 0.001) +
        0.8 * vec2(-d2.y, d2.x) / max(dot(d2,d2), 0.001) +
        0.6 * vec2(-d3.y, d3.x) / max(dot(d3,d3), 0.001);

    float wobble = 0.2 * sin(t * 0.3) + 0.3 * sin(t * 0.17 + 1.3);
    return v * (1.0 + wobble);
}

// ----------------------------
float starField(vec2 p, float t) {
    vec2 gv = fract(p) - 0.5;
    vec2 id = floor(p);

    float star = step(0.94, hash(id));
    float glow = exp(-16.0 * dot(gv, gv));
    float tw = 0.5 + 0.5 * sin(t * (0.5 + 2.0 * hash(id + 13.7)));

    return star * glow * tw;
}

// ----------------------------
float strokeMask(vec2 p, float d, float t) {
    float n1 = noise(p * vec2(5.0*d, 1.5*d) + vec2(0.0, t*0.15));
    float n2 = noise(p * vec2(3.0*d, 4.0*d) - vec2(t*0.12, 0.0));
    return smoothstep(0.35, 0.8, n1*0.6 + n2*0.4);
}

// ----------------------------
void main() {

    // THIS IS THE CORRECT ISF TIME USAGE
    float t = TIME * Speed;

    vec2 uv = gl_FragCoord.xy / RENDERSIZE.xy;
    float aspect = RENDERSIZE.x / RENDERSIZE.y;
    vec2 p = (uv - 0.5) * vec2(aspect, 1.0);

    vec3 sky = mix(DeepBlue.rgb, MidBlue.rgb, smoothstep(0.1,0.5,uv.y));
    sky = mix(sky, TopTeal.rgb, smoothstep(0.5,1.0,uv.y));
    sky *= SkyIntensity;

    vec2 ps = p + swirlField(p, t) * 0.09 * SwirlStrength;

    float brush =
        strokeMask(ps, StrokeDensity, t) * 0.9 +
        strokeMask(ps*1.8+3.7, StrokeDensity*1.2, t*0.8) * 0.6;

    float hue = noise(ps*3.0 + t*0.1);
    sky += mix(StrokeTint1.rgb, StrokeTint2.rgb, hue) * brush * 0.9;

    float stars =
        starField(ps*4.0, t*(0.5+Twinkle)) +
        0.5 * starField(ps*7.0+10.0, t*(0.7+Twinkle*0.5));

    vec3 color = sky + StarColor.rgb * stars * 0.9 * StarIntensity;

    float r = length((uv-0.5)*vec2(aspect,1.0));
    color *= mix(0.4,1.2,smoothstep(0.9,0.3,r));

    gl_FragColor = vec4(pow(color, vec3(0.9)), 1.0);
}
