# u.software organization profile

This repository publishes the [udotsoftware organization profile](https://github.com/udotsoftware).

`profile/README.md` is generated from the deployed [u.software portfolio Markdown](https://u.software/index.md). It shares the website's project order, descriptions, taglines, dates, stats, and links,  Logos are linked from the website so asset changes do not require copied images here. Historical images in `profile/assets/` are no longer used by the generated profile.

## Updating the profile

1. Edit the shared portfolio records in `udotsoftware/usoftware-landing` and deploy the website.
2. Run **Sync website profile** in this repository's Actions tab. It also runs hourly at minute 17 as a fallback; GitHub may delay scheduled runs.
3. Verify the workflow succeeded and `profile/README.md` equals https://u.software/index.md.

The workflow uses this repository's built-in `GITHUB_TOKEN` with contents-write permission. It fetches only the public Markdown export, validates it, and commits only when content changed. Failed downloads or validation leave the existing profile intact. No private repository access or extra secrets are required.

For a local update, download the published export, then run:

```sh
curl --fail --show-error --silent https://u.software/index.md -o /tmp/usoftware-portfolio.md
python3 scripts/sync-profile.py /tmp/usoftware-portfolio.md
```

See [AGENTS.md](AGENTS.md) for maintenance rules. Do not manually edit the generated profile.
