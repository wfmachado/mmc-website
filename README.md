# Machados Management & Consulting website

Static site in English, Spanish and Portuguese.

- `src/`: the pages and images, with `{{EMAIL}}`, `{{PHONE}}`, `{{TEL}}` and `{{FORM_ENDPOINT}}` placeholders.
- `config.json`: domain, contact email, phone and form endpoint.
- `python3 build.py`: writes the finished site to `docs/`, which GitHub Pages serves.

To change the email or phone: edit `config.json`, run `python3 build.py`, commit and push.
