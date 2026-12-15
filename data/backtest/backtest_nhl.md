# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6450, n=42411, četnost 39 %; 1429 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6476, n=42411, četnost 39 %; 1556 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2313, log-loss 0.7321, n=42411, četnost 39 %; 2002 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1056, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=4767, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8317, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=9979, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7359, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=5963, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3541, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1172, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=243, předpověď 82.5 %, vyšlo 78.6 %

## Gól
- xG sezóna: Brier 0.1351, log-loss 0.4318, n=42411, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1353, log-loss 0.4331, n=42411, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1375, log-loss 0.4901, n=42411, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4935, n=42411, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6851, n=42411, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14063, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13363, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=8803, předpověď 24.5 %, vyšlo 23.2 %
  30–40 %: n=4115, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1793, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=245, předpověď 53.8 %, vyšlo 40.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12464, předpověď 5.8 %, vyšlo 6.8 %
  10–20 %: n=14642, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10506, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4166, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=593, předpověď 42.9 %, vyšlo 40.8 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2219, log-loss 0.6352, n=42411, četnost 47 %; 4410 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2224, log-loss 0.6362, n=42411, četnost 47 %; 4375 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2224, log-loss 0.6366, n=42411, četnost 47 %; 6638 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2225, log-loss 0.6365, n=42411, četnost 47 %; 4838 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2226, log-loss 0.6368, n=42411, četnost 47 %; 4999 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2228, log-loss 0.6372, n=42411, četnost 47 %; 4992 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2230, log-loss 0.6378, n=42411, četnost 47 %; 6639 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2233, log-loss 0.6388, n=42411, četnost 47 %; 7055 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2235, log-loss 0.6395, n=42411, četnost 47 %; 7258 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2237, log-loss 0.6399, n=42411, četnost 47 %; 7271 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6528, n=42411, četnost 47 %; 5591 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6575, n=42411, četnost 47 %; 7450 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6808, n=42411, četnost 47 %; 10676 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2380, log-loss 0.6902, n=42411, četnost 47 %; 6001 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2407, log-loss 0.6994, n=42411, četnost 47 %; 7844 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=273, předpověď 7.0 %, vyšlo 19.8 %
  10–20 %: n=2877, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=5969, předpověď 25.4 %, vyšlo 28.9 %
  30–40 %: n=7361, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=6919, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6053, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6320, předpověď 64.9 %, vyšlo 62.0 %
  70–80 %: n=4124, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2180, předpověď 84.5 %, vyšlo 79.9 %
  90–100 %: n=335, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=256, předpověď 7.1 %, vyšlo 18.0 %
  10–20 %: n=2856, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6373, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=7989, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7379, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7003, předpověď 55.1 %, vyšlo 55.7 %
  60–70 %: n=6145, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3184, předpověď 74.3 %, vyšlo 73.7 %
  80–90 %: n=1195, předpověď 83.5 %, vyšlo 84.7 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5076, n=42411, četnost 25 %; 285 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5087, n=42411, četnost 25 %; 281 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5096, n=42411, četnost 25 %; 741 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5095, n=42411, četnost 25 %; 366 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5107, n=42411, četnost 25 %; 714 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5100, n=42411, četnost 25 %; 380 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5105, n=42411, četnost 25 %; 382 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5121, n=42411, četnost 25 %; 842 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5127, n=42411, četnost 25 %; 893 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5133, n=42411, četnost 25 %; 897 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5241, n=42411, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5290, n=42411, četnost 25 %; 866 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5471, n=42411, četnost 25 %; 2102 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5534, n=42411, četnost 25 %; 924 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5633, n=42411, četnost 25 %; 1314 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9300, předpověď 6.2 %, vyšlo 9.2 %
  10–20 %: n=11100, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7171, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=6274, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4215, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2337, předpověď 54.4 %, vyšlo 48.5 %
  60–70 %: n=1300, předpověď 64.9 %, vyšlo 60.2 %
  70–80 %: n=582, předpověď 74.0 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=7954, předpověď 6.4 %, vyšlo 8.5 %
  10–20 %: n=11613, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8057, předpověď 24.7 %, vyšlo 24.8 %
  30–40 %: n=6819, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4421, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2149, předpověď 54.4 %, vyšlo 51.9 %
  60–70 %: n=1113, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=280, předpověď 73.7 %, vyšlo 69.3 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0959, log-loss 0.3242, n=42411, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0960, log-loss 0.3255, n=42411, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3249, n=42411, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3263, n=42411, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3259, n=42411, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3274, n=42411, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3267, n=42411, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3270, n=42411, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3282, n=42411, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3286, n=42411, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3371, n=42411, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3402, n=42411, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3501, n=42411, četnost 12 %; 217 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3564, n=42411, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1039, log-loss 0.3628, n=42411, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=24698, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9309, předpověď 14.7 %, vyšlo 15.2 %
  20–30 %: n=4705, předpověď 24.4 %, vyšlo 22.8 %
  30–40 %: n=1982, předpověď 34.2 %, vyšlo 29.5 %
  40–50 %: n=1089, předpověď 44.7 %, vyšlo 39.9 %
  50–60 %: n=445, předpověď 53.9 %, vyšlo 43.4 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22526, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10225, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5745, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2330, předpověď 34.2 %, vyšlo 30.0 %
  40–50 %: n=1145, předpověď 44.3 %, vyšlo 40.0 %
  50–60 %: n=367, předpověď 53.9 %, vyšlo 48.0 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=13971, vyšlo 31.7 %, model čekal 31.4 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21209, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6623, vyšlo 46.9 %, model čekal 48.6 % → rozdíl -1.7 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=7993, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=7946, vyšlo 45.0 %, model čekal 45.5 % → rozdíl -0.5 b.
- SOG 2+ | obránce: n=14869, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15346, vyšlo 63.0 %, model čekal 64.2 % → rozdíl -1.2 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13070, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11479, vyšlo 44.7 %, model čekal 43.7 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21202, vyšlo 46.6 %, model čekal 48.2 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=27542, vyšlo 52.6 %, model čekal 53.4 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=13971, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21209, vyšlo 25.9 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6623, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=7993, vyšlo 20.3 %, model čekal 19.4 % → rozdíl +0.9 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=7946, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.8 b.
- SOG 3+ | obránce: n=14869, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15346, vyšlo 39.0 %, model čekal 40.0 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13070, vyšlo 27.2 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11479, vyšlo 23.0 %, model čekal 21.7 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21202, vyšlo 24.6 %, model čekal 25.7 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=27542, vyšlo 29.6 %, model čekal 29.9 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=13971, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21209, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6623, vyšlo 11.5 %, model čekal 12.4 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=7993, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=7946, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=14869, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15346, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13070, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11479, vyšlo 10.5 %, model čekal 9.6 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21202, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=27542, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
