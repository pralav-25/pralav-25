# Maintaining this profile

Featured card descriptions live in `assets/projects.json`. The scheduled
[asset workflow](../.github/workflows/radar.yml) refreshes API-backed statistics;
project descriptions remain editorial and should describe implemented behavior.
Run `python -m unittest discover -s tests -v` before changing the SVG generators.

The profile banner is `assets/pralav-pairglass.jpg`. It links to the synthetic
Pairglass demo. Its 12 orange points stand for the 12 Hindi cases that changed
from pass to fail. Both GitHub themes use the same image. Keep the banner and
its accessible description in sync.

Run `python scripts/profile_design.py` to regenerate the light and dark
`assets/feature-*.svg` illustrations and the three `assets/link-*.svg` buttons.
The script also produces the previous vector headers for reference and leaves
the JPEG banner alone. Use `--out PATH` to preview the generated SVGs elsewhere.
The scheduled statistics workflow runs separately.

Keep accessible titles and README image descriptions in sync with the visible text.
Project names, descriptions, stacks, and links remain native HTML text rather than
being embedded in the illustrations. Check both light and dark themes, including
a narrow viewport. Profile claims should link to implemented behavior and public
evidence; the native GitHub achievement panel remains the source for earned badges.

If the optional GraphQL contribution request times out or returns incomplete data,
the generator omits its contribution tiles and still renders the available REST
statistics and project cards. It does not turn unavailable counts into zero.

## Preview profile cards

From the repository root, render a preview without replacing the committed assets:

```bash
python scripts/cards.py --user pralav-25 --projects assets/projects.json --out /tmp/pralav-profile-cards
```

Open both `card-stats-dark.svg` and `card-stats-light.svg` in the output directory
to check text and contrast. Public repository statistics work without a token;
contribution and streak tiles require `GITHUB_TOKEN`. Keep the featured-work
table and `assets/projects.json` descriptions consistent when updating a project.

The Braille portrait mode in `scripts/dotify.py` groups source pixels into 2×4
cells. Partial cells at the bottom and right edges are padded with blank dots,
so odd widths and heights that are not multiples of four retain the full image.
