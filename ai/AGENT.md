# Fotbalový agent nad modelem (zkouška od 26. 12. 2026)

Otázka zkoušky: odhadne agent, který čte zprávy, čísla zápasu přesněji než samotný model (`bot/model.py`)?

1. Spusť `python -m bot.cisla` a `python -m bot.agent novy <den> E0`. Vznikne `ai/odhady/<den>.json` s čísly modelu.
2. Ke každému zápasu přečti zprávy: absence, tresty, trenér, styl, rozhodčí. Aspoň 2 zdroje, u každého **zkontroluj datum článku**
   (weby vracejí i rok staré náhledy stejné dvojice). Kurzy a tipy na sázky ignoruj.
3. Do `agent` zapiš jen čísla, která bys změnil, ve tvaru `"g": [domácí, hosté]`, a do `duvody` proč. Důvod musí být něco,
   co model nezná: nová absence, trest, změna trenéra nebo stylu. Forma, dlouhodobá zranění a síla týmu už v číslech jsou.
   Změna nejvýš o 20 %. Bez důvodu neměň nic. „Mimo branku“ se dopočítá samo ze střel.
4. `python -m bot.agent zkontroluj <den>` a commit **před prvním výkopem**. Po výkopu se odhad neupravuje.
5. Po zápasech `python -m bot.agent vyhodnot`. Porovnává jen změněná čísla, nezměněná by rozdíl jen ředila.

Laťka předem: agent dostane slovo do čísel, až když bude na aspoň 200 změněných číslech přesnější než model a celý
95% interval rozdílu (losují se zápasy) bude pod nulou. Do té doby je jeho text jen komentář.
Odhady agenta se nikde nevydávají za čísla modelu.
