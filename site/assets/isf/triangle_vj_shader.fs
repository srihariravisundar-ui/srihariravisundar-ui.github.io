/*
{
  "IMPORTED" : [

  ],
  "CATEGORIES" : [
    "Automatically Converted",
    "Shadertoy"
  ],
  "DESCRIPTION" : "Morphing geometric shapes shader for VJ performance",
  "INPUTS" : [
    {
      "NAME": "speed",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 5.0,
      "DEFAULT": 1.0
    },
    {
      "NAME": "distortion",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 1.0,
      "DEFAULT": 0.45
    },
    {
      "NAME": "distortion_speed",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 1.0,
      "DEFAULT": 0.15
    },
    {
      "NAME": "scale",
      "TYPE": "float",
      "MIN": 1.0,
      "MAX": 20.0,
      "DEFAULT": 4.1
    },
    {
      "NAME": "shape_morph",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 4.0,
      "DEFAULT": 0.0
    },
    {
      "NAME": "shape_sides",
      "TYPE": "float",
      "MIN": 3.0,
      "MAX": 8.0,
      "DEFAULT": 3.0
    },
    {
      "NAME": "shape_rotation",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 6.28,
      "DEFAULT": 0.0
    },
    {
      "NAME": "voronoi_blend",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 1.0,
      "DEFAULT": 0.0
    },
    {
      "NAME": "gradient_speed",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 0.2,
      "DEFAULT": 0.01
    },
    {
      "NAME": "gradient_flow",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 0.2,
      "DEFAULT": 0.05
    },
    {
      "NAME": "color_variance",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 1.0,
      "DEFAULT": 0.4
    },
    {
      "NAME": "hue_shift",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 1.0,
      "DEFAULT": 0.0
    },
    {
      "NAME": "saturation",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 2.0,
      "DEFAULT": 1.0
    },
    {
      "NAME": "brightness",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 2.0,
      "DEFAULT": 1.0
    },
    {
      "NAME": "contrast",
      "TYPE": "float",
      "MIN": 0.5,
      "MAX": 2.0,
      "DEFAULT": 1.0
    },
    {
      "NAME": "wave_frequency",
      "TYPE": "float",
      "MIN": 0.0,
      "MAX": 2.0,
      "DEFAULT": 0.7
    }
  ]
}
*/


/* ice and fire, by mattz
   License Creative Commons Attribution-NonCommercial-ShareAlike 3.0 Unported License.

   Enhanced with shape morphing by request
*/
const float s3 = 1.7320508075688772;
const float i3 = 0.5773502691896258;

const mat2 tri2cart = mat2(1.0, 0.0, -0.5, 0.5*s3);
const mat2 cart2tri = mat2(1.0, 0.0, i3, 2.0*i3);

//////////////////////////////////////////////////////////////////////
// Shape morphing functions

vec2 morphToShape(vec2 p, float morph) {
    vec2 result = p;
    
    // Morph modes:
    // 0.0-1.0: Triangle to Square
    // 1.0-2.0: Square to Hexagon
    // 2.0-3.0: Hexagon to Circle
    // 3.0-4.0: Circle to N-gon (based on shape_sides)
    
    if (morph < 1.0) {
        // Triangle to Square morph
        vec2 square = sign(p) * vec2(max(abs(p.x), abs(p.y)));
        result = mix(p, square, morph);
    } else if (morph < 2.0) {
        // Square to Hexagon
        vec2 square = sign(p) * vec2(max(abs(p.x), abs(p.y)));
        float angle = atan(p.y, p.x);
        float r = length(p);
        float hexAngle = 3.14159 / 3.0;
        float sector = floor(angle / hexAngle + 0.5);
        vec2 hex = r * vec2(cos(sector * hexAngle), sin(sector * hexAngle));
        result = mix(square, hex, morph - 1.0);
    } else if (morph < 3.0) {
        // Hexagon to Circle
        float angle = atan(p.y, p.x);
        float r = length(p);
        float hexAngle = 3.14159 / 3.0;
        float sector = floor(angle / hexAngle + 0.5);
        vec2 hex = r * vec2(cos(sector * hexAngle), sin(sector * hexAngle));
        vec2 circle = normalize(p) * length(p);
        result = mix(hex, circle, morph - 2.0);
    } else {
        // Circle to N-gon
        vec2 circle = normalize(p) * length(p);
        float angle = atan(p.y, p.x);
        float r = length(p);
        float sides = floor(shape_sides);
        float ngonAngle = 6.28318 / sides;
        float sector = floor(angle / ngonAngle + 0.5);
        vec2 ngon = r * vec2(cos(sector * ngonAngle), sin(sector * ngonAngle));
        result = mix(circle, ngon, morph - 3.0);
    }
    
    // Apply rotation
    float c = cos(shape_rotation);
    float s = sin(shape_rotation);
    mat2 rot = mat2(c, -s, s, c);
    result = rot * result;
    
    return result;
}

