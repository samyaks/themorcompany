# Deploying themorcompany.com

Cloudflare deploys this repo. There is no build step: the site is the `public/` folder.

## Cloudflare setup
The site runs as a Cloudflare Worker with static assets, connected to this repo (Workers Builds). `wrangler.jsonc` tells it to serve `public/` and to use `public/404.html` for missing pages.
- Production branch: `main`
- Build command: leave empty
- Deploy command: `npx wrangler deploy`

Every merge to `main` builds and goes live.

If a merge doesn't build, check that Cloudflare's GitHub app can see this repo: GitHub > Settings > Applications > Cloudflare Workers and Pages > Configure > Repository access. Then check the Worker's Settings > Builds shows this repo on `main`. Cloudflare only builds pushes made after the link is in place.

## Custom domain
In the Worker: Settings > Domains & Routes > `themorcompany.com`. A domain can only point at one project at a time.

## Editing
- `public/index.html` is the home page, exported from a design tool as one file. Its page markup is the JSON string inside `<script type="__bundler/template">`; colors and copy live there. Fonts, the logo and React are packed in `__bundler/manifest` and should be left as they are.
- The other pages (`recap/`, `terms/`, `privacy/`, `refunds/`, `contact/`, `404.html`) are plain HTML using `styles.css` and `logo.svg`.
- `_headers` sets security headers. Any Content-Security-Policy added there must allow `blob:`, `data:` and inline scripts, or the home page won't load.

## Product buttons
Every "Try" button on the site links to `/go/recap` or `/go/flywheel`. `public/_redirects` decides where those go, so a product going live is a small change there: when Flywheel is live, swap its two active lines for the commented ones under them and merge. Today `/go/recap` goes to `https://recap.themorcompany.com/` and `/go/flywheel` goes to `/flywheel/`, because Flywheel isn't deployed yet. Its planned address is `flywheel.themorcompany.com`.

## Flywheel guides
The ten industry guides at `/flywheel/guides/` are built from the markdown in `content/guides/`. To change one, edit its `.md` file, run `python3 tools/build_guides.py` (needs pandoc) and commit both the `.md` and the generated pages. The script also rewrites `public/sitemap.xml`, so run it after adding any page. `content/` and `tools/` are not served; only `public/` is.

## Contact addresses on the site
hello@, studio@ and flywheel@themorcompany.com. They receive mail only once routing is set up on the domain (for example Cloudflare Email Routing).
