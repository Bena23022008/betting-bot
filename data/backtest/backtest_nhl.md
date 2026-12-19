# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6451, n=43232, četnost 39 %; 1453 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2226, log-loss 0.6479, n=43232, četnost 39 %; 1587 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7325, n=43232, četnost 39 %; 2043 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1073, předpověď 6.7 %, vyšlo 21.7 %
  10–20 %: n=4843, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8485, předpověď 25.3 %, vyšlo 28.2 %
  30–40 %: n=10179, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7505, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6077, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3617, předpověď 64.5 %, vyšlo 61.9 %
  70–80 %: n=1192, předpověď 73.4 %, vyšlo 68.5 %
  80–90 %: n=247, předpověď 82.5 %, vyšlo 78.9 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4314, n=43232, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1351, log-loss 0.4328, n=43232, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4896, n=43232, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4930, n=43232, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6841, n=43232, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14320, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13616, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=8996, předpověď 24.5 %, vyšlo 23.1 %
  30–40 %: n=4204, předpověď 34.4 %, vyšlo 29.2 %
  40–50 %: n=1817, předpověď 43.7 %, vyšlo 36.9 %
  50–60 %: n=250, předpověď 53.8 %, vyšlo 40.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12703, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=14921, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10721, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4248, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=599, předpověď 42.9 %, vyšlo 40.7 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=43232, četnost 47 %; 4475 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6360, n=43232, četnost 47 %; 4438 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6363, n=43232, četnost 47 %; 6751 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2223, log-loss 0.6362, n=43232, četnost 47 %; 4906 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6365, n=43232, četnost 47 %; 5069 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6368, n=43232, četnost 47 %; 5057 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6376, n=43232, četnost 47 %; 6746 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6385, n=43232, četnost 47 %; 7175 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2233, log-loss 0.6390, n=43232, četnost 47 %; 7379 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=43232, četnost 47 %; 7390 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2284, log-loss 0.6525, n=43232, četnost 47 %; 5677 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2299, log-loss 0.6571, n=43232, četnost 47 %; 7573 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6806, n=43232, četnost 47 %; 10875 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2378, log-loss 0.6896, n=43232, četnost 47 %; 6110 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2405, log-loss 0.6987, n=43232, četnost 47 %; 7984 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=280, předpověď 7.0 %, vyšlo 19.6 %
  10–20 %: n=2921, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=6101, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7495, předpověď 35.0 %, vyšlo 36.1 %
  40–50 %: n=7058, předpověď 44.8 %, vyšlo 43.6 %
  50–60 %: n=6192, předpověď 55.0 %, vyšlo 52.4 %
  60–70 %: n=6439, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4194, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2215, předpověď 84.4 %, vyšlo 80.0 %
  90–100 %: n=337, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=263, předpověď 7.1 %, vyšlo 17.9 %
  10–20 %: n=2903, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6505, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8132, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7548, předpověď 44.8 %, vyšlo 44.9 %
  50–60 %: n=7135, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6271, předpověď 64.6 %, vyšlo 65.5 %
  70–80 %: n=3235, předpověď 74.3 %, vyšlo 73.9 %
  80–90 %: n=1209, předpověď 83.5 %, vyšlo 84.7 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5075, n=43232, četnost 25 %; 287 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5086, n=43232, četnost 25 %; 283 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5095, n=43232, četnost 25 %; 749 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5094, n=43232, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1677, log-loss 0.5098, n=43232, četnost 25 %; 383 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5106, n=43232, četnost 25 %; 722 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5102, n=43232, četnost 25 %; 383 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5119, n=43232, četnost 25 %; 849 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5125, n=43232, četnost 25 %; 899 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5130, n=43232, četnost 25 %; 906 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5239, n=43232, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5288, n=43232, četnost 25 %; 873 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1786, log-loss 0.5466, n=43232, četnost 25 %; 2126 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5532, n=43232, četnost 25 %; 932 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5630, n=43232, četnost 25 %; 1331 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9485, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11305, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7344, předpověď 24.7 %, vyšlo 25.3 %
  30–40 %: n=6380, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4304, předpověď 44.7 %, vyšlo 42.1 %
  50–60 %: n=2370, předpověď 54.4 %, vyšlo 48.5 %
  60–70 %: n=1322, předpověď 64.9 %, vyšlo 60.4 %
  70–80 %: n=590, předpověď 73.9 %, vyšlo 63.4 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8114, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11827, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8245, předpověď 24.7 %, vyšlo 24.8 %
  30–40 %: n=6938, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4512, předpověď 44.5 %, vyšlo 43.7 %
  50–60 %: n=2181, předpověď 54.4 %, vyšlo 52.0 %
  60–70 %: n=1128, předpověď 64.2 %, vyšlo 63.5 %
  70–80 %: n=282, předpověď 73.7 %, vyšlo 69.5 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0958, log-loss 0.3241, n=43232, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0960, log-loss 0.3255, n=43232, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3249, n=43232, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0962, log-loss 0.3263, n=43232, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3258, n=43232, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3273, n=43232, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0966, log-loss 0.3266, n=43232, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0967, log-loss 0.3269, n=43232, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0968, log-loss 0.3281, n=43232, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0969, log-loss 0.3285, n=43232, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0988, log-loss 0.3370, n=43232, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0991, log-loss 0.3401, n=43232, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1024, log-loss 0.3501, n=43232, četnost 12 %; 218 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1030, log-loss 0.3565, n=43232, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1039, log-loss 0.3629, n=43232, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=25187, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9491, předpověď 14.7 %, vyšlo 15.2 %
  20–30 %: n=4797, předpověď 24.4 %, vyšlo 22.7 %
  30–40 %: n=2016, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1107, předpověď 44.7 %, vyšlo 39.7 %
  50–60 %: n=451, předpověď 53.9 %, vyšlo 43.0 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22956, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10439, předpověď 14.7 %, vyšlo 13.8 %
  20–30 %: n=5864, předpověď 24.3 %, vyšlo 21.8 %
  30–40 %: n=2368, předpověď 34.2 %, vyšlo 30.2 %
  40–50 %: n=1160, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=372, předpověď 53.9 %, vyšlo 47.6 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14240, vyšlo 31.7 %, model čekal 31.4 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21622, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6692, vyšlo 47.0 %, model čekal 48.6 % → rozdíl -1.6 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8139, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8111, vyšlo 44.9 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15154, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15643, vyšlo 63.1 %, model čekal 64.2 % → rozdíl -1.1 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13391, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11753, vyšlo 44.6 %, model čekal 43.6 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21610, vyšlo 46.6 %, model čekal 48.1 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=28078, vyšlo 52.5 %, model čekal 53.4 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=14240, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21622, vyšlo 25.9 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6692, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8139, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8111, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.8 b.
- SOG 3+ | obránce: n=15154, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15643, vyšlo 39.0 %, model čekal 39.9 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13391, vyšlo 27.3 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11753, vyšlo 23.0 %, model čekal 21.6 % → rozdíl +1.3 b.
- SOG 3+ | venku: n=21610, vyšlo 24.6 %, model čekal 25.6 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=28078, vyšlo 29.6 %, model čekal 29.8 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=14240, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21622, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6692, vyšlo 11.6 %, model čekal 12.4 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8139, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.8 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8111, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=15154, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15643, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13391, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11753, vyšlo 10.4 %, model čekal 9.5 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21610, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=28078, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
