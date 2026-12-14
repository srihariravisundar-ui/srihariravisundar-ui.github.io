/*{
    "DESCRIPTION": "Flowing organic lines animation",
    "CREDIT": "Inspired by stage screen animation",
    "ISFVSN": "2",
    "CATEGORIES": ["Generator"],
    "INPUTS": [
        {
            "NAME": "speed",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 0.5
        },
        {
            "NAME": "lineCount",
            "TYPE": "float",
            "MIN": 1.0,
            "MAX": 150.0,
            "DEFAULT": 100.0
        },
        {
            "NAME": "waveAmplitude",
            "TYPE": "float",
            "MIN": 0.1,
            "MAX": 1.0,
            "DEFAULT": 0.3
        },
        {
            "NAME": "yOffset",
            "TYPE": "float",
            "MIN": 0.1,
            "MAX": 1.0,
            "DEFAULT": 0.3
        },
        {
            "NAME": "lineThickness",
            "TYPE": "float",
            "MIN": 0.001,
            "MAX": 0.05,
            "DEFAULT": 0.001
        },
        {
            "NAME": "glowIntensity",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 2.0,
            "DEFAULT": 0.1
        },
        {
            "NAME": "color1",
            "TYPE": "color",
            "DEFAULT": [0.0, 0.8, 1.0, 1.0]
        },
        {
            "NAME": "color2",
            "TYPE": "color",
            "DEFAULT": [0.0, 1.0, 0.6, 1.0]
        },
        {
            "NAME": "color3",
            "TYPE": "color",
            "DEFAULT": [0.3, 0.9, 0.8, 1.0]
        },
        {
            "NAME": "colorMix",
            "TYPE": "float",
            "MIN": 0.0,
            "MAX": 1.0,
            "DEFAULT": 0.5
        }
    ]
}*/

void main() {
    vec2 uv = isf_FragNormCoord;
    vec2 p = uv * 2.0 - 1.0;
    p.x *= RENDERSIZE.x / RENDERSIZE.y;
    
    float t = TIME * speed;
    vec3 col = vec3(0.0);
    
    // Créer plusieurs lignes fluides
    for(float i = 0.0; i < 150.0; i++) {
        if(i >= lineCount) break;
        float offset = i / lineCount;
        
        // Position verticale de base pour chaque ligne
        float baseY = (offset - 0.5)  * yOffset * 10.0;
        
        // Créer des ondulations multiples
        float wave1 = sin(p.x * 2.0 + t + offset * 6.28) * waveAmplitude;
        float wave2 = sin(p.x * 3.5 - t * 0.7 + offset * 3.14) * waveAmplitude * 0.6;
        float wave3 = cos(p.x * 1.5 + t * 1.3 + offset * 4.71) * waveAmplitude * 0.4;
        
        float y = baseY + wave1 + wave2 + wave3;
        
        // Distance à la ligne
        float dist = abs(p.y - y);
        
        // Créer la ligne avec glow
        float line = smoothstep(lineThickness * 2.0, 0.0, dist);
        float glow = exp(-dist * 15.0) * glowIntensity * 0.3;
        
        // Couleurs qui varient selon la position et le temps
        float hue = offset + t * 0.1 + p.x * 0.2;
        
        // Utiliser les couleurs personnalisables
        vec3 lineColor = mix(color1.rgb, color2.rgb, sin(hue * 6.28) * 0.5 + 0.5);
        lineColor = mix(lineColor, color3.rgb, cos(hue * 3.14) * colorMix);
        
        // Ajouter variation de luminosité le long de la ligne
        float brightness = 0.7 + 0.3 * sin(p.x * 4.0 + t + offset * 2.0);
        lineColor *= brightness;
        
        // Accumuler la couleur
        col += lineColor * (line + glow);
    }
    
    // Ajouter un léger gradient de fond
    vec3 bg = mix(vec3(0.02, 0.1, 0.15), vec3(0.0, 0.15, 0.2), uv.y);
    col += bg * 0.3;
    
    // Post-processing pour un look plus doux
    col = pow(col, vec3(0.9));
    
    gl_FragColor = vec4(col, 1.0);
}