//////////////////////////////////////////////////////////////////////
// cosine based palette 

vec3 pal( in float t ) {
    
    const vec3 a = vec3(0.5);
    const vec3 b = vec3(0.5);
    vec3 c = vec3(0.8, 0.8, 0.5);
    vec3 d = vec3(0, 0.2, 0.5);
    
    d.x += hue_shift;
    
    return clamp(a + b*cos( 6.28318*(c*t+d) ), 0.0, 1.0);
    
}

//////////////////////////////////////////////////////////////////////

#define HASHSCALE1 .1031
#define HASHSCALE3 vec3(443.897, 441.423, 437.195)

float hash12(vec2 p) {
    vec3 p3  = fract(vec3(p.xyx) * HASHSCALE1);
    p3 += dot(p3, p3.yzx + 19.19);
    return fract((p3.x + p3.y) * p3.z);   
}

vec2 hash23(vec3 p3) {
	p3 = fract(p3 * HASHSCALE3);
    p3 += dot(p3, p3.yzx+19.19);
    return fract((p3.xx+p3.yz)*p3.zy);
}

//////////////////////////////////////////////////////////////////////

vec3 bary(vec2 v0, vec2 v1, vec2 v2) {
    float inv_denom = 1.0 / (v0.x * v1.y - v1.x * v0.y);
    float v = (v2.x * v1.y - v1.x * v2.y) * inv_denom;
    float w = (v0.x * v2.y - v2.x * v0.y) * inv_denom;
    float u = 1.0 - v - w;
    return vec3(u,v,w);
}

//////////////////////////////////////////////////////////////////////

float dseg(vec2 xa, vec2 ba) {
    return length(xa - ba*clamp(dot(xa, ba)/dot(ba, ba), 0.0, 1.0));
}

//////////////////////////////////////////////////////////////////////

vec2 randCircle(vec3 p) {
    vec2 rt = hash23(p);
    float r = sqrt(rt.x);
    float theta = 6.283185307179586 * rt.y;
    return r*vec2(cos(theta), sin(theta));
}

//////////////////////////////////////////////////////////////////////

vec2 randCircleSpline(vec2 p, float t) {
    float t1 = floor(t);
    t -= t1;
    
    vec2 pa = randCircle(vec3(p, t1-1.0));
    vec2 p0 = randCircle(vec3(p, t1));
    vec2 p1 = randCircle(vec3(p, t1+1.0));
    vec2 pb = randCircle(vec3(p, t1+2.0));
    
    vec2 m0 = 0.5*(p1 - pa);
    vec2 m1 = 0.5*(pb - p0);
    
    vec2 c3 = 2.0*p0 - 2.0*p1 + m0 + m1;
    vec2 c2 = -3.0*p0 + 3.0*p1 - 2.0*m0 - m1;
    vec2 c1 = m0;
    vec2 c0 = p0;
    
    return (((c3*t + c2)*t + c1)*t + c0) * 0.8;
}

//////////////////////////////////////////////////////////////////////

vec2 triPoint(vec2 p, float t) {
    float t0 = hash12(p);
    vec2 basePoint = tri2cart*p;
    vec2 displaced = basePoint + distortion*randCircleSpline(p, distortion_speed*t + t0);
    
    // Apply shape morphing to the displacement
    vec2 morphOffset = morphToShape(displaced - basePoint, shape_morph);
    
    // Blend between original triangular and morphed shape
    return basePoint + mix(displaced - basePoint, morphOffset, smoothstep(0.0, 1.0, shape_morph));
}

