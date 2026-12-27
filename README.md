# framework.grit.hr

Public description of the GRIT Framework. The framework code is in a separate private repository.

## Edit

Pages are Markdown files in `docs/`. Add papers to `docs/publications.md`.

```bash
pip install -r requirements.txt
sphinx-build -W -b html docs _build/html
```

## Publish

1. This repository must be public (GitHub Pages from a private repository needs a paid plan).
2. In **Settings > Pages**, set **Source** to **GitHub Actions**, then run the **Pages** workflow.
3. In **Settings > Pages**, enter `framework.grit.hr` as the custom domain.
4. In the Hostinger DNS zone of `grit.hr`, remove every existing record named `framework`, then add a `CNAME` record: name `framework`, target `mgrubisic.github.io`.
5. When the DNS check passes, turn on **Enforce HTTPS**.

Later, every push to `main` publishes the site.
