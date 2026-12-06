# Words Without Borders

A little museum of meanings beyond translation. Six exhibits — Chinese, French, Japanese, Portuguese, German, Spanish — revealed one at a time.

Made as the interactive companion to the SJTU English III poster **“Why do we still need to learn languages in the age of AI?”**

**Live site:** <https://luyizhang2008.github.io/words-without-borders/> · **Repo:** <https://github.com/LuyiZhang2008/words-without-borders>

## Run locally

Double-click `index.html`, or serve the folder:

```bash
python -m http.server 8000
```

Then open <http://localhost:8000>.

## What is inside

- One self-contained page: HTML + CSS + vanilla JavaScript + inline SVG illustrations.
- No frameworks, no backend, no external fonts, no CDN, no tracking, no paid APIs.
- Pronunciation uses the browser's built-in `speechSynthesis`; if the device has no voice for a language, a written pronunciation guide is shown instead.
- The visitor's own word collection is stored only in `localStorage` (`wwb-collection-v1`).

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The whole museum |
| `404.html` | Friendly fallback for GitHub Pages |
| `.nojekyll` | Serve files as-is on GitHub Pages |
| `部署记录.md` | Hosting research and deployment log (Chinese) |
| `二维码/` | 1600 px PNG and vector SVG QR codes for the poster |
| `tools/make_qr.py` | Regenerates both QR codes from a URL |

## Interaction

1. Intro → **Enter the museum**
2. Each exhibit: illustration only → tap the plate → the word appears → definition, pronunciation, context and a question fade in → **Next exhibit**
3. After six exhibits: **What word would you share with the world?** → saved locally
4. **Explore the museum again** resets the visit but keeps the visitor's collection.
