# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2214, log-loss 0.6445, n=44964, četnost 39 %; 1507 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2224, log-loss 0.6473, n=44964, četnost 39 %; 1641 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7331, n=44964, četnost 39 %; 2123 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1115, předpověď 6.8 %, vyšlo 21.4 %
  10–20 %: n=4997, předpověď 16.1 %, vyšlo 22.6 %
  20–30 %: n=8842, předpověď 25.3 %, vyšlo 28.0 %
  30–40 %: n=10603, předpověď 34.9 %, vyšlo 34.3 %
  40–50 %: n=7801, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=6316, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3783, předpověď 64.5 %, vyšlo 61.8 %
  70–80 %: n=1240, předpověď 73.4 %, vyšlo 69.3 %
  80–90 %: n=253, předpověď 82.6 %, vyšlo 79.4 %

## Gól
- xG sezóna: Brier 0.1348, log-loss 0.4310, n=44964, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1350, log-loss 0.4323, n=44964, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1372, log-loss 0.4878, n=44964, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1380, log-loss 0.4914, n=44964, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1437, log-loss 0.6830, n=44964, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=14885, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14143, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9406, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4376, předpověď 34.4 %, vyšlo 29.3 %
  40–50 %: n=1868, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=258, předpověď 53.8 %, vyšlo 40.3 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13212, předpověď 5.9 %, vyšlo 6.7 %
  10–20 %: n=15533, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11152, předpověď 24.4 %, vyšlo 24.3 %
  30–40 %: n=4407, předpověď 33.9 %, vyšlo 32.2 %
  40–50 %: n=620, předpověď 42.9 %, vyšlo 41.3 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6349, n=44964, četnost 47 %; 4620 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6359, n=44964, četnost 47 %; 4586 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6362, n=44964, četnost 47 %; 6974 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2224, log-loss 0.6363, n=44964, četnost 47 %; 5054 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2225, log-loss 0.6366, n=44964, četnost 47 %; 5215 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2227, log-loss 0.6369, n=44964, četnost 47 %; 5219 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6374, n=44964, četnost 47 %; 6980 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6385, n=44964, četnost 47 %; 7414 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6391, n=44964, četnost 47 %; 7614 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2235, log-loss 0.6395, n=44964, četnost 47 %; 7629 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2285, log-loss 0.6528, n=44964, četnost 47 %; 5884 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2300, log-loss 0.6574, n=44964, četnost 47 %; 7863 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2374, log-loss 0.6810, n=44964, četnost 47 %; 11291 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6900, n=44964, četnost 47 %; 6360 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6990, n=44964, četnost 47 %; 8295 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=296, předpověď 7.1 %, vyšlo 18.6 %
  10–20 %: n=3027, předpověď 16.0 %, vyšlo 22.8 %
  20–30 %: n=6379, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7770, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7359, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6461, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6692, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4332, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2303, předpověď 84.4 %, vyšlo 80.2 %
  90–100 %: n=345, předpověď 92.3 %, vyšlo 89.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=277, předpověď 7.2 %, vyšlo 17.0 %
  10–20 %: n=3020, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6795, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8441, předpověď 35.1 %, vyšlo 37.1 %
  40–50 %: n=7879, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7436, předpověď 55.1 %, vyšlo 55.9 %
  60–70 %: n=6496, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3343, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1247, předpověď 83.5 %, vyšlo 85.0 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1669, log-loss 0.5079, n=44964, četnost 25 %; 285 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1673, log-loss 0.5090, n=44964, četnost 25 %; 291 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1675, log-loss 0.5099, n=44964, četnost 25 %; 770 tipů ≥70 %: vyšlo 66 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1677, log-loss 0.5098, n=44964, četnost 25 %; 365 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1678, log-loss 0.5109, n=44964, četnost 25 %; 738 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1679, log-loss 0.5102, n=44964, četnost 25 %; 384 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1681, log-loss 0.5106, n=44964, četnost 25 %; 390 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1684, log-loss 0.5123, n=44964, četnost 25 %; 859 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1687, log-loss 0.5128, n=44964, četnost 25 %; 917 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1689, log-loss 0.5134, n=44964, četnost 25 %; 922 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1720, log-loss 0.5243, n=44964, četnost 25 %; 449 tipů ≥70 %: vyšlo 63 % (čekáno 74 %)
