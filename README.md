# terrabytesensor.com

Static marketing site for TerraByte, a solar-powered soil moisture sensor. "Data from the ground up."

## Editing

All page copy (English and Spanish) lives in `build.py`. Edit it, then run:

    python3 build.py

That regenerates `index.html`, `privacy.html`, `thanks.html` and the Spanish pages in `es/`. Commit the generated files too: GitHub Pages serves them as-is, with no build step.

- `styles.css`, `favicon.svg`, `images/`: shared by both languages.
- English is the default (`/`); Spanish is at `/es/`. Each page links to its other-language version.
- The contact form posts to FormSubmit, which forwards to terrabytesensor@gmail.com. The first submission sends an activation email to that inbox that must be confirmed once.
- Photos: public-domain USDA photos via Wikimedia Commons.
- `CNAME`: custom domain for GitHub Pages.
