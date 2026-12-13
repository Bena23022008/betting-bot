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

## Výběr do Discordu: `vyber.md` (od 13. 12. 2026, povinné)
Uživatel nechce do Discordu tabulky ani dlouhé seznamy, jen **pár nejlepších tipů na hráče s rešerší**.
Po ai.json napiš `vyber.md` (Markdown, česky, nejvýš ~3500 znaků) a ulož ho do větve data **před spuštěním send.yml**:
`cp /tmp/vyber.md vyber.md && scripts/save_data.sh <den> vyber.md && rm vyber.md`. Krok 3 ho pak pošle do Discordu místo všeho ostatního.
- Kandidáty ber z `players` (home/away) a `reasons` v tips.json. Čísla (průměr SnB/střel, góly,
  `last5_sot` = SnB v posledních 5 zápasech) opisuj přesně z dat, nic si nevymýšlej.
- Hlavní kritérium je **forma v posledních 5 zápasech** (např. trefil bránu ve 4–5 z 5) plus rešerše:
  je v předpokládané sestavě, není zraněný nebo vykartovaný a soupeř je slabý tam, kde hráč hraje
  (např. tým pouští nejvíc centrů nebo má zraněné krajní obránce → tip na křídelníka; leaky obrana → útočník).
  Slabinu soupeře uváděj, jen když ji zdroj opravdu uvádí. Jinak to napiš poctivě.
- Struktura: nadpis s datem; **✅ Jistější** (3–5 tipů); **💰 Odvážnější** (2–4 tipy); **🎟️ Tikety**
  (jistější a odvážnější tiket, 3 hráči z různých zápasů); **❌ Vynechal jsem** (krátce proč: nejistý start
  nebo zranění); poslední řádek „_Sestavy si zkontroluj hodinu před výkopem. Žádná záruka._“
- U každého tipu: `**N. Jméno 1+ SnB** · Domácí – Hosté HH:MM` a pod tím `↳` důvod s čísly a `Šance ~X %`
  (Poissonův odhad z průměru: P(1+) = 1 − e^(−λ), P(2+) = 1 − e^(−λ)(1+λ)). Šanci zaokrouhli dolů a nepřeháněj.
  Skutečný kurz Betano je jen u gólu, jinak napiš, ať si kurz ověří.
- Nevybírej hráče, jejichž start je nejistý, ani zápasy, které začínají dřív než 30 minut po odeslání.

## Denní jistoty ve 13:00 (od 14. 12. 2026, hlavní výstup)
Uživatel chce každý den ve 13:00 **jen jistoty**. Počet není omezený (klidně 8 i víc), ale jen opravdové jistoty.
- **Fotbal:** jen top 10 lig (Premier League, LaLiga, Serie A, Bundesliga, Ligue 1, Eredivisie, Liga Portugal,
  belgická liga, česká liga, turecká Süper Lig), z `data/<den>/tips.json` (`players`, `reasons`).
- **Hokej:** jen NHL, z `data/<den>/hokej.json` (pole `tips`, `kind` = safe), zápasy dnešní noci.
- Nejvýš 2 jistoty z jednoho zápasu (různí hráči). Kolik jich je, tolik jich dej (i 0). Nikdy nedoplňuj slabé tipy.
- Jistota = šance aspoň ~75 % (u NHL aspoň ~70 %, rozhodl uživatel 13. 12.), hráč trefil trh aspoň ve 4 z posledních 5 zápasů (u NHL aspoň 7/10),
  rešerše potvrzuje, že hraje v základu nebo na hlavní lajně (u NHL i první přesilovka), není zraněný a soupeř
  není v té věci nadprůměrně silný. U NHL ověř brankáře soupeře a jestli tým nehraje druhý zápas za dvě noci.
- U každé jistoty: hráč, trh, zápas a čas (Praha), 1–2 věty proč (čísla přesně z dat a fakta z rešerše) a odkaz na zdroj.
- Stejný výběr ulož i jako `vyber.md` (do Discordu). Čísla si nevymýšlej. Žádná záruka.
- **Povolené trhy (uživatel 13. 12. 2026):** fotbal = Gól, 1+ střela na bránu, 2+ střely na bránu, 3+ střely (celkem);
  NHL = Gól, Kanadský bod (1+ bod), 2+/3+/4+ střely na bránu, Vyloučení. Nic jiného nenabízej.
  **Míchej typy** (uživatel nechce jen 1+ SnB): u každého hráče vyber nejvyšší trh, který je pořád jistota
  (např. 2+ SnB místo 1+, když vychází). Z jednoho zápasu klidně 2 jistoty od různých hráčů.
- **Hranici piš vždy přesně jako sázkovka** (např. „nad 0,5 kanadského bodu“, „nad 1,5 střely na bránu“). Uživatel
  hlásil, že sázkovka (Tipsport/Betano) u hvězd často nabízí jen vyšší hranici (Jarvis jen nad 3,5 SnB, Aho jen nad 1,5 bodu).
  U hvězdných hráčů proto přidej i šanci na o stupeň vyšší hranici a jistotu dej jen na hranici, která je jistota.
