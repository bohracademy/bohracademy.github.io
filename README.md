# Bohr Academy — website

Static site (plain HTML/CSS/JS, no build step) for Bohr Academy: live 1:1 math & science tutoring for US students in grades 6–12.

```
index.html              the page
assets/css/styles.css   all styling
assets/js/main.js       nav, mobile menu, grade tabs, scroll reveals
assets/favicon.svg      logo mark
```

## Publish on GitHub Pages (organization site)

1. In the organization, create a **public** repository named exactly `bohracademy.github.io`
   (org: `bohracademy`).
2. Upload these files to the repo root (or `git push` them to `main`).
3. Repo **Settings → Pages → Build and deployment → Deploy from a branch → `main` / `(root)`**.
4. The site goes live at https://bohracademy.com (custom domain, DNS at Hostinger; the CNAME file must stay) within a minute or two.

## Editing

- **WhatsApp number:** search `919144654084` in `index.html` (international format, no `+`).
- **Copy:** every section is commented in `index.html` (HERO, APPROACH, SUBJECTS, TUTORS, FAQ, CTA).
- **Photos:** hot-linked from Unsplash (free license, credit in footer). Swap any `images.unsplash.com/...` URL to change a photo.
- **Colors & fonts:** CSS variables at the top of `styles.css`.

Preview locally: `python -m http.server 5173` then open http://localhost:5173.

## Subject pages & SEO

Subject/exam landing pages (`/online-math-tutor/`, `/online-physics-tutor/`, …), `404.html`, `sitemap.xml`,
`robots.txt` and the shared footer in `index.html` are generated:

```
python tools/build.py
```

Edit page copy in `tools/pages.py`, then rerun the build and commit.
