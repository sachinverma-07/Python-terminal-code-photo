# How to use

## 1. Requirements

- Python 3 (from python.org)
- macOS Terminal

## 2. Get the project

On GitHub, click **Code → Download ZIP** and unzip it. In Terminal, type `cd ` (with a space), drag the project folder into the window and press Enter.

## 3. Install (first time only)

```bash
python3 -m venv venv
venv/bin/python -m pip install -r requirements.txt
```

## 4. Run

Colored portrait:

```bash
venv/bin/python ascii_portrait.py
```

Hacker effect:

```bash
venv/bin/python hacker.py
```

When asked, drag your photo into the Terminal window and press Enter.

## Repeat or change the photo

- Press the **up arrow**, then Enter, to run the last command again.
- To use another photo, run the script again and drag in the new one.

## Tips

- Use a JPG, JPEG or PNG. Export iPhone HEIC photos as JPEG in Preview first.
- A clear, front-facing photo with a plain, dark background works best.
- Maximize the window and press **Cmd and minus** a few times for more detail.
- For a green-on-black look, choose the **Homebrew** profile in Terminal settings.

## Change the speed

Edit the `time.sleep(...)` values in either script. Bigger numbers are slower.

## Problems

| Message | Fix |
|---|---|
| `No module named 'PIL'` | Run the install step, and start scripts with `venv/bin/python` |
| `can't open file` | `cd` into the project folder first |
| `permission denied` on a photo | Put `venv/bin/python hacker.py ` before the photo path |
| `Failed building wheel for Pillow` | Your Python may be too new. Delete the `venv` folder and repeat step 3 with an older version, such as `python3.15` |
