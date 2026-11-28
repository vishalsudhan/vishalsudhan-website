# vishalsudhan.com

Personal website of Vishal Sudhan, AI-first digital transformation consultant in Doha, Qatar.

## How it works

- `content.py` holds the site text and data (services, expertise, FAQs, testimonials, timeline).
- `insights/*.md` are the articles (front matter + Markdown).
- `assets/` holds CSS, JavaScript, images and icons.
- `build.py` generates the static site into `dist/`.

## Build

```
pip install -r requirements.txt
python3 build.py
```

## Hosting (Cloudflare Workers, static assets)

- `wrangler.jsonc` tells Cloudflare to serve the `dist/` folder.
- Cloudflare build settings: build command empty, deploy command `npx wrangler deploy`.
- Every push to `main` deploys automatically.
