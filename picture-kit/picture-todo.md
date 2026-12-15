# Picture to-do list

Gemini app edits still to do. Upload the current picture from `img/`, attach any reference listed, and paste the prompt.

## Page 119 (Kat at the table, scene 25)

Kat's outfit changes between 118 and 119, which happen moments apart. Attach `img/page-118.jpg` as the reference.

> Change the old woman's grey jacket and blue scarf to the red cardigan she wears in the attached picture, with no scarf. Keep her face, glasses chain, camera and everything else exactly the same.

## Page 59 (Bernie and Polly on the bench, scene 30)

There's an extra child at the bottom of the picture, seen from behind. Hamish is already at the top right, so this is a fifth scout who shouldn't be there.

> Remove the child at the bottom centre, seen from behind with dark hair and a blue scarf, and fill the space with grass and garden. Keep everything else exactly the same.

## Bernie's American flag patch (several pages)

Bernie's navy jacket has an American flag patch on the sleeve. It's clearly visible on pages **25, 32, 38, 59, 60, 62 and 98**. Do each one in the Gemini app:

> Replace the American flag patch on the old man's navy jacket with a round scout badge. Keep everything else exactly the same.

For 59, you can do this in the same session as the extra-child fix. Future batch redraws already ask for "round scout badges only, no flag patches".

## New page 150 (the Footscray postcard, end of Act Three)

A new page with a placeholder picture. Run it as a batch:

`py submit_batch.py 150`

## E50 "Bath Time" (site page 20)

The story now uses a postcard instead of a smartwatch message, so the old picture of the duck photo on a watch screen no longer fits. Redraw it in the batch:

`py submit_batch.py 20`

## Page 107 (E61 "Objection", council meeting runs late)

Three small things: the clock says nearly midnight but the text says ten o'clock; the lawyer is in a grey suit (he's in a dark navy suit in 23 and 98); and the sleeping Joeys are in cream scout shirts instead of their light blue.

> Change the wall clock to show ten o'clock. Make the lawyer's suit dark navy. Make the sleeping children's shirts light blue, like Joeys. Keep everything else exactly the same.

## Page 26 (the final group photo, Epilogue)

Too many mix-ups for an edit, so redraw it in the batch (the prompt now lists everyone once, with how they look):

`py submit_batch.py 26`

What was wrong: Trish appears twice; Bernie is missing (Polly is wearing his navy jacket); Stevo is drawn as a young man; Hamish and Dimitri are missing, with an extra brown-haired boy in the patrol; the Joeys are in cream shirts; the 1965 stone is a rounded headstone.

## Page 45 (scene 12, three places with old stuff)

Trish's Milk Bar is drawn as a red-brick corner shop, but in page 128 it's a small white weatherboard shop with MILK BAR painted on the front window. Attach `img/page-128.jpg` as the reference.

Felix also has three arms: both arms hang at his sides, and a third hand is at his chin. Do this first, as its own edit:

> Felix has an extra hand at his chin. Remove the hand at his chin, so both his arms hang down at his sides. Keep everything else exactly the same.

Then the milk bar:

> Change the red-brick milk bar on the right into the small white weatherboard milk bar from the attached picture, with MILK BAR painted on its front window. Keep the icy pole flag, the library, the op shop, Felix and everything else exactly the same.
