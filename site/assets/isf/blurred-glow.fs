/*{
    "DESCRIPTION": "Bokeh light leak shader with animated color blobs",
    "CREDIT": "Created for Resolume Wire",
    "ISFVSN": "2",
    "CATEGORIES": [
        "Generator"
    ],
    "INPUTS": [
        {
            "NAME": "speed",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 3.0,
            "DEFAULT": 0.5
        },
        {
            "NAME": "blobCount",
            "TYPE": "float",
            "MIN": 2.0,
            "MAX": 12.0,
            "DEFAULT": 6.0
        },
        {
            "NAME": "blobSize",
            "TYPE": "float",
            "MIN": 0.1,
            "MAX": 2.0,
            "DEFAULT": 0.8
        },
        {
            "NAME": "blur",
            "TYPE": "float",
            "MIN": 0.1,
            "MAX": 5.0,
            "DEFAULT": 2.0
        },
        {
            "NAME": "colorIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.2
        },
        {
            "NAME": "movement",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.0
        },
        {
            "NAME": "pinkAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.7
        },
        {
            "NAME": "cyanAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.6
        },
        {
            "NAME": "blueAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.8
        }
    ]
}*/

const float PI = 3.14159265359;

// Hash functions for pseudo-random
float hash(float n) {
    return fract(sin(n) * 43758.5453123);
}

vec2 hash2(float n) {
    return fract(sin(vec2(n, n + 1.0)) * vec2(43758.5453123, 22578.1459123));
}

// Smooth minimum for blending
float smin(float a, float b, float k) {
    float h = max(k - abs(a - b), 0.0) / k;
    return min(a, b) - h * h * k * 0.25;
}

// Color palette
vec3 getColor(float id) {
    float h = hash(id);
    
    if (h < 0.33) {
        // Pink/Magenta
        return vec3(1.0, 0.2, 0.8) * pinkAmount;
    } else if (h < 0.66) {
        // Cyan/Turquoise
        return vec3(0.2, 0.9, 1.0) * cyanAmount;
    } else {
        // Blue/Purple
        return vec3(0.4, 0.3, 1.0) * blueAmount;
    }
}

void main() {
    vec2 uv = isf_FragNormCoord.xy;
    vec2 p = (uv - 0.5) * 2.0;
    p.x *= RENDERSIZE.x / RENDERSIZE.y;
    
    float t = TIME * speed;
    
    vec3 color = vec3(0.0);
    float totalWeight = 0.0;
    
    // Create multiple moving light blobs
    int count = int(blobCount);
    for (int i = 0; i < 12; i++) {
        if (i >= count) break;
        
        float id = float(i);
        vec2 offset = hash2(id * 12.34);
        
        // Circular motion
        float angle = t * movement + offset.x * PI * 2.0;
        float radius = 0.3 + offset.y * 0.4;
        
        vec2 pos = vec2(cos(angle), sin(angle)) * radius;
        pos += vec2(
            sin(t * 0.7 + id) * 0.2,
            cos(t * 0.5 + id) * 0.2
        ) * movement;
        
        // Distance to blob
        float dist = length(p - pos);
        
        // Create soft, blurred blob
        float size = blobSize * (0.8 + hash(id * 3.45) * 0.4);
        float blob = size / (dist * blur + 0.1);
        blob = pow(blob, 1.5);
        
        // Add color with weight
        vec3 blobColor = getColor(id);
        float weight = blob;
        
        color += blobColor * weight;
        totalWeight += weight;
    }
    
    // Normalize and boost
    if (totalWeight > 0.0) {
        color /= totalWeight;
    }
    color *= colorIntensity;
    
    // Add ambient glow
    vec2 center = p;
    float centerDist = length(center);
    vec3 glow = vec3(0.05, 0.02, 0.08) * (1.0 - centerDist * 0.3);
    color += glow;
    
    // Soft vignette
    float vignette = 1.0 - centerDist * 0.4;
    vignette = smoothstep(0.0, 1.0, vignette);
    color *= vignette;
    
    // Subtle color bleed
    color = mix(color, color * 1.2, 0.3);
    
    gl_FragColor = vec4(color, 1.0);
}