/*{
    "DESCRIPTION": "Retro stacked gradient shapes with halftone effect",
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
            "DEFAULT": 0.3
        },
        {
            "NAME": "shapeCount",
            "TYPE": "float",
            "MIN": 2.0,
            "MAX": 8.0,
            "DEFAULT": 5.0
        },
        {
            "NAME": "waveAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.5
        },
        {
            "NAME": "halftoneSize",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 10.0,
            "DEFAULT": 3.0
        },
        {
            "NAME": "gradientIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.0
        },
        {
            "NAME": "separation",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 0.3,
            "DEFAULT": 0.08
        },
        {
            "NAME": "curvature",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.6
        },
        {
            "NAME": "colorShift",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.0
        }
    ]
}*/

const float PI = 3.14159265359;

// Halftone pattern
float halftone(vec2 uv, float size) {
    if (size < 0.1) return 1.0;
    
    vec2 grid = fract(uv * size * 100.0) - 0.5;
    float dist = length(grid);
    return smoothstep(0.5, 0.3, dist);
}

// HSV to RGB
vec3 hsv2rgb(vec3 c) {
    vec4 K = vec4(1.0, 2.0/3.0, 1.0/3.0, 3.0);
    vec3 p = abs(fract(c.xxx + K.xyz) * 6.0 - K.www);
    return c.z * mix(K.xxx, clamp(p - K.xxx, 0.0, 1.0), c.y);
}

// Smooth rounded shape
float roundedShape(vec2 p, float y, float height, float curve, float t) {
    // Vertical position
    float dist = abs(p.y - y);
    
    // Horizontal curve using parabola
    float xOffset = curve * (p.x - 0.5) * (p.x - 0.5);
    
    // Add wave motion
    float wave = sin(p.x * PI * 4.0 + t * 2.0) * waveAmount * 0.02;
    
    dist -= xOffset + wave;
    
    // Create rounded top and bottom
    float shape = smoothstep(height + 0.02, height - 0.02, dist);
    
    return shape;
}

void main() {
    vec2 uv = isf_FragNormCoord.xy;
    float t = TIME * speed;
    
    // Background colors
    vec3 bgTop = vec3(1.0, 0.3, 0.0); // Orange
    vec3 bgBottom = vec3(0.9, 0.85, 0.75); // Beige
    
    // Determine if we're in top or bottom half
    float split = 0.5;
    vec3 bgColor = mix(bgBottom, bgTop, step(split, uv.y));
    
    vec3 color = bgColor;
    
    // Number of shapes to draw
    int numShapes = int(shapeCount);
    
    for (int i = 0; i < 8; i++) {
        if (i >= numShapes) break;
        
        float idx = float(i);
        
        // Position from top
        float yPos = 0.85 - idx * separation;
        
        // Animate position
        yPos += sin(t + idx * 0.5) * 0.02;
        
        // Height of shape
        float shapeHeight = 0.08 - idx * 0.01;
        
        // Curvature increases for upper shapes
        float shapeCurve = curvature * (0.5 + idx * 0.15);
        
        // Get shape mask
        float shapeMask = roundedShape(uv, yPos, shapeHeight, shapeCurve, t + idx);
        
        if (shapeMask > 0.01) {
            // Create rainbow gradient within shape
            float gradX = uv.x;
            float gradY = (uv.y - yPos + shapeHeight) / (shapeHeight * 2.0);
            
            // Radial gradient from center
            vec2 center = vec2(0.5, yPos);
            float radial = length(uv - center);
            
            // Color gradient - rainbow
            float hue = mod(gradX + colorShift + idx * 0.1 + t * 0.1, 1.0);
            float sat = 0.8 - gradY * 0.4;
            float val = 0.95 - radial * 0.3;
            
            vec3 gradColor = hsv2rgb(vec3(hue, sat, val)) * gradientIntensity;
            
            // Add some variation
            gradColor += vec3(0.1, 0.0, 0.2) * (1.0 - gradY);
            
            // Apply halftone
            float halftonePattern = halftone(uv, halftoneSize);
            gradColor *= 0.7 + halftonePattern * 0.3;
            
            // Shadow/depth on edges
            float edgeDist = abs(uv.y - yPos) / shapeHeight;
            float shadow = smoothstep(0.8, 1.0, edgeDist) * 0.3;
            gradColor *= 1.0 - shadow;
            
            // Blend shape
            color = mix(color, gradColor, shapeMask);
            
            // Add dark outline
            float outline = smoothstep(shapeHeight - 0.005, shapeHeight, abs(uv.y - yPos));
            outline *= smoothstep(shapeHeight, shapeHeight - 0.005, abs(uv.y - yPos));
            color = mix(color, vec3(0.05), outline * 0.8);
        }
    }
    
    // Add halftone to background
    float bgHalftone = halftone(uv, halftoneSize * 0.5);
    color *= 0.95 + bgHalftone * 0.05;
    
    // Subtle vignette
    float vignette = 1.0 - length(uv - 0.5) * 0.3;
    color *= vignette;
    
    gl_FragColor = vec4(color, 1.0);
}