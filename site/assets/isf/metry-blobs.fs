/*{
    "DESCRIPTION": "Geometric gradient shapes collage",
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
            "MAX": 2.0,
            "DEFAULT": 0.2
        },
        {
            "NAME": "shapeCount",
            "TYPE": "float",
            "MIN": 3.0,
            "MAX": 15.0,
            "DEFAULT": 8.0
        },
        {
            "NAME": "rotation",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 360.0,
            "DEFAULT": 0.0
        },
        {
            "NAME": "grainAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.35
        },
        {
            "NAME": "gradientSmooth",
            "TYPE": "float",
            "MIN": 0.5,
            "MAX": 3.0,
            "DEFAULT": 1.5
        },
        {
            "NAME": "colorVibrancy",
            "TYPE": "float",
            "MIN": 0.5,
            "MAX": 2.0,
            "DEFAULT": 1.2
        },
        {
            "NAME": "shapeScale",
            "TYPE": "float",
            "MIN": 0.3,
            "MAX": 2.0,
            "DEFAULT": 1.0
        },
        {
            "NAME": "movement",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.3
        }
    ]
}*/

const float PI = 3.14159265359;

// Hash functions
float hash(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

float hash1(float p) {
    return fract(sin(p) * 43758.5453);
}

vec2 hash2(float n) {
    return fract(sin(vec2(n, n + 1.0)) * vec2(43758.5453, 22578.1459));
}

// Noise for grain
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

// Rotation matrix
mat2 rot(float a) {
    float c = cos(a);
    float s = sin(a);
    return mat2(c, -s, s, c);
}

// Triangle SDF
float sdTriangle(vec2 p, vec2 p0, vec2 p1, vec2 p2) {
    vec2 e0 = p1 - p0;
    vec2 e1 = p2 - p1;
    vec2 e2 = p0 - p2;
    vec2 v0 = p - p0;
    vec2 v1 = p - p1;
    vec2 v2 = p - p2;
    vec2 pq0 = v0 - e0*clamp(dot(v0,e0)/dot(e0,e0), 0.0, 1.0);
    vec2 pq1 = v1 - e1*clamp(dot(v1,e1)/dot(e1,e1), 0.0, 1.0);
    vec2 pq2 = v2 - e2*clamp(dot(v2,e2)/dot(e2,e2), 0.0, 1.0);
    float s = sign(e0.x*e2.y - e0.y*e2.x);
    vec2 d = min(min(vec2(dot(pq0,pq0), s*(v0.x*e0.y-v0.y*e0.x)),
                     vec2(dot(pq1,pq1), s*(v1.x*e1.y-v1.y*e1.x))),
                     vec2(dot(pq2,pq2), s*(v2.x*e2.y-v2.y*e2.x)));
    return -sqrt(d.x)*sign(d.y);
}

// Rectangle SDF
float sdBox(vec2 p, vec2 center, vec2 size, float angle) {
    p -= center;
    p = rot(angle) * p;
    vec2 d = abs(p) - size;
    return length(max(d, 0.0)) + min(max(d.x, d.y), 0.0);
}

// Gradient colors
vec3 getGradient(vec2 p, vec2 center, float seed) {
    vec2 dir = p - center;
    float angle = atan(dir.y, dir.x);
    float dist = length(dir);
    
    // Create radial gradient with multiple colors
    float h1 = hash1(seed);
    float h2 = hash1(seed + 1.0);
    
    vec3 c1, c2, c3, c4;
    
    if (h1 < 0.25) {
        c1 = vec3(1.0, 0.3, 0.2); // Red-orange
        c2 = vec3(1.0, 0.8, 0.2); // Yellow
        c3 = vec3(0.2, 0.9, 0.5); // Green
        c4 = vec3(0.3, 0.4, 1.0); // Blue
    } else if (h1 < 0.5) {
        c1 = vec3(0.4, 0.3, 1.0); // Purple
        c2 = vec3(0.2, 0.7, 0.9); // Cyan
        c3 = vec3(0.3, 1.0, 0.4); // Green
        c4 = vec3(1.0, 0.5, 0.2); // Orange
    } else if (h1 < 0.75) {
        c1 = vec3(1.0, 0.2, 0.5); // Pink
        c2 = vec3(0.3, 0.5, 1.0); // Blue
        c3 = vec3(0.2, 1.0, 0.8); // Cyan
        c4 = vec3(1.0, 0.7, 0.2); // Yellow-orange
    } else {
        c1 = vec3(0.2, 0.8, 1.0); // Cyan
        c2 = vec3(1.0, 0.4, 0.3); // Orange-red
        c3 = vec3(0.5, 1.0, 0.3); // Yellow-green
        c4 = vec3(0.4, 0.2, 1.0); // Blue-purple
    }
    
    // Multi-point gradient
    float t = (angle + PI) / (2.0 * PI);
    vec3 col;
    
    if (t < 0.25) {
        col = mix(c1, c2, t * 4.0);
    } else if (t < 0.5) {
        col = mix(c2, c3, (t - 0.25) * 4.0);
    } else if (t < 0.75) {
        col = mix(c3, c4, (t - 0.5) * 4.0);
    } else {
        col = mix(c4, c1, (t - 0.75) * 4.0);
    }
    
    // Add radial fade
    col = mix(col, vec3(1.0), pow(1.0 - dist * gradientSmooth, 2.0) * 0.3);
    
    return col * colorVibrancy;
}

void main() {
    vec2 uv = isf_FragNormCoord.xy;
    float t = TIME * speed;
    
    vec3 color = vec3(0.0); // Black background
    
    int numShapes = int(shapeCount);
    
    for (int i = 0; i < 15; i++) {
        if (i >= numShapes) break;
        
        float id = float(i);
        float seed = id * 7.234;
        
        // Random position
        vec2 pos = hash2(seed);
        pos += vec2(sin(t + id), cos(t * 0.7 + id)) * movement * 0.05;
        
        // Random size
        vec2 size = (hash2(seed + 10.0) * 0.15 + 0.08) * shapeScale;
        
        // Random rotation
        float angle = hash1(seed + 20.0) * PI * 2.0 + rotation * PI / 180.0;
        angle += t * 0.1 * hash1(seed + 30.0);
        
        float shapeType = hash1(seed + 40.0);
        float dist;
        
        if (shapeType < 0.6) {
            // Triangle
            float triAngle = angle;
            vec2 p0 = pos + rot(triAngle) * vec2(0.0, -size.y);
            vec2 p1 = pos + rot(triAngle) * vec2(size.x, size.y);
            vec2 p2 = pos + rot(triAngle) * vec2(-size.x, size.y);
            dist = sdTriangle(uv, p0, p1, p2);
        } else {
            // Rectangle/Square
            dist = sdBox(uv, pos, size, angle);
        }
        
        if (dist < 0.0) {
            vec3 gradient = getGradient(uv, pos, seed);
            color = gradient;
        }
    }
    
    // Add film grain
    float grain = noise(uv * 1000.0 + TIME * 10.0) - 0.5;
    color += grain * grainAmount * 0.1;
    
    // Slight vignette
    float vignette = 1.0 - length(uv - 0.5) * 0.2;
    color *= vignette;
    
    gl_FragColor = vec4(color, 1.0);
}