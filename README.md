# What to ask for

You know what you like. You don't know what it's called. This page gives you the word.

**[Open it](https://itisaditya.github.io/what-to-ask-for/)**

![The wall of looks](screenshot.png)

94 design looks in 11 families: neon noir, post-apocalyptic, Swiss, Madhubani, truck art, brutalist web and the rest. Tap the picture you keep staring at.

- Four numbers on each picture name what you're seeing, like *rim light* or *negative space*.
- **Take it out** removes the one thing that look can't live without. Minimalism loses its empty space and becomes a fish sale.
- Type your own subject once, and every look writes a sentence you can paste into an AI tool.
- Search badly. "Glowing signs in rain" finds neon-noir.

On a phone, open the link in Chrome and choose **Add to Home screen**. It runs like an app and updates itself.

## How it's built

One HTML file, no framework, no server. Pictures and words live apart from the page, so a new look needs no new page code.

| In `source/` | What it does |
| --- | --- |
| `art/` | Python, GLSL and Blender scripts that draw each picture twice: whole, and with its key part missing |
| `text/` | The words, in plain text files |
| `parse.py`, `build.py` | Turn pictures and words into `atlas.json` |
| `page.html`, `design.js` | The template |
| `make_page.py` | Puts it together as `index.html` |
| `tests/` | Opens every look in Chrome at phone and laptop size |

To change words or layout, edit `atlas.json` or `page.html`, then run `python3 source/make_page.py`. It needs only Python.

Redrawing the pictures is heavier. Run the scripts from inside `source/`. They need ModernGL, Cairo, OpenCV, Pillow and Blender's `bpy`, plus fonts from npm's `@fontsource` (`mkfonts.py` converts them). They were written for one Linux machine, so expect to fix a path or two.

## Honest notes

- I directed this and Claude wrote the code, the pictures and the text.
- The Madhubani, Gond, Warli and other folk looks are imitations drawn by code. Each look names real examples to go see.
- The style notes are a starting point, not a reference book. Check one before you quote it.
