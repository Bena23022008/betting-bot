# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2214, log-loss 0.6446, n=44765, četnost 39 %; 1501 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6474, n=44765, četnost 39 %; 1633 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7327, n=44765, četnost 39 %; 2114 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1110, předpověď 6.8 %, vyšlo 21.5 %
  10–20 %: n=4977, předpověď 16.1 %, vyšlo 22.6 %
  20–30 %: n=8807, předpověď 25.3 %, vyšlo 28.0 %
  30–40 %: n=10555, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7763, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6288, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3764, předpověď 64.5 %, vyšlo 61.9 %
  70–80 %: n=1236, předpověď 73.4 %, vyšlo 69.3 %
  80–90 %: n=251, předpověď 82.5 %, vyšlo 79.3 %

## Gól
- xG sezóna: Brier 0.1349, log-loss 0.4312, n=44765, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1351, log-loss 0.4326, n=44765, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4883, n=44765, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4919, n=44765, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6833, n=44765, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14821, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14085, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9356, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4356, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1864, předpověď 43.7 %, vyšlo 36.9 %
  50–60 %: n=255, předpověď 53.8 %, vyšlo 40.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13157, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15460, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11102, předpověď 24.4 %, vyšlo 24.3 %
  30–40 %: n=4389, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=617, předpověď 42.9 %, vyšlo 41.3 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=44765, četnost 47 %; 4603 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6359, n=44765, četnost 47 %; 4573 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6363, n=44765, četnost 47 %; 6953 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6364, n=44765, četnost 47 %; 5032 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2226, log-loss 0.6367, n=44765, četnost 47 %; 5198 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2227, log-loss 0.6370, n=44765, četnost 47 %; 5200 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6375, n=44765, četnost 47 %; 6960 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6386, n=44765, četnost 47 %; 7387 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6392, n=44765, četnost 47 %; 7588 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2236, log-loss 0.6396, n=44765, četnost 47 %; 7601 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2286, log-loss 0.6529, n=44765, četnost 47 %; 5862 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6575, n=44765, četnost 47 %; 7833 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6811, n=44765, četnost 47 %; 11246 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6900, n=44765, četnost 47 %; 6331 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6991, n=44765, četnost 47 %; 8261 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=294, předpověď 7.1 %, vyšlo 18.7 %
  10–20 %: n=3013, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6348, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7732, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7324, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6433, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6661, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4321, předpověď 74.4 %, vyšlo 69.7 %
  80–90 %: n=2295, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=344, předpověď 92.3 %, vyšlo 89.5 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=275, předpověď 7.2 %, vyšlo 17.1 %
  10–20 %: n=3010, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6760, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8402, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7836, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7404, předpověď 55.1 %, vyšlo 55.9 %
  60–70 %: n=6475, předpověď 64.6 %, vyšlo 65.5 %
  70–80 %: n=3331, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1242, předpověď 83.5 %, vyšlo 84.9 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1670, log-loss 0.5080, n=44765, četnost 25 %; 284 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1673, log-loss 0.5090, n=44765, četnost 25 %; 290 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1675, log-loss 0.5100, n=44765, četnost 25 %; 769 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1677, log-loss 0.5098, n=44765, četnost 25 %; 365 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1679, log-loss 0.5110, n=44765, četnost 25 %; 736 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1679, log-loss 0.5103, n=44765, četnost 25 %; 383 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1681, log-loss 0.5107, n=44765, četnost 25 %; 388 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1685, log-loss 0.5123, n=44765, četnost 25 %; 857 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5129, n=44765, četnost 25 %; 914 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1690, log-loss 0.5135, n=44765, četnost 25 %; 918 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1721, log-loss 0.5244, n=44765, četnost 25 %; 446 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1735, log-loss 0.5292, n=44765, četnost 25 %; 890 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5469, n=44765, četnost 25 %; 2186 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5533, n=44765, četnost 25 %; 970 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5631, n=44765, četnost 25 %; 1384 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9842, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11679, předpověď 14.8 %, vyšlo 16.0 %
  20–30 %: n=7653, předpověď 24.7 %, vyšlo 25.6 %
  30–40 %: n=6569, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4473, předpověď 44.7 %, vyšlo 42.3 %
  50–60 %: n=2438, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1375, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=604, předpověď 74.0 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8444, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12222, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8582, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7150, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=4665, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2250, předpověď 54.4 %, vyšlo 52.4 %
  60–70 %: n=1168, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=279, předpověď 73.7 %, vyšlo 69.5 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0960, log-loss 0.3244, n=44765, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0961, log-loss 0.3258, n=44765, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0962, log-loss 0.3252, n=44765, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0963, log-loss 0.3266, n=44765, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0965, log-loss 0.3261, n=44765, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0967, log-loss 0.3276, n=44765, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0967, log-loss 0.3268, n=44765, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0968, log-loss 0.3271, n=44765, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0969, log-loss 0.3284, n=44765, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0970, log-loss 0.3288, n=44765, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0989, log-loss 0.3372, n=44765, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0992, log-loss 0.3403, n=44765, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1025, log-loss 0.3503, n=44765, četnost 12 %; 224 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3564, n=44765, četnost 12 %; 64 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1039, log-loss 0.3628, n=44765, četnost 12 %; 202 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26102, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9812, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4975, předpověď 24.4 %, vyšlo 23.0 %
  30–40 %: n=2078, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1154, předpověď 44.7 %, vyšlo 39.9 %
  50–60 %: n=461, předpověď 53.9 %, vyšlo 43.2 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23803, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10819, předpověď 14.6 %, vyšlo 13.8 %
  20–30 %: n=6054, předpověď 24.3 %, vyšlo 22.1 %
  30–40 %: n=2441, předpověď 34.2 %, vyšlo 30.4 %
  40–50 %: n=1196, předpověď 44.3 %, vyšlo 39.7 %
  50–60 %: n=379, předpověď 53.8 %, vyšlo 48.3 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14730, vyšlo 31.5 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22371, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=6945, vyšlo 47.0 %, model čekal 48.5 % → rozdíl -1.5 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8426, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8424, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15689, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16177, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13702, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12599, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22394, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29076, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14730, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22371, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=6945, vyšlo 24.7 %, model čekal 25.9 % → rozdíl -1.1 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8426, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8424, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.7 b.
- SOG 3+ | obránce: n=15689, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16177, vyšlo 39.1 %, model čekal 39.9 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13702, vyšlo 27.3 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12599, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=22394, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29076, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=14730, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22371, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=6945, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8426, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8424, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15689, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16177, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13702, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12599, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22394, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.7 b.
- SOG 4+ | útočník: n=29076, vyšlo 14.6 %, model čekal 14.7 % → rozdíl -0.2 b.
