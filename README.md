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

1. Update the Predict-the-Bug code, options and explanation in `index.html` (search for `Week #`).
2. Bump `<lastmod>` in `sitemap.xml`.
3. Email the puzzle to the list.
