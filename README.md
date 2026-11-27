# Thursday 26 November 2026 — the world in one day, 32 stories

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/reemar128/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/reemar128/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

An entry for the make.fun bounty
[news-image-20261126](https://make.fun/bounty/news-image-20261126):
"Sum up 26 November's world news in one image".

The program writes one image, `entry.png`, summing up Thursday
26 November 2026 in 32 verified stories. Every story on the page
happened on that day — no Wednesday or Friday news slipped in, and
no US market close is shown (US markets were closed for Thanksgiving).

## How it looks

A programmatic newspaper front page (PIL, DejaVu fonts, solid colours,
deterministic bytes — not an AI-generated image):

- Masthead and date band: **THURSDAY 26 NOVEMBER 2026 • 32 STORIES**
- Numbers strip: Brent $94.71, Bank of Korea 3.25%, Nikkei +1.6%,
  113 drones / 87 downed, Bears 39–35
- Seven featured stories with decks
- A drawn world map with seven numbered markers
- A UTC timeline of the day
- The rest of the day's stories, grouped 8–32
- A DATE CHECK box confirming every story is from Thursday 26 November 2026

## The 32 stories

1. West Java gold mine toll rises: 13 confirmed dead, 13 still trapped,
   rescuers resume search Thursday
2. Bank of Korea raises base rate 25bps to 3.25%; lifts 2026 growth
   forecast to 3.9%
3. Asian shares bounce Thursday: Nikkei +1.6%, Kospi +1.9%
4. Oil rises Thursday on supply fears: Brent $94.71, WTI $84.03;
   no WTI settlement (Thanksgiving)
5. Nor'easter batters US East Coast on Thanksgiving: NYC high-wind
   warning, gusts to 60 mph
6. California warns of flooding as king tides peak over Thanksgiving
7. US officials divided over Chinese spying allegations after Jensen
   Huang's return as Nvidia CEO
8. India's Supreme Court: separate front-of-pack warning labels for
   each nutrient of concern
9. UK government set to publish new EU treaties, incl. 10-year
   termination clause
10. World records six consecutive days of temperatures 2°C above
    pre-industrial levels
11. Duran Duran guitarist Andy Taylor dies aged 65
12. Pittsburgh Steelers cut quarterback Aaron Rodgers
13. Angelina Jolie and Brad Pitt settle French winery legal battle
14. Trump's accounts traded Nvidia shares 44 times this year, records show
15. BBC appeals decision to allow Trump's $10bn lawsuit to go ahead
16. UK Met Office: fewer frosts, more hot days as UK seasons shift
17. Ukrainian drones attack Nevinnomyssk Azot fertilizer plant overnight
    into Thursday
18. Israeli airstrikes and gunfire kill at least nine Palestinians in
    Gaza overnight, incl. Hamas deputy education minister Khaled Abu Nada
19. Russia launches large overnight attack on Ukraine into Thursday:
    113 drones, 87 downed; 2 killed in Kharkiv
20. Russia hits two foreign grain ships carrying 100,000+ tonnes near Odesa
21. North Korea temporarily suspends military support to Russia, per
    Ukraine's military intelligence (HUR) — reported as Ukraine's claim
22. Kremlin accuses Ukraine of trying to spread war to the Mediterranean
    and Baltic seas
23. German police arrest two Iraqi nationals over alleged Cologne
    synagogue bomb plot
24. EU leaders meet Thursday over nearly €1.6 trillion seven-year budget,
    incl. up to €100bn for Ukraine
25. Dutch trade minister warns US chip-curbs bill would put Europe at
    "an unacceptable disadvantage"
26. London Tube strike: RMT 24-hour walkout starts at noon Thursday
27. Italy asks Germany to intervene over Henkel's planned closure of its
    Ferentino plant (102 workers)
28. Pakistan, Saudi Arabia and Turkey to hold meeting on mutual defence
    alliance in Islamabad 27–28 Nov
29. NFL Thanksgiving: Chicago Bears beat Detroit Lions 39–35 at Ford
    Field — Caleb Williams 6-yard TD to Rome Odunze with 3 seconds left
30. NFL Thanksgiving: Philadelphia Eagles beat Dallas Cowboys 39–38
    at AT&T Stadium
31. UEFA Europa League Matchday 5, Thursday 26 Nov: all 18 games final
32. Trump posts a grievance-filled Thanksgiving message on Truth Social

Light item (small box only): what's driving up the cost of your
Thanksgiving turkey?

## Run it

```sh
python3 build_image.py   # regenerates entry.png (deterministic)
python3 main.py          # copies entry.png to $MAKEFUN_OUTPUT_DIR/entry.png
```

Requires Python 3.13 and Pillow to build the image; `main.py` itself
uses only the standard library. The image is 1024×1024 RGB, under 1 MiB.

## License

MIT — see [LICENSE](LICENSE).

---
Built for the make.fun bounty — [make.fun/r/arsk6sc9](https://make.fun/r/arsk6sc9)
