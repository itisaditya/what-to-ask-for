# What to ask for

You know what you like. You don't know what it's called. This page gives you the word.

**[Open it](https://itisaditya.github.io/what-to-ask-for/)**

![The wall of looks](screenshot.png)

Drag a finger across a picture and the one thing that look can't live without wears off, in its own material: paper tears, dots break up, smoke clears. Let go and it heals.

- **Look.** 94 design looks sorted by feeling, plus 295 design words and 18 screen parts. Circle what you like and the page writes a brief you can paste into an AI tool.
- **Make.** Type your words and get four moving street pieces: neon, painted shutter, bus board, pasted poster. Drag, change letters and paint, save as a video.
- **Reels.** 98 film styles as clips, with voices, bands, instruments and sounds to build a reel brief.
- Search badly. "Glowing signs in rain" finds neon-noir.

On a phone, open the link in Chrome and choose **Add to Home screen**. It runs like an app and updates itself.

## How it's built

Plain HTML, CSS and JavaScript. No framework, no server.

| File | What it does |
| --- | --- |
| `index.html`, `app.css` | The page and its finish |
| `app.js` | Rooms, search, circling, briefs |
| `alive.js` | The shader that makes pictures move and wear off. `HOW` sets it per look |
| `pieces.js`, `desk.js` | The four street pieces and the place you edit them |
| `data.js` | All the words |
| `l/`, `w/` | Pictures, whole and with the key part missing |
| `s/`, `p/` | Film clips and sounds |
| `source/` | How the pictures were drawn, and the first version of the page |

To run it, serve the folder: `python3 -m http.server`, then open `localhost:8000`.

## Credits

- Film clips: [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar) by Lemomo (LemoLab), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), cut to 8 seconds. Memphis Diorama by EianLu, Crayon World 3D by 2nd1st. Footage inside a film keeps its own credits, linked from each clip. Six clips are silent because their narration isn't licensed for reuse.
- Piano: Salamander Grand Piano V3 by Alexander Holm, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/). Drums: MuldjordKit by Lars Muldjord, CC BY 4.0. Other instruments, CC0: Versilian Studios, FreePats, Karoryfer.
- Voices: Kokoro, Apache 2.0.

## Honest notes

- I directed this and Claude wrote the code, the pictures and the text.
- The Madhubani, Gond, Warli and other folk looks are imitations drawn by code. Each look names real examples to go see.
- The style notes are a starting point, not a reference book. Check one before you quote it.
