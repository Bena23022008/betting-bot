# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2214, log-loss 0.6445, n=45159, četnost 39 %; 1518 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2224, log-loss 0.6472, n=45159, četnost 39 %; 1653 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2314, log-loss 0.7329, n=45159, četnost 39 %; 2135 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1119, předpověď 6.8 %, vyšlo 21.4 %
  10–20 %: n=5012, předpověď 16.1 %, vyšlo 22.6 %
  20–30 %: n=8886, předpověď 25.3 %, vyšlo 28.0 %
  30–40 %: n=10652, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7830, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6338, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3804, předpověď 64.5 %, vyšlo 61.8 %
  70–80 %: n=1249, předpověď 73.4 %, vyšlo 69.4 %
  80–90 %: n=255, předpověď 82.6 %, vyšlo 79.6 %

## Gól
- xG sezóna: Brier 0.1349, log-loss 0.4311, n=45159, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1351, log-loss 0.4325, n=45159, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4877, n=45159, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1380, log-loss 0.4914, n=45159, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1437, log-loss 0.6833, n=45159, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14952, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14200, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9445, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4402, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1872, předpověď 43.7 %, vyšlo 36.9 %
  50–60 %: n=260, předpověď 53.8 %, vyšlo 40.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13273, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15588, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11203, předpověď 24.4 %, vyšlo 24.3 %
  30–40 %: n=4431, předpověď 33.8 %, vyšlo 32.3 %
  40–50 %: n=624, předpověď 42.9 %, vyšlo 41.2 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2217, log-loss 0.6347, n=45159, četnost 47 %; 4643 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6357, n=45159, četnost 47 %; 4611 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2222, log-loss 0.6360, n=45159, četnost 47 %; 7010 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6362, n=45159, četnost 47 %; 5074 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6365, n=45159, četnost 47 %; 5243 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2226, log-loss 0.6369, n=45159, četnost 47 %; 5241 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2227, log-loss 0.6372, n=45159, četnost 47 %; 7017 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2231, log-loss 0.6384, n=45159, četnost 47 %; 7452 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6390, n=45159, četnost 47 %; 7651 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6394, n=45159, četnost 47 %; 7670 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6528, n=45159, četnost 47 %; 5918 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6575, n=45159, četnost 47 %; 7916 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6810, n=45159, četnost 47 %; 11353 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6899, n=45159, četnost 47 %; 6398 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6990, n=45159, četnost 47 %; 8344 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=299, předpověď 7.1 %, vyšlo 18.4 %
  10–20 %: n=3038, předpověď 16.0 %, vyšlo 22.8 %
  20–30 %: n=6407, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7795, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7394, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6493, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6716, předpověď 64.9 %, vyšlo 62.1 %
  70–80 %: n=4356, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2315, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=346, předpověď 92.3 %, vyšlo 89.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=280, předpověď 7.2 %, vyšlo 16.8 %
  10–20 %: n=3034, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6823, předpověď 25.5 %, vyšlo 28.7 %
  30–40 %: n=8472, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7913, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7469, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6525, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3362, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1251, předpověď 83.5 %, vyšlo 85.1 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5077, n=45159, četnost 25 %; 287 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1672, log-loss 0.5087, n=45159, četnost 25 %; 292 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1674, log-loss 0.5096, n=45159, četnost 25 %; 774 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5095, n=45159, četnost 25 %; 367 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5107, n=45159, četnost 25 %; 741 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5100, n=45159, četnost 25 %; 386 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5104, n=45159, četnost 25 %; 391 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5120, n=45159, četnost 25 %; 861 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5126, n=45159, četnost 25 %; 920 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5131, n=45159, četnost 25 %; 925 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5240, n=45159, četnost 25 %; 449 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5289, n=45159, četnost 25 %; 899 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1785, log-loss 0.5465, n=45159, četnost 25 %; 2210 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1790, log-loss 0.5530, n=45159, četnost 25 %; 981 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1817, log-loss 0.5628, n=45159, četnost 25 %; 1402 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9931, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11783, předpověď 14.8 %, vyšlo 15.9 %
  20–30 %: n=7728, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6620, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4510, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2457, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1389, předpověď 64.9 %, vyšlo 60.8 %
  70–80 %: n=609, předpověď 73.9 %, vyšlo 63.5 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8522, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12329, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8657, předpověď 24.7 %, vyšlo 24.9 %
  30–40 %: n=7215, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4703, předpověď 44.5 %, vyšlo 43.9 %
  50–60 %: n=2270, předpověď 54.4 %, vyšlo 52.5 %
  60–70 %: n=1176, předpověď 64.2 %, vyšlo 63.4 %
  70–80 %: n=282, předpověď 73.7 %, vyšlo 69.9 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0958, log-loss 0.3240, n=45159, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0959, log-loss 0.3254, n=45159, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0960, log-loss 0.3247, n=45159, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0961, log-loss 0.3261, n=45159, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0963, log-loss 0.3257, n=45159, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0965, log-loss 0.3272, n=45159, četnost 12 %; 42 tipů ≥70 %: vyšlo 48 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0965, log-loss 0.3264, n=45159, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0966, log-loss 0.3267, n=45159, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0967, log-loss 0.3279, n=45159, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0968, log-loss 0.3283, n=45159, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0988, log-loss 0.3368, n=45159, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0991, log-loss 0.3398, n=45159, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1023, log-loss 0.3497, n=45159, četnost 12 %; 228 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1029, log-loss 0.3561, n=45159, četnost 12 %; 64 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1038, log-loss 0.3624, n=45159, četnost 12 %; 204 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26341, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9895, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=5011, předpověď 24.4 %, vyšlo 22.9 %
  30–40 %: n=2099, předpověď 34.2 %, vyšlo 29.7 %
  40–50 %: n=1167, předpověď 44.7 %, vyšlo 40.3 %
  50–60 %: n=463, předpověď 53.9 %, vyšlo 43.2 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=24019, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10914, předpověď 14.6 %, vyšlo 13.7 %
  20–30 %: n=6100, předpověď 24.3 %, vyšlo 22.0 %
  30–40 %: n=2467, předpověď 34.2 %, vyšlo 30.4 %
  40–50 %: n=1204, předpověď 44.3 %, vyšlo 40.0 %
  50–60 %: n=382, předpověď 53.8 %, vyšlo 48.4 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14857, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22572, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7029, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.4 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8502, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8507, vyšlo 44.8 %, model čekal 45.5 % → rozdíl -0.7 b.
- SOG 2+ | obránce: n=15830, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16313, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13819, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12596, vyšlo 44.7 %, model čekal 43.6 % → rozdíl +1.1 b.
- SOG 2+ | venku: n=22587, vyšlo 46.5 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29329, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.8 b.
- SOG 3+ | bez přesilovky: n=14857, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22572, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7029, vyšlo 24.8 %, model čekal 25.8 % → rozdíl -1.0 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8502, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8507, vyšlo 22.5 %, model čekal 23.1 % → rozdíl -0.6 b.
- SOG 3+ | obránce: n=15830, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16313, vyšlo 39.1 %, model čekal 39.9 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13819, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12596, vyšlo 23.1 %, model čekal 21.6 % → rozdíl +1.5 b.
- SOG 3+ | venku: n=22587, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29329, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.2 b.
- SOG 4+ | bez přesilovky: n=14857, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22572, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7029, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.6 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8502, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8507, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15830, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16313, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13819, vyšlo 12.9 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12596, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22587, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=29329, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
