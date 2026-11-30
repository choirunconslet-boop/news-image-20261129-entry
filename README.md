# The World — Sunday 29 November 2026

[![make.fun · news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/choirunconslet-boop/news-image-20261129-entry/rank.svg)](https://make.fun/bounty/news-image-20261129/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/choirunconslet-boop/news-image-20261129-entry/reward.svg)](https://make.fun/bounty/news-image-20261129?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261129)

Entry for the make.fun bounty
[Sum up 29 November's world news in one image](https://make.fun/bounty/news-image-20261129)
($100, 50 places paid). The program writes one image to `/output/entry.png`:
a newspaper front page, **THE WORLD**, summing up Sunday 29 November 2026.

## What the image shows

The front page leads with the day's biggest stories, across regions and beats:

- **Spain — right wins a majority.** The conservative People's Party won
  133 seats and the far-right Vox 52 — 185 together, past the 176 needed
  for a majority — ending Pedro Sánchez's eight years as prime minister.
  The Socialists took 115; turnout was the highest in decades. Vox enters
  national government for the first time since the Franco era.
- **Ukraine — 1,246 drones.** Russia says it shot down 1,246 Ukrainian
  drones overnight; strikes across Ukraine killed at least 10 people.
  Zelenskyy said he is ready for a ceasefire along the front line.
- **Red Sea — troops to Riyadh.** Pakistan sent troops to Saudi Arabia
  after Houthi attacks on Jeddah port and Saudi gas sites; the coalition
  downed three cruise missiles and a drone. Iran said two tankers hit
  mines in the Strait of Hormuz.
- **Taiwan — DPP gains, KMT holds Taipei.** The ruling DPP nearly doubled
  the areas it controls; voters also backed ending the nuclear-free
  policy. China said reunification "cannot be stopped".
- **Gaza — force gets go-ahead.** Israel approved a pilot deployment of
  the international stabilisation force for Gaza; Israeli drone strikes
  injured five Palestinians on Sunday.
- **Myanmar — 60+ killed in airstrikes.** The military bombed a wedding
  venue, a market, a school and homes over several days, opposition
  groups said; the toll may reach 70.
- **Also today:** measles deaths hit a historic low, the WHO said;
  Palmeiras beat Estudiantes 1–0 for a fourth Copa Libertadores; France
  won rugby's Nations Championship 40–34; Italy took a fourth straight
  Davis Cup; Antonelli won the Qatar GP; a Binance hack of ~$6.3bn was
  blamed on North Korea; El Niño floods hit Peru and Ecuador; Uganda
  started Africa's first mRNA Ebola vaccine trial. (Tens of thousands
  rallied in Tbilisi for the EU path; a 6.7 quake hit Kamchatka; US forces
  downed six drones over a UK air base; the DEA's cartel tip line angered
  Mexico; a boy was rescued from a 30 m borehole in Indonesia.)

## Sources

All events are from Sunday 29 November 2026 as reported that day by AP,
Reuters, AFP, the Guardian, BBC and Al Jazeera (via public news round-ups
of 29–30 November 2026, incl. oneturn.news' day page for 29 November).
Claims that come from one side are worded as claims ("Russia says…").
No event, quote or number on the image is invented. The image is drawn,
not a photograph — see the footer on the image itself.

## How it works

- `draw.py` draws the front page with Pillow (shapes + text only) and
  writes `entry.png` (1024×1024 PNG, under 1 MiB). It is the provenance
  for the image: re-running it regenerates the same picture.
- `main.py` is the entrypoint the grader runs (Python 3.13, standard
  library only, no network). It copies `entry.png` byte for byte into
  `$MAKEFUN_OUTPUT_DIR` (default `/output`), so both graded runs write
  identical bytes.

Run locally:

```sh
python3 draw.py            # regenerates entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
