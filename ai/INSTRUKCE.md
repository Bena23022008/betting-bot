# Krok 2 – AI rozbor (Claude)

Vstup: větev `data`, soubor `data/<den>/tips.json` (krok 1: statistiky, kurzy Betano, safe/value tipy).
Výstup: `data/<den>/ai.json` ve větvi `data`, pak spustit workflow `send.yml` (krok 3).

## Co dělat
1. U každého zápasu, který má aspoň jeden safe nebo value tip (pole `reasons`), dohledej na internetu
   (preview/zprávy z posledních dní): zranění a absence (i karty), pravděpodobné sestavy, formu posledních
   zápasů, motivaci (tabulka, pohár, derby), rotaci kvůli pohárům, počasí/hřiště, rozhodčího pokud je známý.
2. Ke každému tipu z `reasons` rozhodni `keep: true/false` a napiš krátký důvod (česky, 1–2 věty).
   Vyřaď tip jen s konkrétním důvodem (např. „chybí oba hlavní útočníci“ u tipu na góly).
   **Forma je hlavní kritérium.** U každého tipu porovnej posledních 5 zápasů obou týmů (výsledky, góly,
   a pokud jsou k dispozici, rohy/karty/střely). Když poslední zápasy tipu jasně odporují, tip vyřaď.
   **Střelci (blok „Střelci“, tip „Gól: Jméno“)** – povinně ověř: kolik gólů hráč dal v posledních 5 zápasech,
   jestli je zdravý a podle preview v základní sestavě. Vyřaď, když je zraněný, nejistý, čeká se lavička/rotace,
   nebo nedal gól v posledních 5 zápasech a tým je bez formy. Do důvodu napiš jeho poslední góly (např. „3 góly v posl. 5“).
   **Střely hráčů (blok „Střely hráčů“, tip „1+ střela na branku: Jméno“ / „2+ střely…“)** – stejně ověř zdraví
   a základní sestavu (hráč z lavičky střelu na branku často nestihne). Vyřaď při zranění, nejistotě, rotaci nebo změně pozice.
   **Od 13. 12. 2026 jsou všechny tipy na jednotlivé hráče (blok „Hráči“: gól, asistence, střely na branku,
   střely celkem, střely mimo branku, žlutá karta, fauly).** U KAŽDÉHO hráče ověř: je zdravý, není vykartovaný,
   podle preview / předpokládané sestavy začíná v základu a hraje na své obvyklé pozici. Vyřaď ho, když je zraněný,
   nejistý, čeká se rotace / lavička, nebo je to brankář. U karet a faulů zohledni rozhodčího, pokud je známý.
3. Nepřidávej nové tipy a neměň čísla ani kurzy. Píš česky, věcně, bez sázkařských slibů.

## Formát ai.json
{
  "day": "<YYYY-MM-DD stejný jako v tips.json>",
  "matches": {
    "<přesně pole match z tips.json, např. Liverpool – Leeds>": {
      "summary": "2–3 věty: co rozhodne zápas",
      "form": "forma obou týmů posledních ~5 zápasů",
      "news": ["Absence: …", "Sestava: …", "Motivace: …"],
      "sources": ["https://…"],
      "verdicts": [
        {"kind": "safe|value", "tip": "<přesně tip z reasons>", "keep": true, "reason": "…"}
      ]
    }
  }
}
Krok 3 (`bot/final.py`) všechno zkontroluje: neznámé zápasy a tipy zahodí, tip vyřadí jen s důvodem,
odstraní rozpory, ořízne texty a teprve pak pošle do Discordu a na web.
