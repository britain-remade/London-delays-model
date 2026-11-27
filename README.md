# London's Delay Tax calculator

Britain Remade's calculator showing what a late planning decision costs a small London builder, for every London borough. It's one self-contained web page with no build step, no server code and no external dependencies.

## What's in this folder

```
index.html                         the calculator (everything is inside this one file)
METHODOLOGY.md                     how the figures are worked out, with sources
images/og-image.png                preview image for links shared on social media (1200 × 630)
images/favicon-64.png              browser tab icon
images/apple-touch-icon.png        icon for phone home screens
images/share-example-hackney.png   an example of the shareable image the calculator creates
data/borough-delays.csv            delay figures by borough and scheme size (what the calculator uses)
data/borough-land-index.csv        the two indexes used to compare land prices between boroughs
data/land-sales-evidence.csv       the 22 real sales behind the plot prices, with source links
data/ldo-mdo-savings.csv           savings under a Local or Mayoral Development Order (for the report)
data/london-planning-delays-by-borough.csv   all decisions incl. refusals (the report's basis)
scripts/build_borough_data.py      rebuilds the delay figures from new Serac exports
```

## Putting it on the website

1. **Set the page address.** Open `index.html` in a text editor and replace all five `{{SITE_URL}}` placeholders with the page's full address, ending in a slash, for example `https://www.britainremade.co.uk/delay-tax/`. They're all near the top, in the `<head>`. Link previews on X, LinkedIn, Facebook and Bluesky won't work until this is done.
2. **Upload** `index.html` and the `images` folder together, keeping the folder structure. The `data`, `scripts` and markdown files are reference material; they don't need to be on the live site.
3. **GitHub Pages** (if that's where it's going): push the folder to the repository, then turn on Pages under *Settings → Pages*, serving from the branch and folder that hold `index.html`.

## Checks before going live

- [ ] **Font licence.** `index.html` contains the FS Elliot fonts (Regular, Bold and Heavy) embedded as web fonts. Britain Remade has a web licence. If the GitHub repository is **public**, confirm the licence also covers the font files being publicly downloadable from the repo; if not, make the repository private and deploy from it.
- [ ] **Serac data.** The page and the `data` files contain borough-level summaries only. The raw Serac files are licensed and are deliberately not included; don't commit them to a public repository. It's worth confirming Serac is happy with the summaries being published (they are credited and linked throughout).
- [ ] **Test the live page** on desktop and phone, in light and dark mode:
  - change project, homes, borough, interest rate and plot price
  - press *Create a shareable image* and *Download image*
  - try each share button
- [ ] **Check the link preview** with each platform's tool, for example LinkedIn Post Inspector and the Facebook Sharing Debugger.

## How it behaves once hosted

- **Share buttons** use the page's own address automatically, so they work wherever the page is hosted. X and Bluesky pre-fill a post with the current result. Facebook and LinkedIn only take the link.
- **Download image** saves a PNG of the current result straight to the user's downloads.
- **No tracking or cookies.** The page loads no external resources.

## Updating the figures

All the data lives in the `<script>` near the bottom of `index.html`:

| What | Where | Notes |
|---|---|---|
| Delay figures | `const BOROUGHS = [...]` | For each borough, `one`, `multi` and `major` hold the 1-home, 2–9-home and 10–25-home figures. `n` is decisions, `late` is the share decided late, and `med`, `p90` and `max` are in **days**. `scripts/build_borough_data.py` regenerates them from new Serac exports. |
| Land sales | `const LAND = {...}` | One line per sale: `[place, description, price, borough, site area m², "stated" or "estimated"]`. The range and median update automatically. |
| Defaults | `const DEFAULTS = {...}` | Interest rate (0.15), share borrowed (0.5) and plot price setting. |
| Project types | `const PROJECTS = [...]` | Homes (typical, min, max), plot size, floor area per home and descriptions. |

The version on claude.ai is separate; changes to this file don't affect it.

## Credits

Planning data: [Serac Technologies](https://seractech.co.uk). Land values: MHCLG. House prices: HM Land Registry UK House Price Index. Design rules: Greater London Authority, *London Small Site Design Code* (draft for consultation, 2026). Analysis and calculator: Britain Remade.
