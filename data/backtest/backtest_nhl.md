# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2214, log-loss 0.6448, n=42556, četnost 39 %; 1433 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2224, log-loss 0.6474, n=42556, četnost 39 %; 1561 tipů ≥70 %: vyšlo 70 % (čekáno 75 %)
- posl. 10: Brier 0.2312, log-loss 0.7317, n=42556, četnost 39 %; 2009 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1059, předpověď 6.7 %, vyšlo 21.6 %
  10–20 %: n=4782, předpověď 16.1 %, vyšlo 22.4 %
  20–30 %: n=8353, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10007, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7384, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=5981, předpověď 54.7 %, vyšlo 53.4 %
  60–70 %: n=3557, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1174, předpověď 73.4 %, vyšlo 68.6 %
  80–90 %: n=245, předpověď 82.5 %, vyšlo 78.8 %

## Gól
- xG sezóna: Brier 0.1351, log-loss 0.4318, n=42556, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4331, n=42556, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1374, log-loss 0.4898, n=42556, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1382, log-loss 0.4933, n=42556, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6846, n=42556, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14108, předpověď 4.8 %, vyšlo 8.3 %
  10–20 %: n=13410, předpověď 15.0 %, vyšlo 16.2 %
  20–30 %: n=8826, předpověď 24.5 %, vyšlo 23.2 %
  30–40 %: n=4137, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1800, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=244, předpověď 53.8 %, vyšlo 39.8 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=12504, předpověď 5.8 %, vyšlo 6.8 %
  10–20 %: n=14688, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=10545, předpověď 24.5 %, vyšlo 24.4 %
  30–40 %: n=4182, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=597, předpověď 42.9 %, vyšlo 40.9 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2219, log-loss 0.6351, n=42556, četnost 47 %; 4422 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2223, log-loss 0.6361, n=42556, četnost 47 %; 4385 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2224, log-loss 0.6366, n=42556, četnost 47 %; 6653 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2225, log-loss 0.6365, n=42556, četnost 47 %; 4853 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2226, log-loss 0.6368, n=42556, četnost 47 %; 5010 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2227, log-loss 0.6371, n=42556, četnost 47 %; 5007 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2229, log-loss 0.6378, n=42556, četnost 47 %; 6655 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2233, log-loss 0.6388, n=42556, četnost 47 %; 7076 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2235, log-loss 0.6395, n=42556, četnost 47 %; 7279 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2237, log-loss 0.6399, n=42556, četnost 47 %; 7292 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6528, n=42556, četnost 47 %; 5602 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6575, n=42556, četnost 47 %; 7469 tipů ≥70 %: vyšlo 72 % (čekáno 80 %)
