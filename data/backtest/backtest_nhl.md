# Zpětný test NHL (MoneyPuck.com, sezóny 2025, 2026)

## Bod
- jen sezóna: Brier 0.2215, log-loss 0.6447, n=45482, četnost 39 %; 1526 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- dnešní (sezóna+15): Brier 0.2225, log-loss 0.6475, n=45482, četnost 39 %; 1660 tipů ≥70 %: vyšlo 71 % (čekáno 75 %)
- posl. 10: Brier 0.2315, log-loss 0.7334, n=45482, četnost 39 %; 2144 tipů ≥70 %: vyšlo 66 % (čekáno 77 %)
Nejlepší metoda: **jen sezóna**
Kalibrace (předpověď → skutečnost):
  0–10 %: n=1127, předpověď 6.8 %, vyšlo 21.5 %
  10–20 %: n=5045, předpověď 16.1 %, vyšlo 22.7 %
  20–30 %: n=8952, předpověď 25.3 %, vyšlo 28.1 %
  30–40 %: n=10730, předpověď 34.9 %, vyšlo 34.4 %
  40–50 %: n=7888, předpověď 44.8 %, vyšlo 43.4 %
  50–60 %: n=6381, předpověď 54.7 %, vyšlo 53.3 %
  60–70 %: n=3833, předpověď 64.5 %, vyšlo 62.0 %
  70–80 %: n=1257, předpověď 73.4 %, vyšlo 69.5 %
  80–90 %: n=255, předpověď 82.6 %, vyšlo 79.6 %

## Gól
- xG sezóna: Brier 0.1350, log-loss 0.4314, n=45482, četnost 17 %; žádné ≥70 %
- půl góly, půl xG: Brier 0.1352, log-loss 0.4328, n=45482, četnost 17 %; žádné ≥70 %
- jen sezóna: Brier 0.1373, log-loss 0.4876, n=45482, četnost 17 %; žádné ≥70 %
- dnešní (sezóna+15): Brier 0.1381, log-loss 0.4913, n=45482, četnost 17 %; 1 tipů ≥70 %: vyšlo 100 % (čekáno 72 %)
- posl. 10: Brier 0.1438, log-loss 0.6832, n=45482, četnost 17 %; 14 tipů ≥70 %: vyšlo 57 % (čekáno 76 %)
Nejlepší metoda: **xG sezóna**
Kalibrace – jen sezóna:
  0–10 %: n=15059, předpověď 4.8 %, vyšlo 8.2 %
  10–20 %: n=14301, předpověď 15.0 %, vyšlo 16.3 %
  20–30 %: n=9521, předpověď 24.5 %, vyšlo 23.0 %
  30–40 %: n=4434, předpověď 34.4 %, vyšlo 29.4 %
  40–50 %: n=1877, předpověď 43.7 %, vyšlo 36.8 %
  50–60 %: n=262, předpověď 53.8 %, vyšlo 40.1 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=13369, předpověď 5.9 %, vyšlo 6.8 %
  10–20 %: n=15697, předpověď 15.1 %, vyšlo 16.0 %
  20–30 %: n=11296, předpověď 24.4 %, vyšlo 24.4 %
  30–40 %: n=4454, předpověď 33.9 %, vyšlo 32.3 %
  40–50 %: n=626, předpověď 42.9 %, vyšlo 41.2 %

