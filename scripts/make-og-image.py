# Creates images/og-image.jpg (1200x630), the picture shown when the site link is shared
# on WhatsApp, Facebook, LinkedIn, X etc. Run: python scripts/make-og-image.py
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = Path(__file__).resolve().parent.parent
FONTS = Path("C:/Windows/Fonts")
W, H = 1200, 630
INK, PAPER, GOLD, GOLD2, MUTED = (14, 17, 22), (244, 239, 231), (200, 164, 106), (227, 201, 149), (150, 155, 164)


def font(name, size):
    for n in name:
        p = FONTS / n
        if p.exists():
            return ImageFont.truetype(str(p), size)
    return ImageFont.load_default()


serif = lambda s: font(["georgia.ttf", "times.ttf"], s)
serif_i = lambda s: font(["georgiai.ttf", "timesi.ttf"], s)
sans = lambda s: font(["segoeui.ttf", "arial.ttf"], s)
sans_b = lambda s: font(["seguisb.ttf", "segoeuib.ttf", "arialbd.ttf"], s)

img = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(img)

# soft gold glow behind the portrait
glow = Image.new("RGB", (W, H), INK)
ImageDraw.Draw(glow).ellipse((760, 70, 1180, 490), fill=(60, 48, 30))
img = Image.blend(img, glow.filter(ImageFilter.GaussianBlur(90)), 1.0)
d = ImageDraw.Draw(img)

# portrait in a gold ring
photo = Image.open(ROOT / "images" / "mehmet-akgul.webp").convert("RGB")
size = 380
photo = photo.resize((size, size), Image.LANCZOS)
mask = Image.new("L", (size, size), 0)
ImageDraw.Draw(mask).ellipse((0, 0, size, size), fill=255)
cx, cy = 975, 300
d.ellipse((cx - size // 2 - 22, cy - size // 2 - 22, cx + size // 2 + 22, cy + size // 2 + 22), outline=(110, 92, 60), width=2)
d.ellipse((cx - size // 2 - 10, cy - size // 2 - 10, cx + size // 2 + 10, cy + size // 2 + 10), outline=GOLD, width=6)
img.paste(photo, (cx - size // 2, cy - size // 2), mask)

# badge
bx, by, br = cx + 135, cy + 140, 62
d.ellipse((bx - br, by - br, bx + br, by + br), fill=INK, outline=PAPER, width=4)
t = "17+"
f = serif(40)
w = d.textlength(t, font=f)
d.text((bx - w / 2, by - 34), t, font=f, fill=GOLD2)
f2 = sans_b(13)
t2 = "YIL TECRÜBE"
w2 = d.textlength(t2, font=f2)
d.text((bx - w2 / 2, by + 14), t2, font=f2, fill=PAPER)

# text block
x = 72
d.text((x, 70), "M", font=serif(54), fill=PAPER)
d.text((x + d.textlength("M", font=serif(54)), 70), "A", font=serif_i(54), fill=GOLD)
d.line((x + 92, 82, x + 92, 122), fill=GOLD, width=2)
d.text((x + 108, 80), "HOTEL MANAGEMENT", font=sans_b(15), fill=PAPER)
d.text((x + 108, 101), "SERVICE", font=sans_b(15), fill=PAPER)

d.text((x, 190), "Mehmet", font=serif(86), fill=PAPER)
d.text((x, 280), "Akgül", font=serif_i(86), fill=GOLD2)

d.text((x, 400), "Otel Müdürü · Otel Yönetimi", font=sans(30), fill=PAPER)
d.text((x, 440), "& Otel Dijital Pazarlama", font=sans(30), fill=PAPER)

d.line((x, 512, x + 60, 512), fill=GOLD, width=2)
d.text((x, 530), "mehmetakgül.com  ·  Türkiye", font=sans_b(22), fill=MUTED)

out = ROOT / "images" / "og-image.jpg"
img.save(out, "JPEG", quality=88, optimize=True, progressive=True)
print(out, img.size, out.stat().st_size // 1024, "KB")
