# Platypus Patrol picture kit

Makes all 149 website pictures with the Gemini API, in one batch.
Each picture is saved as `page-NNN.png`, matching the page numbers on the website.

You need a computer (Mac or Windows) with Python 3.9 or newer.

## One-time setup

1. Get an API key: go to https://aistudio.google.com, sign in, and choose **Get API key**.
   Image generation needs billing turned on for the key's project. Set a budget alert while you're there.
2. Unzip this folder somewhere easy, like your Desktop.
3. Open a terminal in the folder:
   - Mac: right-click the folder in Finder, then **New Terminal at Folder**.
   - Windows: open the folder, click the address bar, type `cmd` and press Enter.
4. Install Google's library:

       pip install -U google-genai

5. Give the scripts your key (do this each time you open a new terminal):
   - Mac: `export GEMINI_API_KEY="paste-your-key-here"`
   - Windows: `set GEMINI_API_KEY=paste-your-key-here`

   Keep the key private. Don't paste it into chats or documents.

## Making the pictures

**Step 1. Cast sheets** (3 pictures, about a minute)

    python make_cast.py

Open the `cast` folder and look at them. They decide how everyone looks in all 149 pictures,
so redo any that aren't right, for example `python make_cast.py cast2`.
The sheets have no name labels (image generators garble lettering), so check each person against
the list in `cast_prompts.json`.
You can also replace a sheet with one you made in the Gemini app: save it as `cast/cast2.png`.

**Step 2. Test one page** (optional, 1 picture)

    python test_page.py 2

Page 2 is the tram. Check that "1976" shows under Bernie's sleeve badge and the style looks right.

**Step 3. Send the batch** (all 149 at once)

    python submit_batch.py

**Step 4. Collect the pictures** (up to 24 hours later, often much sooner)

    python fetch_batch.py --wait

The pictures land in the `pictures` folder. Any that failed are listed, and you can
resend just those with `python submit_batch.py --failed`.

To redo particular pages you don't like, send them on their own:

    python submit_batch.py 2 37 88

then run `python fetch_batch.py --wait` again. Only those pages are replaced.

## Which picture is which

`prompts.json` lists every page with its website page number, its label in the draft
(for example `14-2` is scene 14, page 2, and `E32` is ending 32), and the description.

## If something goes wrong

- **Model not found:** Google may have renamed the model. Open `common.py` and change the
  `MODEL` line to another one listed there.
- **Permission or billing error:** check that billing is on for the API key's project.
- **Anything else:** copy the error message (not your key) back to Claude.