- posl. 10: Brier 0.1734, log-loss 0.5291, n=44964, četnost 25 %; 894 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1787, log-loss 0.5468, n=44964, četnost 25 %; 2196 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1791, log-loss 0.5533, n=44964, četnost 25 %; 974 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1818, log-loss 0.5631, n=44964, četnost 25 %; 1391 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=9889, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11740, předpověď 14.8 %, vyšlo 16.0 %
  20–30 %: n=7684, předpověď 24.7 %, vyšlo 25.6 %
  30–40 %: n=6602, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4487, předpověď 44.7 %, vyšlo 42.3 %
  50–60 %: n=2442, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1382, předpověď 64.9 %, vyšlo 60.7 %
  70–80 %: n=606, předpověď 74.0 %, vyšlo 63.4 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8488, předpověď 6.4 %, vyšlo 8.4 %
  10–20 %: n=12278, předpověď 14.8 %, vyšlo 15.3 %
  20–30 %: n=8621, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7187, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4677, předpověď 44.5 %, vyšlo 43.9 %
  50–60 %: n=2255, předpověď 54.4 %, vyšlo 52.5 %
  60–70 %: n=1173, předpověď 64.2 %, vyšlo 63.4 %
  70–80 %: n=280, předpověď 73.7 %, vyšlo 69.6 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0958, log-loss 0.3241, n=44964, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0960, log-loss 0.3255, n=44964, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0961, log-loss 0.3248, n=44964, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0962, log-loss 0.3262, n=44964, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0964, log-loss 0.3258, n=44964, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0966, log-loss 0.3273, n=44964, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0966, log-loss 0.3265, n=44964, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0967, log-loss 0.3268, n=44964, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0968, log-loss 0.3281, n=44964, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0969, log-loss 0.3284, n=44964, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0988, log-loss 0.3369, n=44964, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0991, log-loss 0.3400, n=44964, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1024, log-loss 0.3499, n=44964, četnost 12 %; 227 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1029, log-loss 0.3562, n=44964, četnost 12 %; 64 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1038, log-loss 0.3625, n=44964, četnost 12 %; 202 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26228, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9860, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=4988, předpověď 24.4 %, vyšlo 23.0 %
  30–40 %: n=2083, předpověď 34.2 %, vyšlo 29.8 %
  40–50 %: n=1160, předpověď 44.7 %, vyšlo 40.1 %
  50–60 %: n=462, předpověď 53.9 %, vyšlo 43.3 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=23922, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=10867, předpověď 14.6 %, vyšlo 13.8 %
  20–30 %: n=6072, předpověď 24.3 %, vyšlo 22.0 %
  30–40 %: n=2450, předpověď 34.2 %, vyšlo 30.4 %
  40–50 %: n=1200, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=380, předpověď 53.8 %, vyšlo 48.4 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14792, vyšlo 31.6 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22473, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7016, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.4 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8469, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8466, vyšlo 44.8 %, model čekal 45.5 % → rozdíl -0.6 b.
- SOG 2+ | obránce: n=15758, vyšlo 38.0 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16248, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13777, vyšlo 50.1 %, model čekal 52.2 % → rozdíl -2.1 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12629, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22491, vyšlo 46.6 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29206, vyšlo 52.5 %, model čekal 53.3 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14792, vyšlo 12.1 %, model čekal 11.9 % → rozdíl +0.2 b.
- SOG 3+ | doma: n=22473, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7016, vyšlo 24.8 %, model čekal 25.8 % → rozdíl -1.1 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8469, vyšlo 20.4 %, model čekal 19.4 % → rozdíl +1.0 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8466, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.6 b.
- SOG 3+ | obránce: n=15758, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.1 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16248, vyšlo 39.1 %, model čekal 39.9 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13777, vyšlo 27.2 %, model čekal 29.3 % → rozdíl -2.1 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12629, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=22491, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29206, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=14792, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22473, vyšlo 12.6 %, model čekal 12.1 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7016, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.6 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8469, vyšlo 9.0 %, model čekal 8.3 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8466, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15758, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16248, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13777, vyšlo 12.9 %, model čekal 14.8 % → rozdíl -1.8 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12629, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22491, vyšlo 11.4 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=29206, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
