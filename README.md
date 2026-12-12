# The Platypus Patrol

A choose-your-own-adventure gamebook set in a riverside suburb of Melbourne.

Felix is late. His scout patrol has gone without him, and a fifty-year-old secret recipe is waiting somewhere on the river. Four acts and an epilogue, 149 illustrated pages, and 61 ways for it to go wrong before you reach the Great Island Cook-Up.

## Read it

Open `index.html` in a browser, or turn on GitHub Pages (Settings → Pages → Deploy from branch → `main`, folder `/ (root)`) to get a shareable link.

## What's in here

| Path | What it is |
| --- | --- |
| `index.html` | The gamebook website: cover, warning page, and every story page and ending |
| `img/` | The 149 illustrations, one per page (`page-001.jpg` to `page-149.jpg`) |
| `story/the-platypus-patrol-and-the-secret-recipe.md` | The full story, using the writing numbering (scenes 1 to 39, detours like 16A, endings E1 to E61) |
| `picture-kit/illustration-prompts.md` | The illustration prompts, one per page, with the style block and cast sheets |
| `picture-kit/` | Scripts and prompts that generated the illustrations with the Gemini API batch mode (see its README) |

The website shuffles the page numbers so readers can't tell a dead end is coming. `picture-kit/prompts.json` maps each website page number to its scene in the story (`draft_label`).

## Picture kit

The kit needs a Gemini API key in the `GEMINI_API_KEY` environment variable. The key is never stored in the repo. Cast sheets and generated pictures are kept out of git by `.gitignore`.
