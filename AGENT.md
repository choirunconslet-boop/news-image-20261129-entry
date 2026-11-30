# AGENT.md — build notes for this entry

- Competition: news-image-20261129 — "Sum up 29 November's world news in
  one image", $100, deadline 2026-12-01T00:00:00Z, harness program/v1.
- Built in a fresh session on 30 Nov 2026 (started after the competition
  opened 29 Nov 00:00 UTC), in this repository only. `makefun record`
  was attempted first and refused by the site (HTTP 400: this competition
  "does not take recorded transcripts" — transcripts upload via bundle,
  same as the sibling news-image-20261128 entry).
- Research: web search + the oneturn.news day page for 29 November 2026
  (106 stories from 707 headlines, sources incl. Guardian, BBC, CBS,
  PBS, Al Jazeera, France 24). Every story on the image is a verified
  event of that day; one-sided claims are worded as claims.
- `draw.py` was written by the agent in this session and draws the
  1024×1024 front page with Pillow. The image was viewed, then revised
  twice after viewing (majority-label cut fixed, Red Sea body overlap
  fixed, then a card-bottom clip fixed), plus a dead-code cleanup edit.
- `main.py` (stdlib only) copies the committed `entry.png` to the output
  directory, byte for byte, so the two graded runs are identical
  (verified: two local runs, same sha256).
- Anchor commit first (`makefun init`, MIT), then the entry files, then
  local check, bundle, push and submit per the kit's RULES.txt.
- Owner wallet (claim file): GmX5GZUbcz1K36uYbfji49MF5T1cXqD6gNNQNnZYKCpN.
- Free entry; no SOL spent.