## SOG 2+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.2218, log-loss 0.6348, n=45482, četnost 47 %; 4663 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- jen sezóna [NB]: Brier 0.2222, log-loss 0.6359, n=45482, četnost 47 %; 4631 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.2223, log-loss 0.6362, n=45482, četnost 47 %; 7045 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.2225, log-loss 0.6364, n=45482, četnost 47 %; 5100 tipů ≥70 %: vyšlo 77 % (čekáno 77 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.2226, log-loss 0.6367, n=45482, četnost 47 %; 5265 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- + pokusy o střelu [NB]: Brier 0.2227, log-loss 0.6370, n=45482, četnost 47 %; 5263 tipů ≥70 %: vyšlo 76 % (čekáno 77 %)
- jen sezóna: Brier 0.2228, log-loss 0.6374, n=45482, četnost 47 %; 7054 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- dnešní (sezóna+15, soupeř): Brier 0.2232, log-loss 0.6386, n=45482, četnost 47 %; 7491 tipů ≥70 %: vyšlo 74 % (čekáno 79 %)
- střely/60 × TOI + soupeř: Brier 0.2234, log-loss 0.6392, n=45482, četnost 47 %; 7693 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- + pokusy o střelu: Brier 0.2236, log-loss 0.6396, n=45482, četnost 47 %; 7707 tipů ≥70 %: vyšlo 73 % (čekáno 79 %)
- posl. 10 [NB]: Brier 0.2286, log-loss 0.6529, n=45482, četnost 47 %; 5951 tipů ≥70 %: vyšlo 74 % (čekáno 77 %)
- posl. 10: Brier 0.2301, log-loss 0.6576, n=45482, četnost 47 %; 7964 tipů ≥70 %: vyšlo 72 % (čekáno 79 %)
- hit rate posl. 10: Brier 0.2375, log-loss 0.6811, n=45482, četnost 47 %; 11419 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- posl. 5 [NB]: Brier 0.2379, log-loss 0.6901, n=45482, četnost 47 %; 6436 tipů ≥70 %: vyšlo 71 % (čekáno 79 %)
- posl. 5: Brier 0.2406, log-loss 0.6993, n=45482, četnost 47 %; 8392 tipů ≥70 %: vyšlo 69 % (čekáno 81 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=304, předpověď 7.1 %, vyšlo 18.8 %
  10–20 %: n=3057, předpověď 16.0 %, vyšlo 22.8 %
  20–30 %: n=6457, předpověď 25.4 %, vyšlo 28.7 %
  30–40 %: n=7847, předpověď 35.0 %, vyšlo 36.2 %
  40–50 %: n=7449, předpověď 44.8 %, vyšlo 43.5 %
  50–60 %: n=6550, předpověď 55.0 %, vyšlo 52.5 %
  60–70 %: n=6764, předpověď 64.9 %, vyšlo 62.2 %
  70–80 %: n=4381, předpověď 74.4 %, vyšlo 69.8 %
  80–90 %: n=2326, předpověď 84.4 %, vyšlo 80.1 %
  90–100 %: n=347, předpověď 92.3 %, vyšlo 89.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=285, předpověď 7.2 %, vyšlo 17.2 %
  10–20 %: n=3059, předpověď 16.2 %, vyšlo 22.2 %
  20–30 %: n=6874, předpověď 25.5 %, vyšlo 28.8 %
  30–40 %: n=8534, předpověď 35.1 %, vyšlo 37.0 %
  40–50 %: n=7967, předpověď 44.8 %, vyšlo 45.0 %
  50–60 %: n=7538, předpověď 55.1 %, vyšlo 55.8 %
  60–70 %: n=6562, předpověď 64.6 %, vyšlo 65.6 %
  70–80 %: n=3377, předpověď 74.3 %, vyšlo 74.0 %
  80–90 %: n=1256, předpověď 83.5 %, vyšlo 85.0 %

## SOG 3+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.1668, log-loss 0.5076, n=45482, četnost 25 %; 287 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna [NB]: Brier 0.1671, log-loss 0.5086, n=45482, četnost 25 %; 293 tipů ≥70 %: vyšlo 70 % (čekáno 73 %)
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.1673, log-loss 0.5095, n=45482, četnost 25 %; 776 tipů ≥70 %: vyšlo 67 % (čekáno 76 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.1676, log-loss 0.5095, n=45482, četnost 25 %; 367 tipů ≥70 %: vyšlo 70 % (čekáno 74 %)
- jen sezóna: Brier 0.1677, log-loss 0.5106, n=45482, četnost 25 %; 744 tipů ≥70 %: vyšlo 65 % (čekáno 75 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.1678, log-loss 0.5099, n=45482, četnost 25 %; 387 tipů ≥70 %: vyšlo 69 % (čekáno 74 %)
- + pokusy o střelu [NB]: Brier 0.1679, log-loss 0.5103, n=45482, četnost 25 %; 393 tipů ≥70 %: vyšlo 68 % (čekáno 74 %)
- dnešní (sezóna+15, soupeř): Brier 0.1683, log-loss 0.5120, n=45482, četnost 25 %; 866 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- střely/60 × TOI + soupeř: Brier 0.1686, log-loss 0.5125, n=45482, četnost 25 %; 924 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- + pokusy o střelu: Brier 0.1688, log-loss 0.5130, n=45482, četnost 25 %; 928 tipů ≥70 %: vyšlo 63 % (čekáno 76 %)
- posl. 10 [NB]: Brier 0.1719, log-loss 0.5239, n=45482, četnost 25 %; 450 tipů ≥70 %: vyšlo 64 % (čekáno 74 %)
- posl. 10: Brier 0.1733, log-loss 0.5288, n=45482, četnost 25 %; 903 tipů ≥70 %: vyšlo 60 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1785, log-loss 0.5464, n=45482, četnost 25 %; 2221 tipů ≥70 %: vyšlo 55 % (čekáno 75 %)
- posl. 5 [NB]: Brier 0.1790, log-loss 0.5530, n=45482, četnost 25 %; 985 tipů ≥70 %: vyšlo 56 % (čekáno 75 %)
- posl. 5: Brier 0.1816, log-loss 0.5628, n=45482, četnost 25 %; 1410 tipů ≥70 %: vyšlo 54 % (čekáno 79 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=10005, předpověď 6.2 %, vyšlo 9.1 %
  10–20 %: n=11868, předpověď 14.8 %, vyšlo 15.9 %
  20–30 %: n=7791, předpověď 24.7 %, vyšlo 25.5 %
  30–40 %: n=6672, předpověď 35.0 %, vyšlo 34.0 %
  40–50 %: n=4539, předpověď 44.7 %, vyšlo 42.2 %
  50–60 %: n=2469, předpověď 54.4 %, vyšlo 48.7 %
  60–70 %: n=1394, předpověď 64.9 %, vyšlo 60.6 %
  70–80 %: n=612, předpověď 73.9 %, vyšlo 63.6 %
  80–90 %: n=132, předpověď 82.5 %, vyšlo 72.0 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=8591, předpověď 6.4 %, vyšlo 8.5 %
  10–20 %: n=12412, předpověď 14.8 %, vyšlo 15.2 %
  20–30 %: n=8738, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=7264, předpověď 34.9 %, vyšlo 34.2 %
  40–50 %: n=4732, předpověď 44.5 %, vyšlo 43.9 %
  50–60 %: n=2277, předpověď 54.4 %, vyšlo 52.5 %
  60–70 %: n=1181, předpověď 64.2 %, vyšlo 63.3 %
  70–80 %: n=282, předpověď 73.7 %, vyšlo 69.9 %

## SOG 4+
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]: Brier 0.0957, log-loss 0.3238, n=45482, četnost 12 %; žádné ≥70 %
- NOVÝ: sezóna, ½ soupeř, doma/venku, b2b: Brier 0.0959, log-loss 0.3251, n=45482, četnost 12 %; 18 tipů ≥70 %: vyšlo 44 % (čekáno 72 %)
- jen sezóna [NB]: Brier 0.0959, log-loss 0.3245, n=45482, četnost 12 %; žádné ≥70 %
- jen sezóna: Brier 0.0961, log-loss 0.3258, n=45482, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř) [NB]: Brier 0.0962, log-loss 0.3255, n=45482, četnost 12 %; 3 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- dnešní (sezóna+15, soupeř): Brier 0.0964, log-loss 0.3270, n=45482, četnost 12 %; 41 tipů ≥70 %: vyšlo 46 % (čekáno 73 %)
- střely/60 × TOI + soupeř [NB]: Brier 0.0965, log-loss 0.3262, n=45482, četnost 12 %; 6 tipů ≥70 %: vyšlo 33 % (čekáno 71 %)
- + pokusy o střelu [NB]: Brier 0.0966, log-loss 0.3265, n=45482, četnost 12 %; 5 tipů ≥70 %: vyšlo 20 % (čekáno 71 %)
- střely/60 × TOI + soupeř: Brier 0.0967, log-loss 0.3277, n=45482, četnost 12 %; 52 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- + pokusy o střelu: Brier 0.0968, log-loss 0.3281, n=45482, četnost 12 %; 50 tipů ≥70 %: vyšlo 46 % (čekáno 74 %)
- posl. 10 [NB]: Brier 0.0987, log-loss 0.3365, n=45482, četnost 12 %; 14 tipů ≥70 %: vyšlo 43 % (čekáno 73 %)
- posl. 10: Brier 0.0990, log-loss 0.3396, n=45482, četnost 12 %; 46 tipů ≥70 %: vyšlo 48 % (čekáno 75 %)
- hit rate posl. 10: Brier 0.1022, log-loss 0.3494, n=45482, četnost 12 %; 228 tipů ≥70 %: vyšlo 42 % (čekáno 72 %)
- posl. 5 [NB]: Brier 0.1027, log-loss 0.3557, n=45482, četnost 12 %; 64 tipů ≥70 %: vyšlo 42 % (čekáno 74 %)
- posl. 5: Brier 0.1037, log-loss 0.3620, n=45482, četnost 12 %; 205 tipů ≥70 %: vyšlo 46 % (čekáno 76 %)
Nejlepší metoda: **NOVÝ: sezóna, ½ soupeř, doma/venku, b2b [NB]**
Kalibrace – jen sezóna:
  0–10 %: n=26537, předpověď 4.0 %, vyšlo 5.3 %
  10–20 %: n=9973, předpověď 14.7 %, vyšlo 15.1 %
  20–30 %: n=5041, předpověď 24.4 %, vyšlo 23.0 %
  30–40 %: n=2112, předpověď 34.2 %, vyšlo 29.6 %
  40–50 %: n=1170, předpověď 44.7 %, vyšlo 40.3 %
  50–60 %: n=466, předpověď 53.9 %, vyšlo 43.3 %
  60–70 %: n=178, předpověď 64.1 %, vyšlo 50.6 %
Kalibrace (předpověď → skutečnost):
  0–10 %: n=24191, předpověď 4.5 %, vyšlo 4.7 %
  10–20 %: n=11015, předpověď 14.6 %, vyšlo 13.7 %
  20–30 %: n=6133, předpověď 24.3 %, vyšlo 22.1 %
  30–40 %: n=2478, předpověď 34.2 %, vyšlo 30.3 %
  40–50 %: n=1208, předpověď 44.3 %, vyšlo 39.9 %
  50–60 %: n=384, předpověď 53.8 %, vyšlo 48.7 %
  60–70 %: n=73, předpověď 62.4 %, vyšlo 47.9 %

## Co pomáhá (dnešní model; skutečnost minus předpověď)
- SOG 2+ | bez přesilovky: n=14961, vyšlo 31.5 %, model čekal 31.4 % → rozdíl +0.2 b.
- SOG 2+ | doma: n=22737, vyšlo 48.3 %, model čekal 48.0 % → rozdíl +0.3 b.
- SOG 2+ | druhý zápas za 2 noci: n=7112, vyšlo 47.0 %, model čekal 48.4 % → rozdíl -1.5 b.
- SOG 2+ | forma: posl.5 < sezóna o 30 %: n=8573, vyšlo 41.3 %, model čekal 40.7 % → rozdíl +0.6 b.
- SOG 2+ | forma: posl.5 > sezóna o 30 %: n=8565, vyšlo 44.8 %, model čekal 45.5 % → rozdíl -0.7 b.
- SOG 2+ | obránce: n=15943, vyšlo 37.9 %, model čekal 38.3 % → rozdíl -0.3 b.
- SOG 2+ | přesilovka ≥2 min/zápas: n=16417, vyšlo 63.1 %, model čekal 64.1 % → rozdíl -1.0 b.
- SOG 2+ | soupeř pouští hodně (f>1,05): n=13908, vyšlo 50.0 %, model čekal 52.2 % → rozdíl -2.2 b.
- SOG 2+ | soupeř pouští málo (f<0,95): n=12789, vyšlo 44.9 %, model čekal 43.6 % → rozdíl +1.3 b.
- SOG 2+ | venku: n=22745, vyšlo 46.5 %, model čekal 48.0 % → rozdíl -1.5 b.
- SOG 2+ | útočník: n=29539, vyšlo 52.5 %, model čekal 53.2 % → rozdíl -0.7 b.
- SOG 3+ | bez přesilovky: n=14961, vyšlo 12.0 %, model čekal 11.9 % → rozdíl +0.1 b.
- SOG 3+ | doma: n=22737, vyšlo 26.0 %, model čekal 25.4 % → rozdíl +0.6 b.
- SOG 3+ | druhý zápas za 2 noci: n=7112, vyšlo 24.7 %, model čekal 25.8 % → rozdíl -1.1 b.
- SOG 3+ | forma: posl.5 < sezóna o 30 %: n=8573, vyšlo 20.3 %, model čekal 19.4 % → rozdíl +0.9 b.
- SOG 3+ | forma: posl.5 > sezóna o 30 %: n=8565, vyšlo 22.4 %, model čekal 23.1 % → rozdíl -0.6 b.
- SOG 3+ | obránce: n=15943, vyšlo 17.4 %, model čekal 17.6 % → rozdíl -0.2 b.
- SOG 3+ | přesilovka ≥2 min/zápas: n=16417, vyšlo 39.2 %, model čekal 39.8 % → rozdíl -0.7 b.
- SOG 3+ | soupeř pouští hodně (f>1,05): n=13908, vyšlo 27.1 %, model čekal 29.3 % → rozdíl -2.2 b.
- SOG 3+ | soupeř pouští málo (f<0,95): n=12789, vyšlo 23.2 %, model čekal 21.6 % → rozdíl +1.6 b.
- SOG 3+ | venku: n=22745, vyšlo 24.6 %, model čekal 25.5 % → rozdíl -0.9 b.
- SOG 3+ | útočník: n=29539, vyšlo 29.6 %, model čekal 29.7 % → rozdíl -0.1 b.
- SOG 4+ | bez přesilovky: n=14961, vyšlo 4.1 %, model čekal 3.8 % → rozdíl +0.3 b.
- SOG 4+ | doma: n=22737, vyšlo 12.6 %, model čekal 12.0 % → rozdíl +0.6 b.
- SOG 4+ | druhý zápas za 2 noci: n=7112, vyšlo 11.7 %, model čekal 12.3 % → rozdíl -0.7 b.
- SOG 4+ | forma: posl.5 < sezóna o 30 %: n=8573, vyšlo 8.9 %, model čekal 8.2 % → rozdíl +0.7 b.
- SOG 4+ | forma: posl.5 > sezóna o 30 %: n=8565, vyšlo 10.3 %, model čekal 10.4 % → rozdíl -0.1 b.
- SOG 4+ | obránce: n=15943, vyšlo 7.3 %, model čekal 7.2 % → rozdíl +0.1 b.
- SOG 4+ | přesilovka ≥2 min/zápas: n=16417, vyšlo 21.1 %, model čekal 21.6 % → rozdíl -0.5 b.
- SOG 4+ | soupeř pouští hodně (f>1,05): n=13908, vyšlo 12.9 %, model čekal 14.8 % → rozdíl -1.9 b.
- SOG 4+ | soupeř pouští málo (f<0,95): n=12789, vyšlo 10.6 %, model čekal 9.5 % → rozdíl +1.1 b.
- SOG 4+ | venku: n=22745, vyšlo 11.3 %, model čekal 12.1 % → rozdíl -0.8 b.
- SOG 4+ | útočník: n=29539, vyšlo 14.5 %, model čekal 14.7 % → rozdíl -0.2 b.
