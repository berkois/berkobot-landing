# Berkobot website

The Hebrew and English copy lives in `content.py`. Shared page templates and
routes live in `build.py`. Styles, scripts and fonts are in `assets/`.

Build from the repository root with Python 3. The site has no third-party build
dependencies.

```sh
python3 site/build.py
```

In Cloudflare Pages, use the repository root, the **None** framework preset, build
command `python3 site/build.py` and output directory `site/dist`. Enable branch
previews. The build defaults to `noindex`. Set `BERKOBOT_INDEX=1` in the production
environment when the public domain is ready. Keep the variable unset in Preview.

The packaged site includes the previous `/product` and `/customers` redirects.
The `/about` and `/contact` paths are served from their corresponding directories.
