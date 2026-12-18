# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6449, n=42988, četnost 39 %; 1443 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6477, n=42988, četnost 39 %; 1576 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2314, log-loss 0.7322, n=42988, četnost 39 %; 2026 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1064, předpověď 6.7 %, vyšlo 21.6 %
  10–20 %: n=4822, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8442, předpověď 25.3 %, vyšlo 28.2 %
  30–40 %: n=10114, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7464, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6039, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3600, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1184, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=245, předpověď 82.5 %, vyšlo 78.8 %

## Gól
- xG sezóna: Brier 0.1351, log-loss 0.4318, n=42988, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1353, log-loss 0.4331, n=42988, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1375, log-loss 0.4899, n=42988, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4934, n=42988, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6847, n=42988, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14244, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13536, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=8942, předpověď 24.5 %, vyšlo 23.1 %
  30–40 %: n=4180, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1808, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=249, předpověď 53.8 %, vyšlo 39.8 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12631, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=14834, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10663, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4221, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=599, předpověď 42.9 %, vyšlo 40.7 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6350, n=42988, četnost 47 %; 4456 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6360, n=42988, četnost 47 %; 4418 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6364, n=42988, četnost 47 %; 6714 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6363, n=42988, četnost 47 %; 4888 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6366, n=42988, četnost 47 %; 5048 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=42988, četnost 47 %; 5038 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2229, log-loss 0.6377, n=42988, četnost 47 %; 6711 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6386, n=42988, četnost 47 %; 7138 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6392, n=42988, četnost 47 %; 7345 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2236, log-loss 0.6396, n=42988, četnost 47 %; 7355 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6526, n=42988, četnost 47 %; 5648 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6572, n=42988, četnost 47 %; 7534 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6807, n=42988, četnost 47 %; 10813 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6898, n=42988, četnost 47 %; 6081 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6989, n=42988, četnost 47 %; 7948 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=276, předpověď 7.0 %, vyšlo 19.6 %
  10–20 %: n=2909, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6058, předpověď 25.4 %, vyšlo 28.8 %
  30–40 %: n=7456, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=7022, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6149, předpověď 55.0 %, vyšlo 52.3 %
  60–70 %: n=6407, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4169, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2205, předpověď 84.4 %, vyšlo 80.0 %
  90–100 %: n=337, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=259, předpověď 7.1 %, vyšlo 17.8 %
  10–20 %: n=2891, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6463, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8091, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7498, předpověď 44.8 %, vyšlo 44.9 %
  50–60 %: n=7098, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6232, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3220, předpověď 74.3 %, vyšlo 73.8 %
  80–90 %: n=1205, předpověď 83.5 %, vyšlo 84.6 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1667, log-loss 0.5073, n=42988, četnost 25 %; 287 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1671, log-loss 0.5084, n=42988, četnost 25 %; 283 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5093, n=42988, četnost 25 %; 748 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5092, n=42988, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5104, n=42988, četnost 25 %; 721 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1677, log-loss 0.5097, n=42988, četnost 25 %; 382 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5101, n=42988, četnost 25 %; 383 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5117, n=42988, četnost 25 %; 848 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1685, log-loss 0.5123, n=42988, četnost 25 %; 898 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5129, n=42988, četnost 25 %; 905 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5237, n=42988, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5286, n=42988, četnost 25 %; 871 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5466, n=42988, četnost 25 %; 2117 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5531, n=42988, četnost 25 %; 931 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5630, n=42988, četnost 25 %; 1327 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9425, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11248, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7297, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=6348, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4276, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2359, předpověď 54.4 %, vyšlo 48.5 %
  60–70 %: n=1314, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=589, předpověď 74.0 %, vyšlo 63.5 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8062, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11763, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8195, předpověď 24.7 %, vyšlo 24.9 %
  30–40 %: n=6907, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4480, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2172, předpověď 54.4 %, vyšlo 52.0 %
  60–70 %: n=1122, předpověď 64.2 %, vyšlo 63.5 %
  70–80 %: n=282, předpověď 73.7 %, vyšlo 69.5 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3242, n=42988, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3256, n=42988, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3250, n=42988, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3264, n=42988, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3259, n=42988, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3274, n=42988, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3267, n=42988, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3270, n=42988, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3283, n=42988, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3286, n=42988, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3372, n=42988, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3403, n=42988, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3502, n=42988, četnost 12 %; 218 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3567, n=42988, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3631, n=42988, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25040, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9442, předpověď 14.7 %, vyšlo 15.2 %
  20–30 %: n=4767, předpověď 24.4 %, vyšlo 22.8 %
  30–40 %: n=2005, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1101, předpověď 44.7 %, vyšlo 39.8 %
  50–60 %: n=450, předpověď 53.9 %, vyšlo 43.1 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22826, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10381, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5824, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2359, předpověď 34.2 %, vyšlo 30.1 %
  40–50 %: n=1154, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=371, předpověď 53.9 %, vyšlo 47.7 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14160, vyšlo 31.7 %, model čekal 31.4 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21501, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6692, vyšlo 47.0 %, model čekal 48.6 % → rozdíl -1.6 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8095, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8074, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15068, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15554, vyšlo 63.0 %, model čekal 64.2 % → rozdíl -1.2 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13301, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11677, vyšlo 44.6 %, model čekal 43.6 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21487, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=27920, vyšlo 52.5 %, model čekal 53.4 % → rozdíl -0.9 b.
- SOG 3+ | bez přesilovky: n=14160, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21501, vyšlo 26.0 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6692, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8095, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8074, vyšlo 22.2 %, model čekal 23.1 % → rozdíl -0.8 b.
- SOG 3+ | obránce: n=15068, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15554, vyšlo 39.0 %, model čekal 40.0 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13301, vyšlo 27.3 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11677, vyšlo 23.0 %, model čekal 21.7 % → rozdíl +1.3 b.
- SOG 3+ | venku: n=21487, vyšlo 24.6 %, model čekal 25.6 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=27920, vyšlo 29.6 %, model čekal 29.9 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=14160, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21501, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6692, vyšlo 11.6 %, model čekal 12.4 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8095, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.8 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8074, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=15068, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15554, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13301, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11677, vyšlo 10.4 %, model čekal 9.5 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21487, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=27920, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
