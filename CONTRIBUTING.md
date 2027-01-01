# Contributing

Thank you for considering an improvement to this portfolio project.

## Development setup

The production website is static HTML, CSS, and JavaScript. You can preview it without installing project dependencies:

```bash
python3 -m http.server 8000
```

Open `http://localhost:8000` in a browser.

An optional Flask preview is available through `app.py`. See [README.md](README.md) for the virtual-environment setup.

## Before opening a pull request

Run the built-in checks from the repository root:

```bash
python -m unittest discover -s tests -v
python scripts/validate_site.py
```

The validator checks local `href`, `src`, `srcset`, video `poster`, and object `data` references in root-level HTML files. External URLs are intentionally not fetched.

## Change guidelines

- Keep pull requests focused and describe the reason for the change.
- Preserve responsive behavior and semantic HTML.
- Use descriptive names and keep JavaScript browser-compatible.
- Do not commit credentials, private keys, local environment files, or generated caches.
- Update deployment documentation when a workflow or infrastructure assumption changes.
- Never run a production deployment solely to test a documentation or UI change.

## Pull request description

Include the user-visible change, the validation commands you ran, and any deployment or security implications. Add screenshots for visual changes when they make review easier.