- hit rate posl. 10: Brier 0.2373, log-loss 0.6808, n=42556, četnost 47 %; 10711 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2380, log-loss 0.6901, n=42556, četnost 47 %; 6022 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2407, log-loss 0.6993, n=42556, četnost 47 %; 7872 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=273, předpověď 7.0 %, vyšlo 19.8 %
  10–20 %: n=2886, předpověď 16.0 %, vyšlo 22.7 %
  20–30 %: n=5992, předpověď 25.4 %, vyšlo 28.8 %
  30–40 %: n=7382, předpověď 35.0 %, vyšlo 36.0 %
  40–50 %: n=6944, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6079, předpověď 55.0 %, vyšlo 52.4 %
  60–70 %: n=6345, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4134, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2186, předpověď 84.5 %, vyšlo 79.8 %
  90–100 %: n=335, předpověď 92.3 %, vyšlo 89.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=256, předpověď 7.1 %, vyšlo 18.0 %
  10–20 %: n=2862, předpověď 16.2 %, vyšlo 22.1 %
  20–30 %: n=6390, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8019, předpověď 35.1 %, vyšlo 37.0 %
  40–50 %: n=7402, předpověď 44.8 %, vyšlo 44.9 %
  50–60 %: n=7035, předpověď 55.1 %, vyšlo 55.7 %
  60–70 %: n=6170, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3192, předpověď 74.3 %, vyšlo 73.6 %
  80–90 %: n=1198, předpověď 83.5 %, vyšlo 84.6 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5075, n=42556, četnost 25 %; 286 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5085, n=42556, četnost 25 %; 281 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5094, n=42556, četnost 25 %; 742 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1675, log-loss 0.5093, n=42556, četnost 25 %; 368 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5106, n=42556, četnost 25 %; 716 tipů ≥70 %: vyšlo 65 % (čekáno 76 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5098, n=42556, četnost 25 %; 381 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1680, log-loss 0.5103, n=42556, četnost 25 %; 382 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5119, n=42556, četnost 25 %; 844 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5125, n=42556, četnost 25 %; 894 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5131, n=42556, četnost 25 %; 901 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5239, n=42556, četnost 25 %; 439 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5289, n=42556, četnost 25 %; 866 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5468, n=42556, četnost 25 %; 2104 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1792, log-loss 0.5532, n=42556, četnost 25 %; 925 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5: Brier 0.1819, log-loss 0.5631, n=42556, četnost 25 %; 1316 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9332, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11134, předpověď 14.7 %, vyšlo 16.0 %
  20–30 %: n=7205, předpověď 24.7 %, vyšlo 25.2 %
  30–40 %: n=6296, předpověď 35.0 %, vyšlo 33.9 %
  40–50 %: n=4228, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2342, předpověď 54.4 %, vyšlo 48.5 %
  60–70 %: n=1303, předpověď 64.9 %, vyšlo 60.2 %
  70–80 %: n=584, předpověď 74.0 %, vyšlo 63.2 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=7982, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=11641, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8099, předpověď 24.7 %, vyšlo 24.8 %
  30–40 %: n=6839, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4439, předpověď 44.5 %, vyšlo 43.8 %
  50–60 %: n=2156, předpověď 54.4 %, vyšlo 51.9 %
  60–70 %: n=1114, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=281, předpověď 73.7 %, vyšlo 69.4 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0958, log-loss 0.3239, n=42556, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0960, log-loss 0.3253, n=42556, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0960, log-loss 0.3247, n=42556, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0962, log-loss 0.3260, n=42556, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0963, log-loss 0.3256, n=42556, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0965, log-loss 0.3271, n=42556, četnost 12 %; 43 tipů ≥70 %: vyšlo 49 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0966, log-loss 0.3264, n=42556, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0967, log-loss 0.3267, n=42556, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0968, log-loss 0.3279, n=42556, četnost 12 %; 53 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0969, log-loss 0.3283, n=42556, četnost 12 %; 51 tipů ≥70 %: vyšlo 47 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0988, log-loss 0.3368, n=42556, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0991, log-loss 0.3399, n=42556, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1024, log-loss 0.3499, n=42556, četnost 12 %; 217 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1029, log-loss 0.3561, n=42556, četnost 12 %; 63 tipů ≥70 %: vyšlo 43 % (čekáno 74 %)
- posl. 5: Brier 0.1038, log-loss 0.3625, n=42556, četnost 12 %; 199 tipů ≥70 %: vyšlo 47 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=24781, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9348, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4719, předpověď 24.4 %, vyšlo 22.7 %
  30–40 %: n=1987, předpověď 34.2 %, vyšlo 29.5 %
  40–50 %: n=1092, předpověď 44.7 %, vyšlo 39.8 %
  50–60 %: n=446, předpověď 53.9 %, vyšlo 43.3 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=22592, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10270, předpověď 14.7 %, vyšlo 13.7 %
  20–30 %: n=5767, předpověď 24.3 %, vyšlo 21.9 %
  30–40 %: n=2339, předpověď 34.2 %, vyšlo 30.1 %
  40–50 %: n=1145, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=370, předpověď 53.9 %, vyšlo 47.8 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14018, vyšlo 31.7 %, model čekal 31.4 % → rozdíl +0.3 b.
- SOG 2+ | doma: n=21284, vyšlo 48.2 %, model čekal 48.0 % → rozdíl +0.2 b.
- SOG 2+ | druhý zápas za 2 noci: n=6623, vyšlo 46.9 %, model čekal 48.6 % → rozdíl -1.7 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8023, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.5 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=7983, vyšlo 45.0 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=14917, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.4 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=15401, vyšlo 63.0 %, model čekal 64.2 % → rozdíl -1.2 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13112, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=11518, vyšlo 44.7 %, model čekal 43.7 % → rozdíl +1.0 b.
- SOG 2+ | venku: n=21272, vyšlo 46.6 %, model čekal 48.2 % → rozdíl -1.6 b.
- SOG 2+ | útočník: n=27639, vyšlo 52.5 %, model čekal 53.4 % → rozdíl -0.9 b.
- SOG 3+ | bez přesilovky: n=14018, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=21284, vyšlo 25.9 %, model čekal 25.5 % → rozdíl +0.5 b.
- SOG 3+ | druhý zápas za 2 noci: n=6623, vyšlo 24.7 %, model čekal 26.0 % → rozdíl -1.3 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8023, vyšlo 20.3 %, model čekal 19.4 % → rozdíl +0.9 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=7983, vyšlo 22.3 %, model čekal 23.1 % → rozdíl -0.9 b.
- SOG 3+ | obránce: n=14917, vyšlo 17.3 %, model čekal 17.6 % → rozdíl -0.3 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=15401, vyšlo 39.0 %, model čekal 40.0 % → rozdíl -1.0 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13112, vyšlo 27.2 %, model čekal 29.4 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=11518, vyšlo 23.1 %, model čekal 21.7 % → rozdíl +1.4 b.
- SOG 3+ | venku: n=21272, vyšlo 24.6 %, model čekal 25.7 % → rozdíl -1.0 b.
- SOG 3+ | útočník: n=27639, vyšlo 29.6 %, model čekal 29.9 % → rozdíl -0.3 b.
- SOG 4+ | bez přesilovky: n=14018, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=21284, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.5 b.
- SOG 4+ | druhý zápas za 2 noci: n=6623, vyšlo 11.5 %, model čekal 12.4 % → rozdíl -0.9 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8023, vyšlo 9.0 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=7983, vyšlo 10.2 %, model čekal 10.4 % → rozdíl -0.2 b.
- SOG 4+ | obránce: n=14917, vyšlo 7.2 %, model čekal 7.2 % → rozdíl -0.0 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=15401, vyšlo 21.0 %, model čekal 21.7 % → rozdíl -0.7 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13112, vyšlo 13.0 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=11518, vyšlo 10.5 %, model čekal 9.6 % → rozdíl +0.9 b.
- SOG 4+ | venku: n=21272, vyšlo 11.4 %, model čekal 12.2 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=27639, vyšlo 14.6 %, model čekal 14.8 % → rozdíl -0.2 b.
