# Art of Liminality — Architecture and Operations

This document is the operational source of truth for building and deploying the Art of
Liminality website.

## Repository and production

- GitHub repository: `ArtofLim/artofliminality`
- Production branch: `main`
- Production domain: <https://www.artofliminality.com>
- `https://artofliminality.com` redirects permanently to the `www` domain.
- Vercel is connected to GitHub and creates deployments from repository branches.
- DNS is administered through IONOS. The Vercel domain screen is authoritative for the
  current DNS target values.

## Directory responsibilities

| Path | Responsibility |
|---|---|
| `src/` | Python source and the authoritative definition of pages, shared layout, styles, structured data, and legal content |
| `static/` | Source assets copied into the generated website |
| `site/` | Generated deployment output committed to Git |
| Root-level HTML and `assets/` | Temporary rollback artifacts retained from the original deployment; not authoritative and not served |

Vercel's project **Root Directory** is configured as `site`. Only files inside `site/`
are publicly deployed. Files such as `src/`, `static/`, `README.md`,
`ARCHITECTURE.md`, and `CLAUDE_CODE_HANDOFF.md` must return 404 from the production
domain.

The repository also contains `vercel.json` documenting `site` as the output directory.
The Vercel project Root Directory setting is the deployment boundary that was verified
in production.

## Build

Run the build from the repository root:

```bash
python3 src/build.py
```

The command regenerates `site/`. Files inside `site/` must never be edited directly
because the next build will overwrite those changes.

## Change and deployment workflow

1. Create a feature branch from the current `main`.
2. Edit files in `src/` or `static/`.
3. Run `python3 src/build.py`.
4. Review the generated changes in `site/`.
5. Commit the source changes and generated `site/` output together.
6. Push the feature branch so Vercel creates a protected Preview deployment.
7. Validate content, navigation, responsive layout, assets, forms, metadata, structured
   data, accessibility, and expected 404 behavior.
8. Merge the approved branch into `main`.
9. Confirm the Production deployment is Ready and verify the custom domains.

Do not hand-edit generated files, push unreviewed changes directly to `main`, or change
DNS and deployment settings as part of an ordinary content update.

## Preview and production deployments

- A push to a feature branch creates a Vercel **Preview** deployment. Preview
  deployments may require Vercel authentication.
- A push or merge to `main` creates the **Production** deployment served by the custom
  domains.
- Each Vercel deployment is immutable. Changing project settings does not alter an
  existing deployment; a new deployment must be created to apply those settings.

## Verification baseline

For every production release:

- `/`, `/about.html`, and other intended pages return 200.
- Public files under `/assets/` load correctly.
- `/sitemap.xml` and `/robots.txt` return 200.
- The apex domain redirects to `https://www.artofliminality.com/`.
- `/src/content.py`, `/static/images/hero.jpg`, `/README.md`,
  `/ARCHITECTURE.md`, and `/CLAUDE_CODE_HANDOFF.md` return 404 and expose no
  repository source.

## Rollback

For an urgent deployment problem, use one of these controlled options:

1. In Vercel, promote or roll back to the last known-good Production deployment.
2. In Git, revert the offending commit on a new branch, review it, and merge the revert
   into `main`.

Do not rewrite published Git history or use destructive resets on the shared
repository.
