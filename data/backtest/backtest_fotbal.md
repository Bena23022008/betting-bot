# Zpětný test fotbal – hráči (PitchAPI, celá sezóna, 14 soutěží)

## Gól
- Poisson sezóna + soupeř: Brier 0.0875, n=9102, četnost 11 %; 23 tipů ≥70 %: vyšlo 74 % (čekáno 75 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0876, n=9102, četnost 11 %; 22 tipů ≥70 %: vyšlo 77 % (čekáno 75 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0877, n=9102, četnost 11 %; 27 tipů ≥70 %: vyšlo 67 % (čekáno 75 %)
- Poisson sezóna: Brier 0.0877, n=9102, četnost 11 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 75 %)
- dnešní model: Brier 0.0891, n=9102, četnost 11 %; žádné ≥70 %
- hit rate posl. 10: Brier 0.0898, n=9102, četnost 11 %; 24 tipů ≥70 %: vyšlo 54 % (čekáno 80 %)
- hit rate sezóna: Brier 0.0903, n=9102, četnost 11 %; 58 tipů ≥70 %: vyšlo 48 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0977, n=9102, četnost 11 %; 99 tipů ≥70 %: vyšlo 38 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=4706, předpověď 4.5 %, vyšlo 4.0 %
  10–20 %: n=2090, předpověď 14.6 %, vyšlo 10.5 %
  20–30 %: n=1130, předpověď 24.8 %, vyšlo 18.4 %
  30–40 %: n=610, předpověď 34.6 %, vyšlo 24.8 %
  40–50 %: n=298, předpověď 44.4 %, vyšlo 29.5 %
  50–60 %: n=157, předpověď 54.4 %, vyšlo 42.7 %
  60–70 %: n=111, předpověď 63.8 %, vyšlo 45.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5580, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1630, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=949, předpověď 24.5 %, vyšlo 19.1 %
  30–40 %: n=479, předpověď 34.9 %, vyšlo 28.8 %
  40–50 %: n=249, předpověď 44.9 %, vyšlo 33.7 %
  50–60 %: n=129, předpověď 54.3 %, vyšlo 35.7 %
  60–70 %: n=63, předpověď 63.9 %, vyšlo 49.2 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5580, předpověď 2.6 %, vyšlo 4.7 %
  10–20 %: n=1630, předpověď 14.4 %, vyšlo 13.1 %
  20–30 %: n=949, předpověď 24.5 %, vyšlo 19.1 %
  30–40 %: n=479, předpověď 34.9 %, vyšlo 28.8 %
  40–50 %: n=249, předpověď 44.9 %, vyšlo 33.7 %
  50–60 %: n=129, předpověď 54.3 %, vyšlo 35.7 %
  60–70 %: n=63, předpověď 63.9 %, vyšlo 49.2 %

## 1+ střela na bránu
- Poisson sezóna + soupeř: Brier 0.1630, n=9102, četnost 27 %; 512 tipů ≥70 %: vyšlo 67 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1631, n=9102, četnost 27 %; 513 tipů ≥70 %: vyšlo 67 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1631, n=9102, četnost 27 %; 529 tipů ≥70 %: vyšlo 66 % (čekáno 78 %)
- Poisson sezóna: Brier 0.1643, n=9102, četnost 27 %; 499 tipů ≥70 %: vyšlo 68 % (čekáno 77 %)
- dnešní model: Brier 0.1644, n=9102, četnost 27 %; 508 tipů ≥70 %: vyšlo 67 % (čekáno 77 %)
- hit rate sezóna: Brier 0.1660, n=9102, četnost 27 %; 597 tipů ≥70 %: vyšlo 65 % (čekáno 78 %)
- hit rate posl. 10: Brier 0.1663, n=9102, četnost 27 %; 317 tipů ≥70 %: vyšlo 66 % (čekáno 81 %)
- hit rate posl. 5: Brier 0.1755, n=9102, četnost 27 %; 843 tipů ≥70 %: vyšlo 61 % (čekáno 80 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=2287, předpověď 4.5 %, vyšlo 6.6 %
  10–20 %: n=1643, předpověď 15.0 %, vyšlo 16.9 %
  20–30 %: n=1468, předpověď 25.1 %, vyšlo 22.6 %
  30–40 %: n=1010, předpověď 34.9 %, vyšlo 30.6 %
  40–50 %: n=871, předpověď 44.9 %, vyšlo 40.2 %
  50–60 %: n=759, předpověď 54.9 %, vyšlo 50.5 %
  60–70 %: n=556, předpověď 64.9 %, vyšlo 58.1 %
  70–80 %: n=360, předpověď 74.7 %, vyšlo 65.3 %
  80–90 %: n=148, předpověď 83.8 %, vyšlo 72.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=2870, předpověď 2.9 %, vyšlo 8.0 %
  10–20 %: n=1538, předpověď 14.9 %, vyšlo 18.3 %
  20–30 %: n=1247, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=946, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=783, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=667, předpověď 54.8 %, vyšlo 52.8 %
  60–70 %: n=539, předpověď 64.6 %, vyšlo 59.9 %
  70–80 %: n=347, předpověď 74.6 %, vyšlo 61.4 %
  80–90 %: n=134, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=31, předpověď 92.8 %, vyšlo 90.3 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=2870, předpověď 2.9 %, vyšlo 8.0 %
  10–20 %: n=1538, předpověď 14.9 %, vyšlo 18.3 %
  20–30 %: n=1247, předpověď 24.7 %, vyšlo 24.1 %
  30–40 %: n=946, předpověď 34.9 %, vyšlo 32.6 %
  40–50 %: n=783, předpověď 45.0 %, vyšlo 42.1 %
  50–60 %: n=667, předpověď 54.8 %, vyšlo 52.8 %
  60–70 %: n=539, předpověď 64.6 %, vyšlo 59.9 %
  70–80 %: n=347, předpověď 74.6 %, vyšlo 61.4 %
  80–90 %: n=134, předpověď 83.5 %, vyšlo 75.4 %
  90–100 %: n=31, předpověď 92.8 %, vyšlo 90.3 %

## 2+ střely na bránu
- Poisson sezóna + soupeř: Brier 0.0650, n=9102, četnost 8 %; 23 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.0650, n=9102, četnost 8 %; 20 tipů ≥70 %: vyšlo 70 % (čekáno 76 %)
- Poisson sezóna: Brier 0.0651, n=9102, četnost 8 %; 16 tipů ≥70 %: vyšlo 69 % (čekáno 79 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.0652, n=9102, četnost 8 %; 25 tipů ≥70 %: vyšlo 64 % (čekáno 76 %)
- dnešní model: Brier 0.0671, n=9102, četnost 8 %; 17 tipů ≥70 %: vyšlo 65 % (čekáno 73 %)
- hit rate posl. 10: Brier 0.0680, n=9102, četnost 8 %; 7 tipů ≥70 %: vyšlo 86 % (čekáno 77 %)
- hit rate sezóna: Brier 0.0681, n=9102, četnost 8 %; 19 tipů ≥70 %: vyšlo 58 % (čekáno 76 %)
- hit rate posl. 5: Brier 0.0758, n=9102, četnost 8 %; 53 tipů ≥70 %: vyšlo 45 % (čekáno 77 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=5976, předpověď 4.8 %, vyšlo 2.7 %
  10–20 %: n=1518, předpověď 14.6 %, vyšlo 10.5 %
  20–30 %: n=793, předpověď 24.8 %, vyšlo 20.6 %
  30–40 %: n=444, předpověď 34.7 %, vyšlo 23.6 %
  40–50 %: n=241, předpověď 44.3 %, vyšlo 32.8 %
  50–60 %: n=82, předpověď 54.5 %, vyšlo 36.6 %
  60–70 %: n=31, předpověď 64.2 %, vyšlo 41.9 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6690, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1114, předpověď 14.4 %, vyšlo 15.2 %
  20–30 %: n=643, předpověď 24.7 %, vyšlo 22.9 %
  30–40 %: n=334, předpověď 34.7 %, vyšlo 26.0 %
  40–50 %: n=190, předpověď 44.6 %, vyšlo 31.1 %
  50–60 %: n=79, předpověď 53.9 %, vyšlo 41.8 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=6690, předpověď 2.5 %, vyšlo 3.0 %
  10–20 %: n=1114, předpověď 14.4 %, vyšlo 15.2 %
  20–30 %: n=643, předpověď 24.7 %, vyšlo 22.9 %
  30–40 %: n=334, předpověď 34.7 %, vyšlo 26.0 %
  40–50 %: n=190, předpověď 44.6 %, vyšlo 31.1 %
  50–60 %: n=79, předpověď 53.9 %, vyšlo 41.8 %

## 3+ střely
- Poisson sezóna + soupeř: Brier 0.1003, n=9102, četnost 15 %; 189 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson 60 % sezóna + 40 % posl. 10, soupeř: Brier 0.1004, n=9102, četnost 15 %; 183 tipů ≥70 %: vyšlo 70 % (čekáno 78 %)
- Poisson na 90 min × minuty + soupeř: Brier 0.1006, n=9102, četnost 15 %; 191 tipů ≥70 %: vyšlo 67 % (čekáno 79 %)
- Poisson sezóna: Brier 0.1010, n=9102, četnost 15 %; 156 tipů ≥70 %: vyšlo 72 % (čekáno 78 %)
- dnešní model: Brier 0.1030, n=9102, četnost 15 %; 159 tipů ≥70 %: vyšlo 67 % (čekáno 77 %)
- hit rate posl. 10: Brier 0.1046, n=9102, četnost 15 %; 101 tipů ≥70 %: vyšlo 74 % (čekáno 82 %)
- hit rate sezóna: Brier 0.1049, n=9102, četnost 15 %; 202 tipů ≥70 %: vyšlo 65 % (čekáno 79 %)
- hit rate posl. 5: Brier 0.1136, n=9102, četnost 15 %; 314 tipů ≥70 %: vyšlo 56 % (čekáno 79 %)
Nejlepší: **Poisson sezóna + soupeř**.
Kalibrace – dnešní model:
  0–10 %: n=4699, předpověď 4.9 %, vyšlo 3.8 %
  10–20 %: n=1616, předpověď 14.6 %, vyšlo 11.8 %
  20–30 %: n=894, předpověď 24.7 %, vyšlo 22.6 %
  30–40 %: n=656, předpověď 34.9 %, vyšlo 32.3 %
  40–50 %: n=510, předpověď 44.7 %, vyšlo 38.4 %
  50–60 %: n=354, předpověď 54.5 %, vyšlo 45.2 %
  60–70 %: n=214, předpověď 64.5 %, vyšlo 56.1 %
  70–80 %: n=98, předpověď 74.6 %, vyšlo 60.2 %
  80–90 %: n=61, předpověď 80.0 %, vyšlo 78.7 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5552, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1139, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=711, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=603, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=406, předpověď 44.5 %, vyšlo 43.1 %
  50–60 %: n=311, předpověď 54.8 %, vyšlo 47.6 %
  60–70 %: n=191, předpověď 64.2 %, vyšlo 55.5 %
  70–80 %: n=125, předpověď 74.5 %, vyšlo 64.0 %
  80–90 %: n=55, předpověď 84.5 %, vyšlo 80.0 %
Kalibrace – Poisson sezóna + soupeř:
  0–10 %: n=5552, předpověď 2.7 %, vyšlo 4.2 %
  10–20 %: n=1139, předpověď 14.6 %, vyšlo 17.0 %
  20–30 %: n=711, předpověď 24.7 %, vyšlo 25.0 %
  30–40 %: n=603, předpověď 34.9 %, vyšlo 32.8 %
  40–50 %: n=406, předpověď 44.5 %, vyšlo 43.1 %
  50–60 %: n=311, předpověď 54.8 %, vyšlo 47.6 %
  60–70 %: n=191, předpověď 64.2 %, vyšlo 55.5 %
  70–80 %: n=125, předpověď 74.5 %, vyšlo 64.0 %
  80–90 %: n=55, předpověď 84.5 %, vyšlo 80.0 %

## Naše pravidla v praxi
- 1+ střela na bránu | forma 5/5 a model ≥ 70 %: n=212, vyšlo 70.3 % (model čekal 80.5 %)
- 1+ střela na bránu | model ≥ 75 % bez filtru formy: n=318, vyšlo 68.9 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=311, vyšlo 68.8 % (model čekal 80.4 %)
- 1+ střela na bránu | safe filtr a model 62–70 %: n=221, vyšlo 58.8 % (model čekal 66.4 %)
- 1+ střela na bránu | safe filtr a model 70–75 %: n=156, vyšlo 66.7 % (model čekal 72.4 %)
- 3+ střely | forma 5/5 a model ≥ 70 %: n=63, vyšlo 68.3 % (model čekal 78.4 %)
- 3+ střely | model ≥ 75 % bez filtru formy: n=105, vyšlo 70.5 % (model čekal 78.8 %)
- 3+ střely | safe filtr (8+ startů, 4/5, ne 2 selhání) a model ≥ 75 %: n=104, vyšlo 70.2 % (model čekal 78.8 %)
- 3+ střely | safe filtr a model 62–70 %: n=84, vyšlo 53.6 % (model čekal 66.2 %)
- 3+ střely | safe filtr a model 70–75 %: n=45, vyšlo 57.8 % (model čekal 72.5 %)
- Gól | safe filtr a model 62–70 %: n=58, vyšlo 41.4 % (model čekal 64.7 %)

## Co pomáhá (skutečnost minus dnešní model)
- 1+ střela na bránu | bývá střídán (⌀ < 70 min): n=338, vyšlo 37.3 %, model 38.9 % → -1.6 b.
- 1+ střela na bránu | forma posl. 5 nad sezónou o 30 %: n=2020, vyšlo 28.5 %, model 32.3 % → -3.8 b.
- 1+ střela na bránu | forma posl. 5 pod sezónou o 30 %: n=2108, vyšlo 26.8 %, model 26.4 % → +0.4 b.
- 1+ střela na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5303, vyšlo 20.3 %, model 23.0 % → -2.7 b.
- 1+ střela na bránu | soupeř pouští hodně (f>1,1): n=2451, vyšlo 31.3 %, model 29.6 % → +1.7 b.
- 1+ střela na bránu | soupeř pouští málo (f<0,9): n=3067, vyšlo 23.9 %, model 28.6 % → -4.6 b.
- 2+ střely na bránu | bývá střídán (⌀ < 70 min): n=338, vyšlo 11.5 %, model 14.6 % → -3.0 b.
- 2+ střely na bránu | forma posl. 5 nad sezónou o 30 %: n=2020, vyšlo 6.9 %, model 11.4 % → -4.5 b.
- 2+ střely na bránu | forma posl. 5 pod sezónou o 30 %: n=2108, vyšlo 7.2 %, model 9.5 % → -2.3 b.
- 2+ střely na bránu | hraje celé zápasy (⌀ ≥ 85 min): n=5303, vyšlo 5.0 %, model 9.2 % → -4.2 b.
- 2+ střely na bránu | soupeř pouští hodně (f>1,1): n=2451, vyšlo 9.8 %, model 11.9 % → -2.0 b.
- 2+ střely na bránu | soupeř pouští málo (f<0,9): n=3067, vyšlo 6.7 %, model 11.3 % → -4.6 b.
- 3+ střely | bývá střídán (⌀ < 70 min): n=338, vyšlo 20.4 %, model 22.8 % → -2.4 b.
- 3+ střely | forma posl. 5 nad sezónou o 30 %: n=1587, vyšlo 10.2 %, model 13.6 % → -3.4 b.
- 3+ střely | forma posl. 5 pod sezónou o 30 %: n=1502, vyšlo 10.0 %, model 11.0 % → -1.0 b.
- 3+ střely | hraje celé zápasy (⌀ ≥ 85 min): n=5303, vyšlo 10.0 %, model 13.4 % → -3.4 b.
- 3+ střely | soupeř pouští hodně (f>1,1): n=2431, vyšlo 16.7 %, model 17.8 % → -1.2 b.
- 3+ střely | soupeř pouští málo (f<0,9): n=2794, vyšlo 12.4 %, model 17.5 % → -5.1 b.
- Gól | bývá střídán (⌀ < 70 min): n=338, vyšlo 15.1 %, model 17.3 % → -2.2 b.
- Gól | forma posl. 5 nad sezónou o 30 %: n=1646, vyšlo 14.8 %, model 22.7 % → -7.9 b.
- Gól | forma posl. 5 pod sezónou o 30 %: n=1923, vyšlo 14.0 %, model 17.3 % → -3.2 b.
- Gól | hraje celé zápasy (⌀ ≥ 85 min): n=5303, vyšlo 7.3 %, model 11.6 % → -4.2 b.
- Gól | soupeř pouští hodně (f>1,1): n=2451, vyšlo 12.4 %, model 14.5 % → -2.0 b.
- Gól | soupeř pouští málo (f<0,9): n=3067, vyšlo 8.8 %, model 14.2 % → -5.3 b.
