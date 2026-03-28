#!/usr/bin/env python3
"""Color palette generator with harmonies and CSS output."""
import sys, colorsys, json

def hex_to_hsl(h):
    h = h.lstrip('#')
    r,g,b = int(h[0:2],16)/255, int(h[2:4],16)/255, int(h[4:6],16)/255
    hu,l,s = colorsys.rgb_to_hls(r,g,b)
    return hu*360, s*100, l*100

def hsl_to_hex(h,s,l):
    r,g,b = colorsys.hls_to_rgb(h/360, l/100, s/100)
    return f'#{int(r*255):02x}{int(g*255):02x}{int(b*255):02x}'

def complementary(h,s,l): return [hsl_to_hex(h,s,l), hsl_to_hex((h+180)%360,s,l)]
def triadic(h,s,l): return [hsl_to_hex((h+i*120)%360,s,l) for i in range(3)]
def analogous(h,s,l): return [hsl_to_hex((h+i*30)%360,s,l) for i in range(-2,3)]
def split_comp(h,s,l): return [hsl_to_hex(h,s,l), hsl_to_hex((h+150)%360,s,l), hsl_to_hex((h+210)%360,s,l)]
def shades(h,s,l,n=5): return [hsl_to_hex(h,s,max(5,l-i*(l/(n-1)))) for i in range(n)]
def tints(h,s,l,n=5): return [hsl_to_hex(h,s,min(95,l+i*((100-l)/(n-1)))) for i in range(n)]

HARMONIES = {'comp':complementary,'triadic':triadic,'analogous':analogous,'split':split_comp}

def preview(colors):
    for c in colors:
        r,g,b = int(c[1:3],16),int(c[3:5],16),int(c[5:7],16)
        print(f"  \033[48;2;{r};{g};{b}m    \033[0m {c}")

if __name__ == '__main__':
    if len(sys.argv) < 2: print(f"Usage: color_palette.py <#hex> [{'|'.join(HARMONIES)}|shades|tints]"); sys.exit(1)
    color = sys.argv[1]
    mode = sys.argv[2] if len(sys.argv) > 2 else 'analogous'
    h,s,l = hex_to_hsl(color)
    if mode in HARMONIES: colors = HARMONIES[mode](h,s,l)
    elif mode == 'shades': colors = shades(h,s,l)
    elif mode == 'tints': colors = tints(h,s,l)
    else: colors = analogous(h,s,l)
    print(f"Base: {color} ({mode})\n")
    preview(colors)
    print(f"\nCSS: {', '.join(colors)}")
