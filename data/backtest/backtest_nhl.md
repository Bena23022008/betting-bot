# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2216, log-loss 0.6451, n=42294, četnost 39 %; 1428 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6477, n=42294, četnost 39 %; 1553 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2313, log-loss 0.7323, n=42294, četnost 39 %; 1996 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1054, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=4754, předpověď 16.0 %, vyšlo 22.4 %
  20–30 %: n=8294, předpověď 25.3 %, vyšlo 28.2 %
  30–40 %: n=9957, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7341, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=5942, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3524, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1171, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=243, předpověď 82.5 %, vyšlo 78.6 %

## Gól
- xG sezóna: Brier 0.1351, log-loss 0.4319, n=42294, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1353, log-loss 0.4332, n=42294, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1375, log-loss 0.4903, n=42294, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4937, n=42294, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1439, log-loss 0.6849, n=42294, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12426, předpověď 5.8 %, vyšlo 6.8 %
  10–20 %: n=14604, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10479, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4152, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=593, předpověď 42.9 %, vyšlo 40.8 %

## SOG 2+
- jen sezóna [NB]: Brier 0.2224, log-loss 0.6362, n=42294, četnost 47 %; 4367 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2225, log-loss 0.6366, n=42294, četnost 47 %; 4827 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2227, log-loss 0.6370, n=42294, četnost 47 %; 4987 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2228, log-loss 0.6373, n=42294, četnost 47 %; 4982 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2230, log-loss 0.6379, n=42294, četnost 47 %; 6628 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2233, log-loss 0.6389, n=42294, četnost 47 %; 7038 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2236, log-loss 0.6396, n=42294, četnost 47 %; 7241 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2237, log-loss 0.6400, n=42294, četnost 47 %; 7253 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2286, log-loss 0.6529, n=42294, četnost 47 %; 5581 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6576, n=42294, četnost 47 %; 7435 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6810, n=42294, četnost 47 %; 10646 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2380, log-loss 0.6903, n=42294, četnost 47 %; 5989 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2407, log-loss 0.6994, n=42294, četnost 47 %; 7829 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **jen sezóna [NB]**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=247, předpověď 7.1 %, vyšlo 19.0 %
  10–20 %: n=2747, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=6338, předpověď 25.5 %, vyšlo 29.2 %
  30–40 %: n=7946, předpověď 35.0 %, vyšlo 36.7 %
  40–50 %: n=7541, předpověď 44.9 %, vyšlo 44.8 %
  50–60 %: n=6794, předpověď 55.3 %, vyšlo 56.2 %
  60–70 %: n=6314, předpověď 64.6 %, vyšlo 64.6 %
  70–80 %: n=3122, předpověď 74.3 %, vyšlo 73.5 %
  80–90 %: n=1232, předpověď 83.5 %, vyšlo 85.2 %

## SOG 3+
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5088, n=42294, četnost 25 %; 280 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5096, n=42294, četnost 25 %; 364 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5108, n=42294, četnost 25 %; 713 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1679, log-loss 0.5101, n=42294, četnost 25 %; 380 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1681, log-loss 0.5106, n=42294, četnost 25 %; 382 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5122, n=42294, četnost 25 %; 839 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5128, n=42294, četnost 25 %; 892 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1690, log-loss 0.5134, n=42294, četnost 25 %; 896 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5242, n=42294, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1735, log-loss 0.5291, n=42294, četnost 25 %; 866 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1788, log-loss 0.5472, n=42294, četnost 25 %; 2099 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5535, n=42294, četnost 25 %; 923 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5634, n=42294, četnost 25 %; 1313 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **jen sezóna [NB]**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=7824, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11505, předpověď 14.7 %, vyšlo 15.3 %
  20–30 %: n=8029, předpověď 24.6 %, vyšlo 24.6 %
  30–40 %: n=6911, předpověď 34.8 %, vyšlo 33.9 %
  40–50 %: n=4535, předpověď 44.5 %, vyšlo 43.7 %
  50–60 %: n=2084, předpověď 54.3 %, vyšlo 51.4 %
  60–70 %: n=1126, předpověď 64.1 %, vyšlo 62.9 %
  70–80 %: n=279, předpověď 73.6 %, vyšlo 69.2 %

## SOG 4+
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3249, n=42294, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3263, n=42294, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3259, n=42294, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3273, n=42294, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3267, n=42294, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3270, n=42294, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3282, n=42294, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3286, n=42294, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3371, n=42294, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3402, n=42294, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=42294, četnost 12 %; 217 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3564, n=42294, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1040, log-loss 0.3628, n=42294, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **jen sezóna [NB]**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22391, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10272, předpověď 14.8 %, vyšlo 13.9 %
  20–30 %: n=5742, předpověď 24.4 %, vyšlo 21.5 %
  30–40 %: n=2304, předpověď 34.1 %, vyšlo 30.1 %
  40–50 %: n=1184, předpověď 44.4 %, vyšlo 40.6 %
  50–60 %: n=340, předpověď 54.2 %, vyšlo 45.6 %
  60–70 %: n=61, předpověď 61.7 %, vyšlo 47.5 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=13933, vyšlo 31.7 %, model čekal 31.3 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21148, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6538, vyšlo 47.0 %, model čekal 48.6 % → rozdíl -1.6 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=7973, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=7922, vyšlo 45.0 %, model čekal 45.5 % → rozdíl -0.5 b.
- SOG 2+ | obránce: n=14825, vyšlo 37.9 %, model čekal 38.2 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15307, vyšlo 63.1 %, model čekal 64.2 % → rozdíl -1.2 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13042, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11434, vyšlo 44.8 %, model čekal 43.7 % → rozdíl +1.1 b.
- SOG 2+ | venku: n=21146, vyšlo 46.6 %, model čekal 48.2 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=27469, vyšlo 52.6 %, model čekal 53.4 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=13933, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21148, vyšlo 25.9 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6538, vyšlo 24.8 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=7973, vyšlo 20.3 %, model čekal 19.4 % → rozdíl +0.9 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=7922, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.8 b.
- SOG 3+ | obránce: n=14825, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15307, vyšlo 39.0 %, model čekal 40.0 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13042, vyšlo 27.2 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11434, vyšlo 23.1 %, model čekal 21.7 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21146, vyšlo 24.7 %, model čekal 25.7 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=27469, vyšlo 29.6 %, model čekal 29.9 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=13933, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21148, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6538, vyšlo 11.6 %, model čekal 12.5 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=7973, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=7922, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=14825, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15307, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13042, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11434, vyšlo 10.5 %, model čekal 9.6 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21146, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=27469, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
