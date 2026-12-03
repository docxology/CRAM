# Render the CRAM Research Companion

The [companion sources](manuscript/00-overview.md), [configuration](manuscript/config.yaml), and [bibliography](manuscript/references.bib) are tracked under `docs/manuscript/`. The renderer reads those files directly. Rendering the companion does not run experiments or require a GPU. Use the [upstream reproduction guide](../REPRODUCING.md) for the experiments.

Install uv, Python 3.14, Pandoc with a compatible `pandoc-crossref`, and the TeX dependencies from the [pinned Template setup guide](https://github.com/docxology/template/blob/a3b72e74b11c6f6a9ab7e734715bdc92e58ca962/docs/guides/startup-and-setup.md#phase-0-prerequisites). Run these commands from the root of a clean, committed checkout named `CRAM`. Use an unused sibling path for the Template checkout and a CRAM checkout with no previous render outputs.

```sh
set -eu
CRAM_ROOT="$(pwd -P)"
TEMPLATE_ROOT="$CRAM_ROOT/../cram-render-template"

git clone https://github.com/docxology/template.git "$TEMPLATE_ROOT"
git -C "$TEMPLATE_ROOT" switch --detach a3b72e74b11c6f6a9ab7e734715bdc92e58ca962

cd "$TEMPLATE_ROOT"
uv sync --locked --no-dev --python 3.14
mkdir -p projects/working
ln -s "$CRAM_ROOT" projects/working/CRAM
export TEMPLATE_SKIP_LINK_SYNC=1
uv run --no-sync python scripts/pipeline/stage_03_render.py --project working/CRAM --skip-manuscript-hydration
uv run --no-sync python scripts/pipeline/stage_04_validate.py --project working/CRAM
```

In the CRAM checkout, open `output/pdf/CRAM_combined.pdf` or `output/web/index.html`. Read the validation and provenance reports under `output/reports/`.
