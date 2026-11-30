# BIOME / OS · Profile setup and customization

This is the GitHub profile README package for `github.com/ani12004/ani12004`. It includes locally bundled artwork, the BRINK project illustration and an optional public-repository activity panel.

## Install on Windows

1. Download or clone the profile repository: `https://github.com/ani12004/ani12004`.
2. Extract this package.
3. Copy the package contents into the profile repository root, preserving the `.git` directory in the cloned repository.
4. Review the changed files, then publish them:

```bat
git add README.md SETUP.md assets tools .github/workflows
git status
git diff --cached
git commit -m "Update profile with BRINK project and BIOME artwork"
git push origin main
```

Do not copy this package's files over an unrelated repository. Do not use force-push to publish the profile.

## Artwork

The README uses local images from `assets/`; it does not hotlink to an external design mockup.

- `assets/brink-hero.png`: new BIOME × BRINK profile banner.
- `assets/brink-landscape-source.jpg`: bundled landscape source used to compose the banner.
- `assets/project-brink.png`: BRINK Discord bot project illustration. It is artwork, not a screenshot.
- `assets/project-prompt.png`, `assets/project-gini.png`, `assets/project-quantum.png`: other selected project cards.
- `assets/ecosystem.png` and `assets/stack-ribbon.png`: technical ecosystem and stack panels.
- `assets/pipeline-loop.gif`: animated engineering workflow.
- `assets/activity.svg`: self-hosted public-repository activity snapshot.

To recompose the BRINK banner after changing the source image, run:

```bat
python -m pip install pillow
python tools\compose_brink_artwork.py
```

To regenerate the vector-based BIOME artwork, install Pillow and CairoSVG, then run:

```bat
python -m pip install pillow cairosvg
python tools\generate_assets.py
```

The vector artwork generator also creates `project-brink.png`; it does not require access to the BRINK repository.

## Optional repository signal

The included `.github/workflows/refresh-biome.yml` workflow can refresh `assets/activity.svg` once daily or manually from the Actions tab.

1. Open the profile repository's **Actions** tab.
2. Select **Refresh BIOME OS repository signal**.
3. Use **Run workflow** on `main`.
4. Ensure repository settings permit the workflow's `GITHUB_TOKEN` to write repository contents if GitHub reports a permissions error.

The workflow reads public repositories only. It writes `assets/activity.svg` and commits only when the generated file changes. GitHub may delay scheduled workflow runs, so the panel is not real-time telemetry.

## Customization

- `README.md`: profile content, selected builds, sections and links.
- `tools/compose_brink_artwork.py`: composes the profile banner from its bundled landscape image.
- `tools/generate_assets.py`: generates the vector-based cards, diagrams and animated workflow.
- `.github/workflows/refresh-biome.yml`: optional repository activity refresh.

The BRINK project is presented without a source-code link. Keep that card unlinked while its repository remains private.

## GitHub README constraints

GitHub strips custom JavaScript, style tags and much CSS in READMEs. This design uses local PNG/GIF/SVG artwork, standard Markdown, HTML tables, working anchor links and interactive `<details>` elements. A fully interactive product experience requires a separately hosted application; the profile README stays within GitHub's supported rendering model.
