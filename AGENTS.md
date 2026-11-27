# Organization profile maintenance

- This is the public profile repository for https://github.com/udotsoftware.
- `profile/README.md` is generated from https://u.software/index.md. Keep its project order, names, descriptions, taglines, established dates, metric values/labels, canonical project URLs, and links exactly aligned with the deployed website. Do not edit it manually or add independent promotional claims.
- Make portfolio content changes in the private `udotsoftware/usoftware-landing` repository's `src/data/site.ts`, following that repo's AGENTS.md. Deploy the website first, then run **Sync website profile** here. Its hourly scheduled run is a fallback. Verify the workflow and compare this README with the deployed export before declaring an update complete.
- `scripts/sync-profile.py` validates the downloaded export before replacing the README. A failed fetch/validation must preserve the existing profile. Never copy private source, credentials, API keys, or internal operational data into this public repository.
- Keep `/llms.txt`, JSON-LD, and sitemap maintenance in the website repository. The sitemap covers canonical HTML pages on u.software, not the external product domains.
- Tautological tests and change-detector tests are harmful. Do not add regression tests without proving a genuine behavior gap.

- Keep the profile concise. Include approved public copy, stats, and links only; omit internal metric commentary and provenance details.
