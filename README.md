# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/reemar128/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/reemar128/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Sum up 26 November's world news in one image — make.fun bounty entry (v2, winner-formula rebuild).

## Run it

```sh
python3 build_image.py
python3 main.py
```

`build_image.py` draws the 1024×1024 front page with Pillow (stdlib + Pillow only, no network, deterministic — two runs produce identical bytes). `main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

## The 32 stories (Thursday 26 November 2026)

All verified against Reuters, AP, BBC, AFP, Guardian, Kyiv Independent, The Times, UEFA and other named outlets. Every story on the page carries its source and a status label (OFFICIAL / CONFIRMED / REPORTED / CLAIM).

1. West Java gold mine toll: 13 dead, 13 still trapped — Reuters · CONFIRMED
2. Bank of Korea raises base rate 25bps to 3.25%; 2026 growth forecast 3.9% — Reuters · OFFICIAL
3. Asian shares bounce: Nikkei +1.6%, Kospi +1.9% — Reuters · REPORTED
4. Oil rises: Brent $94.71, WTI $84.03; no WTI settlement (Thanksgiving) — Reuters · REPORTED
5. Nor'easter batters US East Coast; NYC high-wind warning, gusts to 60 mph — NWS / USA Today · AFP · CONFIRMED
6. California king tides flooding warning — BBC · REPORTED
7. US officials divided over Chinese spying allegations after Jensen Huang's Nvidia return — Reuters · REPORTED
8. India Supreme Court tightens food warning labels — Reuters · OFFICIAL
9. UK set to publish new EU treaties, 10-year termination clause — BBC · OFFICIAL
10. Six consecutive days 2°C above pre-industrial (global record streak) — Guardian · CONFIRMED
11. Duran Duran guitarist Andy Taylor dies at 65 — BBC · AP · CONFIRMED
12. Steelers cut Aaron Rodgers — AP · CONFIRMED
13. Jolie–Pitt settle French winery battle — BBC · CONFIRMED
14. Trump's accounts traded Nvidia 44 times this year — BBC · REPORTED
15. BBC appeals Trump's $10bn lawsuit ruling — BBC · OFFICIAL
16. UK Met Office: fewer frosts, more hot days — BBC · OFFICIAL
17. Ukrainian drones hit Nevinnomyssk Azot fertilizer plant overnight into Thu — Kyiv Independent · REPORTED
18. Gaza overnight strikes, 9 killed incl. Hamas deputy education minister Abu Nada — Reuters · CONFIRMED
19. Russia overnight attack into Thu: 113 drones, 87 downed, 2 killed in Kharkiv — Ukrainian Air Force · OFFICIAL
20. Two grain ships hit near Odesa (100,000+ tonnes) — Reuters · CONFIRMED
21. North Korea suspends military support to Russia per HUR — "Ukraine says" · Kyiv Independent · CLAIM
22. Kremlin accuses Ukraine of spreading war to Mediterranean/Baltic — Reuters · REPORTED
23. Cologne synagogue plot arrests (two Iraqi nationals) — Reuters · OFFICIAL
24. EU €1.6tn budget / Ukraine financing summit — Reuters · REPORTED
25. Dutch chip-curbs warning (MATCH Act) — Reuters · REPORTED
26. London Tube strike (RMT 24h) — The Times · REPORTED
27. Italy asks Germany to intervene over Henkel Ferentino closure — Reuters · REPORTED
28. Pakistan–Saudi–Turkey defence meeting announcement (Islamabad 27–28 Nov) — Reuters · REPORTED
29. NFL Thanksgiving: Bears beat Lions 39–35 — Reuters · AP · CONFIRMED
30. NFL Thanksgiving: Eagles beat Cowboys 39–38 — NY Post · CONFIRMED
31. UEFA Europa League Matchday 5, all 18 games final — UEFA · OFFICIAL
32. Trump Thanksgiving Truth Social post — Reuters · CONFIRMED

## Design

Winner-formula front page: masthead + italic deck of the top 3 stories, stat strip (32 stories · 8 regions · 15 sources · 17 fields) + region bar, 13 drawn vector scenes (3 big features + 10 small cards, all drawn in code — never photos or AI images), UTC timeline, pinned world map (13 pins, numbered by story), numbered list 14–32 in reading order with source + status, named DATE CHECK box listing stories excluded with their real dates, and a footer with the label legend. Scenes are drawn illustrations, not photographs.

---

<sub>Entered on [make.fun](https://make.fun/?ref=arsk6sc9&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
