#!/usr/bin/env python3
"""Portada 1080x1920: fotograma de la animación + pregunta dorada inclinada con contorno oscuro
+ emojis + wordmark DATOPIXEL abajo.
Uso desde Python:  from mk_cover import cover
  cover('fotograma.png', ['¿Un traje que', 'rompió 23 récords?'], ['🏊','😱'], 'portada_A.png', angle=-6, size=96, y0=90)
y0≈90 = texto arriba; y0≈1200–1250 = tercio inferior (evitar chocar con el wordmark en y=1700).
Fotograma: ffmpeg -ss 4 -i video.mp4 -frames:v 1 fotograma.png
Revisar siempre a ojo que el texto no se corte ni tape el elemento principal."""
import sys
from PIL import Image, ImageDraw, ImageFont
BOLD = '/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf'
EMOJI = '/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf'
GOLD = (255, 196, 35, 255); OUTLINE = (60, 35, 5, 255)

def emoji_img(ch, px=100):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new('RGBA', (136, 128), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    return im.resize((px, int(px * 128 / 136)))

def cover(src, lines, emojis, out, angle=-6, size=96, y0=90):
    bg = Image.open(src).convert('RGBA').resize((1080, 1920))
    f = ImageFont.truetype(BOLD, size)
    layer = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(layer)
    y = y0
    for ln in lines:
        w = d.textlength(ln, font=f)
        d.text(((1080 - w) / 2, y), ln, font=f, fill=GOLD, stroke_width=8, stroke_fill=OUTLINE)
        y += int(size * 1.25)
    ew = 100; x = (1080 - (len(emojis) * ew + (len(emojis) - 1) * 12)) // 2
    for e in emojis:
        layer.alpha_composite(emoji_img(e, ew), (x, y + 6)); x += ew + 12
    layer = layer.rotate(angle, resample=Image.BICUBIC, center=(540, y0 + size))
    bg.alpha_composite(layer)
    m = ImageFont.truetype(BOLD, 52); d2 = ImageDraw.Draw(bg); t = 'DATOPIXEL'; w = d2.textlength(t, font=m)
    d2.text(((1080 - w) / 2, 1700), t, font=m, fill=(255, 255, 255, 235), stroke_width=4, stroke_fill=(30, 20, 50, 255))
    bg.convert('RGB').save(out)

if __name__ == '__main__':
    src, l1, l2, out = sys.argv[1:5]
    cover(src, [l1, l2], sys.argv[5:7] or ['❓'], out)