//////////////////////////////////////////////////////////////////////
// Voronoi-style distance for alternative tessellation

float voronoiDist(vec2 p, vec2 cellId) {
    vec2 cellCenter = triPoint(cellId, TIME * speed);
    return length(p - cellCenter);
}

//////////////////////////////////////////////////////////////////////

void tri_color(in vec2 p, 
               in vec4 t0, in vec4 t1, in vec4 t2, 
               in float scl,
               in float t,
               inout vec4 cw) {
               
    vec2 p0 = p - t0.xy;
    vec2 p10 = t1.xy - t0.xy;
    vec2 p20 = t2.xy - t0.xy;
    
    vec3 b = bary(p10, p20, p0);
    
    float d10 = dseg(p0, p10);
    float d20 = dseg(p0, p20);
    float d21 = dseg(p - t1.xy, t2.xy - t1.xy);
    
    float d = min(min(d10, d20), d21);
    d *= -sign(min(b.x, min(b.y, b.z))); 

    // Voronoi alternative
    float vd0 = voronoiDist(p, t0.zw);
    float vd1 = voronoiDist(p, t1.zw);
    float vd2 = voronoiDist(p, t2.zw);
    float vmin = min(vd0, min(vd1, vd2));
    
    // Blend between triangle edges and voronoi
    float finalD = mix(d, -vmin * 0.5, voronoi_blend);

    if (finalD < 0.5*scl) {

        vec2 tsum = t0.zw + t1.zw + t2.zw;

        vec3 h_tri = vec3(hash12(tsum + t0.zw),
                          hash12(tsum + t1.zw),
                          hash12(tsum + t2.zw));

        vec2 pctr = (t0.xy + t1.xy + t2.xy) / 3.0;

        float theta = 1.0 + gradient_speed*t;
        vec2 dir = vec2(cos(theta), sin(theta));

        float grad_input = dot(pctr, dir) - sin(gradient_flow*t);

        float h0 = sin(wave_frequency*grad_input)*0.5 + 0.5;

        h_tri = mix(vec3(h0), h_tri, color_variance);

        float h = dot(h_tri, b);

        vec3 c = pal(h);
        
        float gray = dot(c, vec3(0.299, 0.587, 0.114));
        c = mix(vec3(gray), c, saturation);
        
        c = ((c - 0.5) * contrast + 0.5) * brightness;
        c = clamp(c, 0.0, 1.0);
        
        float w = smoothstep(0.5*scl, -0.5*scl, finalD);

        cw += vec4(w*c, w);
        
    }
    
}

//////////////////////////////////////////////////////////////////////

void main() {

	float t = TIME * speed;
    float scl = scale / RENDERSIZE.y;
    
    vec2 p = (gl_FragCoord.xy - 0.5 - 0.5*RENDERSIZE.xy) * scl;
    
    vec2 tfloor = floor(cart2tri * p + 0.5);
    vec2 pts[9];
    for (int i=0; i<3; ++i) {
        for (int j=0; j<3; ++j) {
            pts[3*i+j] = triPoint(tfloor + vec2(i-1, j-1), t);
        }
    }
    
    vec4 cw = vec4(0);
    for (int i=0; i<2; ++i) {
        for (int j=0; j<2; ++j) {
    
            vec4 t00 = vec4(pts[3*i+j  ], tfloor + vec2(i-1, j-1));
            vec4 t10 = vec4(pts[3*i+j+3], tfloor + vec2(i,   j-1));
            vec4 t01 = vec4(pts[3*i+j+1], tfloor + vec2(i-1, j));
            vec4 t11 = vec4(pts[3*i+j+4], tfloor + vec2(i,   j));
          
            tri_color(p, t00, t10, t11, scl, t, cw);
            tri_color(p, t00, t11, t01, scl, t, cw);
           
        }
    }    
        
    gl_FragColor = cw / cw.w;
    
}