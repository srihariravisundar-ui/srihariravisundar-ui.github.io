/*{
    "DESCRIPTION": "Spray paint aerosol shader with geometric shapes",
    "CREDIT": "Created for Resolume Wire",
    "ISFVSN": "2",
    "CATEGORIES": [
        "Generator"
    ],
    "INPUTS": [
        {
            "NAME": "sprayAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.7
        },
        {
            "NAME": "spraySize",
            "TYPE": "float",
            "MIN": 0.1,
            "MAX": 3.0,
            "DEFAULT": 1.2
        },
        {
            "NAME": "spraySpeed",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 0.3
        },
        {
            "NAME": "blueIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.0
        },
        {
            "NAME": "pinkIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 0.8
        },
        {
            "NAME": "orangeIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 0.6
        },
        {
            "NAME": "blackIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.8
        },
        {
            "NAME": "shapeCount",
            "TYPE": "float",
            "MIN": 1.0,
            "MAX": 8.0,
            "DEFAULT": 3.0
        },
        {
            "NAME": "grainAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.4
        },
        {
            "NAME": "fadeEdges",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.3
        }
    ]
}*/

const float PI = 3.14159265359;

// Noise function
float hash(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    
    float a = hash(i);
    float b = hash(i + vec2(1.0, 0.0));
    float c = hash(i + vec2(0.0, 1.0));
    float d = hash(i + vec2(1.0, 1.0));
    
    return mix(mix(a, b, f.x), mix(c, d, f.x), f.y);
}

// Fractal noise
float fbm(vec2 p) {
    float value = 0.0;
    float amplitude = 0.5;
    
    for (int i = 0; i < 4; i++) {
        value += amplitude * noise(p);
        p *= 2.0;
        amplitude *= 0.5;
    }
    return value;
}

// Soft spray shape
float sprayBlob(vec2 p, vec2 center, float size, float seed) {
    vec2 offset = p - center;
    float dist = length(offset);
    
    // Irregular shape using noise
    float angle = atan(offset.y, offset.x);
    float noiseVal = fbm(vec2(angle * 2.0, seed * 10.0));
    
    float irregular = size * (0.7 + noiseVal * 0.6);
    float spray = 1.0 - smoothstep(0.0, irregular, dist);
    
    // Soft gradient falloff
    spray = pow(spray, 1.5);
    
    return spray;
}

// Rectangle shape
float rectangle(vec2 p, vec2 center, vec2 size) {
    vec2 d = abs(p - center) - size;
    float dist = length(max(d, 0.0)) + min(max(d.x, d.y), 0.0);
    return 1.0 - smoothstep(0.0, 0.02, dist);
}

vec2 hash2(float n) {
    return fract(sin(vec2(n, n + 1.0)) * vec2(43758.5453, 22578.1459));
}

void main() {
    vec2 uv = isf_FragNormCoord.xy;
    vec2 p = uv;
    
    float t = TIME * spraySpeed;
    
    // Background base color (light beige/cream)
    vec3 bgColor = vec3(0.92, 0.88, 0.85);
    vec3 color = bgColor;
    
    // Add grain/texture
    float grain = hash(uv * 1000.0 + t * 0.1) * grainAmount * 0.1;
    color += grain;
    
    // Create spray paint layers
    int sprays = int(shapeCount * 3.0);
    for (int i = 0; i < 24; i++) {
        if (i >= sprays) break;
        
        float id = float(i);
        float seed = id * 7.234;
        vec2 pos = hash2(seed);
        
        // Animate position slightly
        pos += vec2(sin(t + id), cos(t * 0.7 + id)) * 0.05;
        
        float size = spraySize * (0.15 + hash(vec2(seed)) * 0.25);
        float spray = sprayBlob(p, pos, size, seed);
        spray *= sprayAmount;
        
        // Choose color based on layer
        vec3 sprayColor;
        float colorChoice = hash(vec2(seed * 1.5));
        
        if (colorChoice < 0.35) {
            // Blue (various shades)
            float blueVar = hash(vec2(seed * 2.0));
            sprayColor = mix(vec3(0.2, 0.4, 0.9), vec3(0.3, 0.6, 1.0), blueVar) * blueIntensity;
        } else if (colorChoice < 0.6) {
            // Pink
            sprayColor = vec3(0.95, 0.5, 0.7) * pinkIntensity;
        } else if (colorChoice < 0.75) {
            // Black/dark
            sprayColor = vec3(0.05, 0.05, 0.08) * blackIntensity;
        } else {
            // Orange/red
            sprayColor = vec3(1.0, 0.35, 0.2) * orangeIntensity;
        }
        
        // Add noise to spray edges
        float edgeNoise = fbm(p * 10.0 + seed);
        spray *= (0.6 + edgeNoise * 0.4);
        
        // Layer the spray
        color = mix(color, sprayColor, spray * 0.8);
    }
    
    // Add geometric rectangles on top
    int shapeNum = int(shapeCount);
    for (int i = 0; i < 8; i++) {
        if (i >= shapeNum) break;
        
        float id = float(i) * 13.45;
        vec2 shapePos = hash2(id + 100.0);
        vec2 shapeSize = hash2(id + 200.0) * 0.15 + 0.05;
        
        // Animate slightly
        shapePos += vec2(sin(t * 0.5 + id), cos(t * 0.3 + id)) * 0.02;
        
        float rect = rectangle(p, shapePos, shapeSize);
        
        // Color the rectangles (black or orange)
        vec3 rectColor = hash(vec2(id)) > 0.5 ? 
            vec3(0.05, 0.05, 0.08) * blackIntensity : 
            vec3(1.0, 0.3, 0.15) * orangeIntensity;
        
        color = mix(color, rectColor, rect);
    }
    
    // Edge fade/vignette
    vec2 center = p - 0.5;
    float edgeFade = 1.0 - length(center) * fadeEdges;
    edgeFade = smoothstep(0.3, 1.0, edgeFade);
    color *= edgeFade;
    
    // Slight color variation across canvas
    float colorVar = fbm(p * 2.0) * 0.05;
    color += colorVar;
    
    gl_FragColor = vec4(color, 1.0);
}