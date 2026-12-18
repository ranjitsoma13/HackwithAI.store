# HackWithAI.store

AI prompt packs, debugging guides and a weekly Predict-the-Bug challenge for embedded and Linux engineers. Static site served by GitHub Pages at https://hackwithai.store.

## Connecting the site

Everything is configured in one place: the `CONFIG` block near the bottom of `index.html`. Paste in a URL, commit, push. Any link left empty falls back to the waitlist, labelled "Notify me →" or "Request →", so the page never has a button that does nothing.

| Key | What to paste | Free option |
|---|---|---|
| `waitlistAction` | Your email list's form endpoint | Buttondown: `https://buttondown.com/api/emails/embed-subscribe/USERNAME` |
| `goatcounter` | Your GoatCounter site code | goatcounter.com (free, no cookie banner needed) |
| `buy.*` | One product URL per prompt pack | Gumroad or Lemon Squeezy |
| `book.*` | One booking/intake URL per service | Cal.com (connect Stripe for paid sessions) |

## Weekly routine

1. Copy the latest `_content/challenges/week-NN.md` to the next number and write the new bug: the code, options A-D, `correct`, a short `verdict`, and a full write-up after the `<!-- answer -->` line.
2. Run `python3 _tools/build.py`. The new week goes on the homepage, last week moves to `/challenges/week-N/` with its answer, the welcome page shows last week's answer, and `sitemap.xml` is refreshed.
3. Commit and push.
4. Send a Kit broadcast: this week's puzzle plus a link to last week's write-up.

## Interview questions

Add a file to `_content/interview/` (copy an existing one), run `python3 _tools/build.py`, commit and push. Fill in `field_note:` with your own experience to show a "from the field" box on that page.

Never edit `interview/`, `challenges/`, the CHALLENGE block in `index.html` or the LAST-ANSWER block in `welcome.html` by hand: the build overwrites them.

## Free prompt samples

`_content/prompts/<slug>.md` holds the free sample prompts for each pack (4 per pack), and `python3 _tools/build.py` turns them into `/prompts/` and `/prompts/<slug>/`. Only the samples belong here. The full packs stay in the private `hackwithai-products` folder, because anything in this repo is public. To change a sample, copy a different prompt from the private pack into the file, keep the `<!-- contents -->` list in sync, and rebuild.
