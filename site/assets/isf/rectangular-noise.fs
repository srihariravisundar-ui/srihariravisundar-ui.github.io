/*{
    "DESCRIPTION": "Horizontal scanline glitch with RGB blocks",
    "CREDIT": "Created for Resolume Wire",
    "ISFVSN": "2",
    "CATEGORIES": [
        "Generator"
    ],
    "INPUTS": [
        {
            "NAME": "scanlineSpeed",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 3.0,
            "DEFAULT": 0.8
        },
        {
            "NAME": "scanlineDensity",
            "TYPE": "float",
            "MIN": 50.0,
            "MAX": 500.0,
            "DEFAULT": 200.0
        },
        {
            "NAME": "blockAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.6
        },
        {
            "NAME": "glitchIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.7
        },
        {
            "NAME": "rgbShift",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 0.05,
            "DEFAULT": 0.015
        },
        {
            "NAME": "lineThickness",
            "TYPE": "float",
            "MIN": 0.5,
            "MAX": 5.0,
            "DEFAULT": 2.0
        },
        {
            "NAME": "cyanAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.2
        },
        {
            "NAME": "pinkAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.0
        },
        {
            "NAME": "greenAmount",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 1.1
        }
    ]
}*/

float hash(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
}

float hash1(float p) {
    return fract(sin(p) * 43758.5453);
}

void main() {
    vec2 uv = isf_FragNormCoord.xy;
    float t = TIME * scanlineSpeed;
    
    // Dark base with subtle gradient
    vec3 bg = vec3(0.0);
    bg += vec3(0.0, 0.1, 0.15) * (1.0 - length(uv - 0.5) * 0.3);
    
    vec3 color = bg;
    
    // Horizontal scanlines with RGB separation
    float scanY = uv.y * scanlineDensity + t * 20.0;
    float scan = fract(scanY);
    
    // Create scanline pattern with varying intensity
    float lineIntensity = 0.0;
    
    // Thick lines
    if (scan < lineThickness / 100.0) {
        float lineId = floor(scanY);
        float lineHash = hash1(lineId);
        
        // Different colored lines
        if (lineHash < 0.3) {
            // Cyan/teal lines
            lineIntensity = 1.0;
            color += vec3(0.0, 0.8, 1.0) * cyanAmount * (1.0 - scan * 20.0);
        } else if (lineHash < 0.5) {
            // Green lines
            lineIntensity = 1.0;
            color += vec3(0.0, 1.0, 0.5) * greenAmount * (1.0 - scan * 20.0);
        } else if (lineHash < 0.65) {
            // Pink/red lines
            lineIntensity = 1.0;
            color += vec3(1.0, 0.0, 0.3) * pinkAmount * (1.0 - scan * 20.0);
        } else if (lineHash < 0.75) {
            // Blue lines
            lineIntensity = 1.0;
            color += vec3(0.2, 0.2, 1.0) * (1.0 - scan * 20.0);
        }
    }
    
    // Add RGB glitch blocks
    float blockSeed = floor(t * 5.0);
    
    // Multiple blocks
    for (int i = 0; i < 8; i++) {
        float blockId = float(i) + blockSeed;
        float shouldShow = step(0.4, hash1(blockId * 1.234));
        
        if (shouldShow > 0.5 && hash1(blockId) < blockAmount) {
            // Block position
            float bx = hash1(blockId * 2.345);
            float by = hash1(blockId * 3.456);
            float bw = 0.08 + hash1(blockId * 4.567) * 0.15;
            float bh = 0.05 + hash1(blockId * 5.678) * 0.08;
            
            // Check if pixel is in block
            vec2 blockPos = vec2(bx, by);
            vec2 blockSize = vec2(bw, bh);
            
            vec2 dist = abs(uv - blockPos);
            
            if (dist.x < blockSize.x && dist.y < blockSize.y) {
                // Choose block color
                float colorChoice = hash1(blockId * 6.789);
                vec3 blockColor;
                
                if (colorChoice < 0.33) {
                    // Hot pink
                    blockColor = vec3(1.0, 0.1, 0.5) * pinkAmount;
                } else if (colorChoice < 0.66) {
                    // Cyan
                    blockColor = vec3(0.0, 1.0, 0.9) * cyanAmount;
                } else {
                    // Green
                    blockColor = vec3(0.2, 1.0, 0.4) * greenAmount;
                }
                
                // Add horizontal scanlines within blocks
                float blockScan = fract(uv.y * 400.0);
                blockColor *= 0.9 + blockScan * 0.1;
                
                // RGB shift on blocks
                float shift = rgbShift * glitchIntensity;
                if (uv.x - blockPos.x < 0.0) {
                    color.r = mix(color.r, blockColor.r, 0.9);
                    color.g = mix(color.g, blockColor.g * 0.7, 0.9);
                } else {
                    color.g = mix(color.g, blockColor.g, 0.9);
                    color.b = mix(color.b, blockColor.b * 1.1, 0.9);
                }
            }
        }
    }
    
    // Add RGB chromatic aberration to whole image
    float aberration = rgbShift * glitchIntensity;
    
    // Horizontal glitch displacement on random rows
    float rowId = floor(uv.y * 100.0);
    float rowGlitch = hash1(rowId + floor(t * 3.0));
    
    if (rowGlitch > 0.85) {
        float displacement = (hash1(rowId * 2.0) - 0.5) * 0.1 * glitchIntensity;
        
        // Shift color channels
        color.r *= 0.5;
        color.g += 0.3 * cyanAmount;
        color.b += 0.5 * cyanAmount;
    }
    
    // Subtle noise/grain
    float grain = hash(uv * 1000.0 + t) * 0.03;
    color += grain;
    
    // Ensure brightness
    color = clamp(color, 0.0, 1.0);
    
    gl_FragColor = vec4(color, 1.0);
}