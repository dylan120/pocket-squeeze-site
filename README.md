# Pocket Squeeze Site

Zero-dependency static product, privacy, and support pages for Pocket Squeeze. The structure follows the workspace's proven GitHub Pages pattern while keeping all Pocket Squeeze facts independent.

## Public paths

- `/` — product overview
- `/privacy/` — privacy policy
- `/support/` — support and purchase-restore guidance

## Preview and validate

```bash
python3 -m http.server 8080
python3 scripts/validate_site.py
```

Open `http://localhost:8080/`. The verified support/privacy contact is `dylan120liu@gmail.com`, and the copyright notice is `© 2026 Dylan Liu`. Run the validator again whenever either release fact changes.

## Deploy

Publish this directory from a dedicated repository over HTTPS. For GitHub Pages, push the validated site to the repository's `main` branch, enable Pages from the repository root, and verify all three public paths without authentication. Record the final URLs in `docs/AI_HANDOFF.md` and in the Pocket Squeeze iOS release documents before filling App Store Connect.
