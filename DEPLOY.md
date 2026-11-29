# Deploying themorcompany.com

Cloudflare Pages deploys this repo. There is no build step: the site is the `public/` folder.

## Pages project settings
- Production branch: `main`
- Framework preset: None
- Build command: leave empty
- Build output directory: `public`

Every merge to `main` goes live. Every pull request gets its own preview address from Cloudflare.

## Custom domain
In the Pages project: Custom domains > Set up a domain > `themorcompany.com`. A domain can only be attached to one Pages project at a time, so remove it from any older project first.

## Editing
- `public/index.html` is the home page, exported from a design tool as one file. Its page markup is the JSON string inside `<script type="__bundler/template">`; colors and copy live there. Fonts, the logo and React are packed in `__bundler/manifest` and should be left as they are.
- The other pages (`recap/`, `terms/`, `privacy/`, `refunds/`, `contact/`, `404.html`) are plain HTML using `styles.css` and `logo.svg`.
- `_headers` sets security headers. Any Content-Security-Policy added there must allow `blob:`, `data:` and inline scripts, or the home page won't load.

## Contact addresses on the site
hello@, studio@ and flywheel@themorcompany.com. They receive mail only once routing is set up on the domain (for example Cloudflare Email Routing).
