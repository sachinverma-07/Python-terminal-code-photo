import os, shlex, shutil, sys, time
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageOps

RAMP = " .'`,:;-~+=*ixcoaeOZ0#%&8B@$"
STEPS = (0, 95, 135, 175, 215, 255)
TRUE = os.environ.get("COLORTERM", "").lower() in ("truecolor", "24bit")

def clean(text):
    text = text.strip()
    if os.path.isfile(os.path.expanduser(text)):
        return os.path.expanduser(text)
    try:
        parts = shlex.split(text)
    except ValueError:
        parts = []
    return os.path.expanduser(parts[0] if len(parts) == 1 else text)

def load(path):
    if not path.lower().endswith((".jpg", ".jpeg", ".png")):
        raise ValueError("Use a JPG, JPEG or PNG file")
    img = ImageOps.exif_transpose(Image.open(path)).convert("RGBA")
    back = Image.new("RGBA", img.size, (0, 0, 0, 255))
    return Image.alpha_composite(back, img).convert("RGB")

def color(r, g, b):
    if TRUE:
        return f"\033[38;2;{r};{g};{b}m"
    i, j, k = (min(range(6), key=lambda n: abs(STEPS[n] - v)) for v in (r, g, b))
    n = max(0, min(23, round(((r + g + b) / 3 - 8) / 10)))
    cube = sum((STEPS[a] - v) ** 2 for a, v in zip((i, j, k), (r, g, b)))
    gray = sum((8 + 10 * n - v) ** 2 for v in (r, g, b))
    code = 232 + n if gray < cube else 16 + 36 * i + 6 * j + k
    return f"\033[38;5;{code}m"

def portrait(img):
    width = max(20, min(shutil.get_terminal_size().columns - 1, 180))
    height = max(1, round(width * img.height / img.width * 0.5))

    # Find the near-black background connected to the top and sides
    mask = img.convert("L").filter(ImageFilter.MedianFilter(3))
    mask = mask.point(lambda v: 255 if v <= 7 else 0)
    w, h = mask.size
    edges = [(x, 0) for x in range(w)] + [(x, y) for y in range(h) for x in (0, w - 1)]
    for p in edges:
        if mask.getpixel(p) == 255:
            ImageDraw.floodfill(mask, p, 128)
    mask = mask.point(lambda v: 255 if v == 128 else 0).resize((width, height))

    small = img.resize((width, height), Image.LANCZOS)
    small = small.filter(ImageFilter.UnsharpMask(1.2, 130, 2))
    tone = ImageOps.autocontrast(small.convert("L"), cutoff=1)
    small = ImageEnhance.Color(small).enhance(1.15)

    lines = []
    for y in range(height):
        line = "\033[48;5;16m"
        for x in range(width):
            if mask.getpixel((x, y)) > 127:
                line += " "
                continue
            level = (tone.getpixel((x, y)) / 255) ** 0.8
            rgb = small.getpixel((x, y))
            lift = max(0, 100 - max(rgb)) * 3 // 4
            char = RAMP[max(1, round(level * (len(RAMP) - 1)))]
            line += color(*(v + lift for v in rgb)) + char
        lines.append(line + "\033[0m")
    return lines

def loading():
    for i in range(51):
        bar = "█" * (i // 2) + "░" * (25 - i // 2)
        print(f"\r\033[96m{'|/-'[i % 3]} [{bar}] {i * 2}%\033[0m", end="", flush=True)
        time.sleep(0.1)
    print("\r\033[K", end="")

path = sys.argv[1] if len(sys.argv) > 1 else ""
while True:
    path = path or input("Drag your photo here and press Enter: ")
    try:
        img = load(clean(path))
        break
    except (OSError, ValueError) as e:
        print("Could not open image:", e)
        path = ""

lines = portrait(img)
loading()
for line in lines:
    print(line, flush=True)
    time.sleep(0.15)