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

## Hosting (Cloudflare Pages)

- Build command: *(leave empty)*. `dist/` is committed already built.
- Build output directory: `dist`
- `dist/404.html` is served automatically for missing pages.

Every push to `main` deploys automatically.
