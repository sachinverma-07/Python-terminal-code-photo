import os, random, shlex, shutil, sys, time
from PIL import Image, ImageFilter, ImageOps

RAMP = " .:-=+*xoaOZ0#%&8B@$"
GREENS = (22, 28, 34, 40, 46, 83, 157)
NOISE = "01ABCDEF<>[]{}#$%&*+=?"

def esc(color, char):
    return f"\033[38;5;{color}m{char}"

def type_out(text):
    for char in text:
        print("\033[38;5;46m" + char, end="", flush=True)
        time.sleep(0.03)
    print()

def portrait(path):
    img = ImageOps.exif_transpose(Image.open(path)).convert("L")
    cols, rows = shutil.get_terminal_size()
    width = min(cols - 1, int((rows - 3) * img.width / img.height * 2))
    width = max(20, width)
    height = max(1, round(width * img.height / img.width * 0.5))
    img = img.resize((width, height), Image.LANCZOS)
    img = img.filter(ImageFilter.UnsharpMask(1.2, 150, 2))
    img = ImageOps.autocontrast(img, cutoff=1)
    grid = []
    for y in range(height):
        row = []
        for x in range(width):
            v = img.getpixel((x, y)) / 255
            if v < 0.03:
                row.append((" ", 16))
            else:
                char = RAMP[max(1, round(v ** 0.8 * (len(RAMP) - 1)))]
                row.append((char, GREENS[min(6, int(v * 7))]))
        grid.append(row)
    return grid

def rain(grid):
    height, width = len(grid), len(grid[0])
    trail = 8
    start = [random.randint(0, height) for _ in range(width)]
    print("\033[2J\033[?25l", end="")
    for step in range(2 * height + trail + 1):
        frame = "\033[H"
        for y in range(height):
            for x in range(width):
                gap = step - start[x] - y
                if gap < 0:
                    frame += " "
                elif gap == 0:
                    frame += esc(231, random.choice(NOISE))
                elif gap < trail:
                    frame += esc(GREENS[max(0, 5 - gap)], random.choice(NOISE))
                else:
                    char, color = grid[y][x]
                    frame += esc(color, char)
            frame += "\n"
        print(frame, end="", flush=True)
        time.sleep(0.06)

def main():
    path = sys.argv[1] if len(sys.argv) > 1 else input("Drag your photo here: ")
    path = path.strip()
    if not os.path.isfile(path):
        path = shlex.split(path)[0]
    grid = portrait(os.path.expanduser(path))
    print("\033[2J\033[H", end="")
    for text in ("> INITIALIZING SYSTEM...", "> LOADING IMAGE DATA...",
                 "> DECRYPTING PIXELS...", "> ACCESS GRANTED"):
        type_out(text)
        time.sleep(0.4)
    rain(grid)
    type_out("> IDENTITY RENDERED_")

try:
    main()
except KeyboardInterrupt:
    pass
finally:
    print("\033[0m\033[?25h", end="")