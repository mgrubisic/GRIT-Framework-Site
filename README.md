# framework.grit.hr

Public description of the GRIT Framework. The framework code is in a separate private repository.

## Edit

Pages are Markdown files in `docs/`. Add papers to `docs/publications.md`.

```bash
pip install -r requirements.txt
sphinx-build -W -b html docs _build/html
```

## Publish

1. Make this repository public (GitHub Pages from a private repository needs a paid plan).
2. In **Settings > Pages**, set **Source** to **GitHub Actions**.
3. In the DNS settings of `grit.hr`, add a `CNAME` record: name `framework`, value `mgrubisic.github.io`.
4. In **Settings > Pages**, enter `framework.grit.hr` as the custom domain, then turn on **Enforce HTTPS** when it becomes available.
5. Run the **Pages** workflow. Later, every push to `main` publishes the site.
