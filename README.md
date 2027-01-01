# ForgeCMS

A small self-hosted blog and CMS: Flask, MariaDB, Markdown, media uploads, and a real editorial workflow. Built because Daniel always wanted to blog, never had the time, and had no Impressum.

**What you need:** Docker Engine 24+ with Compose v2 (recommended), or Python 3.8+ with MariaDB 10.5+.

**Run it (one command):**

```bash
git clone https://github.com/danielrosemann/forgecms.git && cd forgecms && cp .env.example .env && docker compose up -d --build
# open http://localhost:8000
```

Set at least `SECRET_KEY`, `DB_PASSWORD` and `DB_ROOT_PASSWORD` in `.env` first. Stop with `docker compose down`.

**What actually runs today:** registration and login, admin content management, post workflow `draft → scheduled → published → archived`, preview for unpublished posts, SEO-friendly slugs, image uploads, responsive Bootstrap UI. Honest status: it never went live — no time, and in Germany a blog without an Impressum is a legal risk — so treat it as a learning project and a future base for `d5niel.de`, not a production CMS.

## Start here (beginners)

1. Start it with Docker as above. Containers wait for MariaDB; migrations run automatically.
2. Create an admin user in `flask shell` (see below).
3. Write a draft, preview it, publish it.

Enterprise mode (two instances behind NGINX): `docker compose -f docker-compose.enterprise.yml up -d --build`, entry at `http://localhost`.

Local without Docker: create a venv, `pip install -r requirements.txt`, create the MariaDB database and user, then `flask db upgrade && flask run` on `http://127.0.0.1:5000`.

## Repository layout

- `app/` — Flask app (blueprints, models, app factory)
- `templates/` — Jinja2 templates · `static/` — CSS and uploads
- `migrations/` — database migrations · `wsgi.py` — WSGI entrypoint
- `Dockerfile` / `docker-compose.yml` — single-server deployment

## Licence

MIT for releases from 2026-10-24, see [LICENSE](LICENSE). Older states remain GNU GPLv3.

## Resources

- [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md)
- [Code of conduct](CODE_OF_CONDUCT.md) · [Changelog](CHANGELOG.md)
- [Cheat sheet](cheat-sheet.md)

---

Built by Daniel Rosemann near Frankfurt. Issues and PRs welcome.
Voluntary support only, no SLAs. — Daniel
