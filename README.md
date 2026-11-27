[![make.fun bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun rank](https://make.fun/badge/news-image-20261127/KaiserHxZ/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127)
[![make.fun reward](https://make.fun/badge/news-image-20261127/KaiserHxZ/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127)

# The World in One Page — Friday, 27 November 2026

A code-drawn newspaper front page (1024×1024 PNG) summing up the world news
reported overnight into Friday 27 November 2026. Six stories in an equal
3×2 grid, plus a ticker with two more. The drawing program is `draw.py`;
`main.ts` copies the finished `entry.png` to the output directory.

Bounty: [Sum up 27 November's world news in one image](https://make.fun/bounty/news-image-20261127) — $100, 50 paid places, entries close 29 November 2026 07:00 WIB.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## Research window (stated honestly)

Research was done on 27 November 2026 between about 01:40 and 02:05 UTC
(08:40–09:05 WIB). That covers the morning of 27 November in Asia-Pacific
time zones and the overnight hours into 27 November in UTC. The stories
below are events of Thursday 26 November in London and New York that were
reported overnight into 27 November UTC, and on 27 November in
Asia-Pacific time zones. **Events later in the day on 27 November 2026,
after about 02:05 UTC, are not covered** — nothing about them is shown
or implied in the image.

## The stories

1. **Thanksgiving storm, United States** — A powerful storm hit the US
   East Coast on Thanksgiving: about 900,000 customers without power and
   the Macy's Thanksgiving Day Parade in New York postponed for the
   first time, to Saturday.
   - Reuters: https://www.reuters.com/business/environment/thanksgiving-storm-knocks-out-power-disrupts-flights-us-east-coast-2026-11-26/
   - The Times: https://www.thetimes.com/us/news-today/article/thanksgiving-macy-parade-postponed-new-york-d03pw77wd
2. **EU summit split, Brussels** — EU leaders wrestled over the
   €1.6 trillion 2028–2034 budget and a €45 billion loan for Ukraine,
   with no deal expected on Thursday; talks were to run into Friday.
   - Reuters (via Devdiscourse): https://www.devdiscourse.com/article/international/4012763-eu-leaders-wrestle-to-le-pen-proof-budget-and-lock-in-ukraine-funding?amp
   - Associated Press: https://www.wcia.com/news/national/ap-eu-leaders-seek-to-bridge-their-differences-and-agree-on-a-budget-deal-and-a-new-loan-for-ukraine/
3. **Nine killed in Gaza** — Israeli airstrikes and gunfire killed at
   least nine Palestinians overnight, medics said, including Khaled Abu
   Nada, the Hamas-appointed deputy education minister, and his wife,
   despite the ceasefire. (An Anadolu-based report counted seven in the
   first attacks; the image uses the Reuters figure, labelled "medics say".)
   - Reuters: https://www.reuters.com/world/middle-east/israel-kills-nine-gaza-including-hamas-appointed-deputy-education-minister-2026-11-26/
   - Muslim Network TV (Anadolu): https://www.muslimnetwork.tv/israeli-attacks-kill-7-palestinians-including-gaza-deputy-education-minister-despite-ceasefire/
4. **Two Italians killed, Kuwait** — A drone strike on an air-defence
   site in Kuwait killed two Italian Rheinmetall Italia technicians.
   Italy and Kuwait blamed Iran; Iran denied any involvement. The image
   shows both the blame and the denial.
   - Reuters: https://www.reuters.com/world/asia-pacific/two-italians-killed-iranian-drone-attack-kuwait-italy-says-2026-11-26/
   - CNN: https://www.cnn.com/2026/11/26/middleeast/italians-killed-iranian-attack-kuwait-intl?cid=external-feeds_iluminar_meta
5. **Refinery fire, Bangkok** — An explosion and fire at Bangchak's
   Phra Khanong refinery shut all production units; Bangkok's Erawan
   centre reported at least seven injured (other reports said nine).
   The image uses "at least 7".
   - Reuters: https://www.reuters.com/business/energy/thailands-bangchak-shuts-all-units-bangkok-refinery-after-fire-2026-11-26/
   - Fox News: https://foxnews.com/world/bangkok-oil-refinery-explosion-injures-least-9-thailand-company-monitoring-air-quality
6. **Mine flood, Bogor, Indonesia** — Flooding at an unauthorised gold
   mine left 13 people dead and 13 missing, with rescuers still
   searching the flooded shafts.
   - People: https://people.com/at-least-13-dead-after-illegal-gold-mine-floods-12281520
   - Finwire: https://finwire.io/news/world-news/at-least-13-dead-in-indonesia-gold-mine-flood-as-rescue-efforts-intensify

Ticker (also reported in the same window):

- **Jazan refinery hit, Saudi Arabia** — A projectile struck Saudi
  Aramco's Jazan refinery, killing a Nepalese worker and halting some
  operations; the Saudi-led coalition blamed the Houthis.
  - CNN: https://www.cnn.com/2026/11/26/middleeast/houthi-saudi-oil-refinery-strike-satellite-imagery-intl?cid=external-feeds_iluminar_meta
  - Reuters (via Daily Fox News): https://dailyfoxnews.com/news/39920/attack-on-saudi-aramco-s-jazan-refinery-kills-worker-halts-some-operations
- **London Tube strike** — RMT drivers began the first of eight winter
  24-hour strikes; disruption ran into Friday 27 November, with the
  Piccadilly, Circle and Waterloo & City lines worst hit.
  - Reuters: https://www.reuters.com/business/world-at-work/london-tube-drivers-kick-off-first-eight-days-winter-strikes-2026-11-26/
  - The Londoner News: https://londonernews.co.uk/local/london-tube-drivers-begin-first-of-eight-days-of-winter-strikes-over-four-day-week-dispute

## How the image was made

Three layout variants were rendered and compared pairwise against the
judge criteria (names the day, breadth, reads clearly, faithful, craft):
a hero panel plus five small panels, an equal 3×2 grid, and a large
left column with a narrow right column. The equal grid won — the other
two clipped panel text and left dead space. A follow-up revision then
fixed the EU panel (removed a stray numeral), spread the storm scene
across its full panel width, anchored the Kuwait blast star to the
ground line, and added a rule between each picture and its label.
`main.ts` run twice writes byte-identical output (verified locally).

## Licence

MIT — see `LICENSE`.
