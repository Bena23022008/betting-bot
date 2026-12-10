# Betting asistent

Každý den spočítá tipy na zápasy top 10 lig podle koeficientu UEFA + evropských a světových soutěží
podle pravidel z rozboru Konferenční ligy (rohy, karty, střely na branku hráčů, góly).

- **Web:** GitHub Pages, aktualizace každé ráno.
- **Discord:** Top tipy každé ráno v 8:00 (tajný klíč `DISCORD_WEBHOOK_URL`).
- **Data:** football-data.co.uk (domácí ligy: rohy, karty, střely týmů – CSV zdarma pro soukromé použití) + API-Football, free tarif (100 dotazů denně), tajný klíč `API_FOOTBALL_KEY`.
  Záloha: football-data.org (`FOOTBALL_DATA_KEY`), jen tipy na góly.
- **Prahy pravidel:** `bot/config.py`.
- Ruční spuštění: záložka *Actions* → *Tipy* → *Run workflow*.

Jen tipy, žádné automatické sázení.
