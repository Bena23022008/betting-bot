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
- **Hokej:** jen NHL, ale NE jistoty: value tipy (viz sekce „NHL value tipy“ níže). Pravidla jistot níže platí jen pro fotbal.
- Nejvýš 2 jistoty z jednoho zápasu (různí hráči). Kolik jich je, tolik jich dej (i 0). Nikdy nedoplňuj slabé tipy.
- Jistota = šance aspoň ~75 %, hráč trefil trh aspoň ve 4 z posledních 5 zápasů,
  rešerše potvrzuje, že hraje v základu, není zraněný a soupeř není v té věci nadprůměrně silný.
- U každé jistoty: hráč, trh, zápas a čas (Praha), 1–2 věty proč (čísla přesně z dat a fakta z rešerše) a odkaz na zdroj.
- Stejný výběr ulož i jako `vyber.md` (do Discordu). Čísla si nevymýšlej. Žádná záruka.
- **Povolené trhy (uživatel 13. 12. 2026):** fotbal = Gól, 1+ střela na bránu, 2+ střely na bránu, 3+ střely (celkem). Nic jiného nenabízej.
  **Míchej typy** (uživatel nechce jen 1+ SnB): u každého hráče vyber nejvyšší trh, který je pořád jistota
  (např. 2+ SnB místo 1+, když vychází). Z jednoho zápasu klidně 2 jistoty od různých hráčů.
- **Hranici piš vždy přesně jako sázkovka** (např. „nad 0,5 kanadského bodu“, „nad 1,5 střely na bránu“). Uživatel
  hlásil, že sázkovka (Tipsport/Betano) u hvězd často nabízí jen vyšší hranici (Jarvis jen nad 3,5 SnB, Aho jen nad 1,5 bodu).
  U hvězdných hráčů proto přidej i šanci na o stupeň vyšší hranici a jistotu dej jen na hranici, která je jistota.

## NHL value tipy (od 14. 12. 2026, nahrazuje NHL jistoty)
Uživatel chce hokej ve stylu „NHL God“ (nhlgod.cz): ne jistoty, ale **sázky s výhodou proti kurzu**.
- Zdroj: `data/<den>/hokej.json`, pole `picks` (návrh bota, max 5) a `candidates` (všechny trhy s `p`, `odds`, `edge`).
- Trhy: hráč dá gól, hráč získá kanadský bod, hráč NEzíská bod, hráč nad X,5 střel na bránu, vítěz zápasu vč. prodloužení,
  počet gólů v zápase (jen hranice X,5), střely týmu/zápasu a „každý tým 3+ trestů“ (ty nemají kurz: uveď „sázej jen za kurz aspoň X“).
- Kurz 1,80–4,00, výhoda (edge) 5–22 %. Vklad 4–6/10 podle výhody (z dat). 2–5 tipů za noc, max 2 z jednoho zápasu.
- Rešerše u každého tipu (povinně): potvrzení brankáři (DailyFaceoff, oficiální zprávy klubů), sestavy a lajny,
  přesilovka, zranění, back-to-back. Když rešerše tip vyvrací (hráč nehraje, spadl do 4. lajny, změna brankáře proti tipu),
  tip vyhoď. Můžeš vzít i jiného kandidáta z `candidates`, který splňuje kurz a výhodu, nikdy nevymýšlej čísla ani kurzy.
- Zápis: tip, zápas a čas (Praha), proč (čísla z dat + fakta z rešerše), „šance ~X %, kurz Pinnacle Y, vklad N/10“.
  Kurz je z Pinnacle; uživatel sází v české sázkovce, tak připiš, ať bere jen za stejný nebo vyšší kurz.
- Když nic nesplňuje, napiš „Dnes v NHL žádná value“. Žádná záruka.

## Poučení z chyb (povinné každý den, uživatel 13. 12. 2026: „vždycky se poučuj ze svých předchozích chyb“)
**Krok 0, ještě před výběrem:**
1. Vyhodnoť včerejší výběr: stáhni `data/<včera>/vyber.md`. U fotbalu dohledej skutečné statistiky hráčů
   (góly, střely, střely na bránu z reportů zápasů), u NHL vezmi `data/<dnes>/nhl_bilance.md` (bot ho počítá sám z MoneyPuck).
   Každý tip označ ✅ / ❌ / ➖ (nehrál).
2. U každého ❌ najdi PROČ (hráč střídal, soupeř hrál zavřeně, jiná hranice v sázkovce, hraný zápas už začal, špatná rešerše…)
   a připiš 1 řádek poučení do `data/pouceni.md` (větev data, soubor se jen doplňuje: `datum – chyba – nové pravidlo`).
   Ulož přes `scripts/save_data.sh` nejde (ukládá do složky dne), proto: worktree větve data, uprav `data/pouceni.md`, commit, push.
3. Přečti celý `data/pouceni.md` a jeho pravidla dnes dodrž. Pravidla z poučení mají přednost před čísly bota.
4. Do zprávy uživateli dej na začátek 1–2 řádky: „Včera: X/Y vyšlo“ a hlavní poučení.

**Dosavadní chyby (už se nesmí opakovat):**
- 11. 12.: Elche–Sevilla pod 8,5 rohů, celá sezóna sedí, ale poslední zápasy ne → bezpečný tip musí sedět i v posledních 5.
- 13. 12.: tipy na zápas, který už začal (Mainz–Freiburg), a zápas dvakrát (Vitória) → jen zápasy aspoň 20 min před výkopem, bez duplicit.
- 13. 12.: NHL „jistoty“ na hranici, kterou sázkovka nevypisuje (Jarvis jen nad 3,5 SnB, Aho jen nad 1,5 bodu, Fantilli a Matthews nad 3, Gauthier nad 4)
  → tipuj jen hranici, kterou sázkovka opravdu nabízí; u hvězd ji ověř.
- 13. 12.: NHL celkové góly z celočíselné (asijské) hranice → jen hranice X,5.
- Zkratky týmů (STL–TBL) → vždy celé názvy týmů.

## Poznatky ze zpětného testu (14. 12. 2026, data: PitchAPI celá sezóna, MoneyPuck 2 sezóny) – řiď se jimi
- **Forma posledních 5 zápasů je skoro šum.** „Trefil 5/5“ nebo „4/5“ predikuje hůř než průměr za celou sezónu.
  Hráč v „horké formě“ (posl. 5 o 30 % nad sezónou) vyšel o 3–8 b. méně, než se čekalo. Nikdy nevybírej tip jen kvůli sérii.
- **Šance bota jsou už kalibrované** (fotbal i NHL): číslo `p` odpovídá skutečné četnosti. Nepřidávej k němu „pocitem“.
- **Fotbal jistoty jsou vzácné:** 1+ SnB s nekalibrovaným odhadem 75 % vycházela jen v 61–69 %. Skutečných ≥75 % je pár týdně.
- **Silná obrana soupeře platí naplno** (fotbal: o 5 b. méně střel na bránu), slabá obrana pomáhá méně.
- **Minuty a role jsou nejdůležitější:** hráč, který bývá střídán (< 70 min), vychází hůř. Ověř, že hraje celý zápas.
- **NHL:** střely mají větší rozptyl než Poisson (bot používá negativně binomické rozdělení), venku a druhý zápas
  za dvě noci ~1,5 b. méně, góly nejlépe podle xG. 4+ střely na bránu jsou skoro vždy přeceněné, nedávej je jako jistotu.
- **Value:** výhoda přes ~15 % proti Pinnacle většinou znamená chybu (nehraje, změna lajny), ne skutečnou výhodu. Ověř sestavu.

## Priorita od 14. 12. 2026 (uživatel: „chci hlavně fotbal střelce, na ty se zaměřuj“)
- **Hlavní výstup = fotbaloví střelci:** gól, 1+ střela na bránu, 2+ střely na bránu, 3+ střely (top 10 lig).
  Většinu času rešerše věnuj jim: potvrzené/předpokládané sestavy, minuty, penalty a standardky, slabá místa soupeře.
- Dej dvě části: **Jistoty** (kalibrované p ≥ 75 %) a **Střelci s hodnotou** (p 45–70 %, kurz 1,5–2,5, max 5),
  ať je i v den bez jistot co hrát.
- NHL jen jako krátký doplněk na konci (max 2–3 value tipy), nebo vůbec, když nic nevychází.

## Kontrola střel hráčů (od 15. 12. 2026)
Před každým tipem na střely / střely na bránu projdi 5 bodů:
1. **Role, ne jméno** – sázej na objem střel (sezónní průměr na start), ne na to, že hráč dal minule gól. Hledej i ofenzivní záložníky a křídla se střeleckou rolí a exekutory standardek, ne jen slavné devítky.
2. **Soupeř** – tip jen když soupeř pouští nadprůměr střel (faktor soupeře ≥ 1,0). Proti hlubokému kompaktnímu bloku (málo povolených střel) tip vynech.
3. **Scénář zápasu** – preferuj favorita, který bude mít míč, a zápasy, kde o něco jde. Vyhýbej se zápasům bez motivace a „šachovým“ zápasům na 0:0.
4. **Sestava a minuty** – jen hráč v potvrzené sestavě; hráč, který v základu často střídá před 75. minutou, je vyřazen (props.py MIN_FULL_RATE). Pokud sázkovka nabízí „pojistku při střídání“, uveď to.
5. **Penalty** – exekutor penalt má navíc cestu ke střele na bránu; zmiň to v důvodu.
Nikdy nesázej trh, kde kurz u sázkovky je pod férovou cenou podle našich dat (p × kurz < 1).
Doplněk (druhé video, 15. 12.):
- Jednostranný zápas ≠ jistota vysokých střel: když favorit rychle vede o 2 góly, zpomalí. U velkých favoritů nesázej vysoké týmové „over“ střel (počítej jen ~60 % šanci).
- Zápas, který nejde přečíst (nejasné, jestli bude otevřený), vynech.
- Otevřený zápas → spíš „více střel na bránu“ než „více střel“; zavřený zápas → spíš „méně střel“ než „méně střel na bránu“.
- Rozsah čísel ber z posledních zápasů obou týmů, ale vždy s ohledem na sílu tehdejších soupeřů.

## Strategie a pravidla (od 16. 12. 2026)
Podle vyhodnocení tipů 13.–15. 12. (uživatel: „co průměrně vychází nejlíp, na tom budovat strategii“):
1. **Sázet hlavně:** 1+ střela na bránu hlavního střelce (8/9), 3+ střely objemového střelce (~4/5), 1+ střela (7/9, chyby jen u hráčů na lavičce), NHL „hráč NEzíská bod“ u obránců / 3. lajny (4/5).
2. **Nesázet:** fauly (6/11 = loterie), týmové „méně než“ (rohy, poločas, góly u týmů s velkým objemem střel), 2+ střely u křídel a rotujících hráčů, pohárové výhry favoritů v 90 minutách.
3. **Pravidlo 5 tiketů:** 5 tiketů se stejným vkladem, každý kurz ≥ 1,70 (3 z 5 = nula), cíl ~1,85. Varianta „jistoty“ (~1,3–1,5) potřebuje 4 z 5 – vždy to uživateli napsat.
4. **Férová šance bez marže:** kde má Pinnacle (nebo jiná ostrá sázkovka) stejný trh, spočítat férovou šanci bez marže a sázet jen tam, kde je kurz u nás vyšší než férový.
5. **CLV (kurz při výkopu):** u každého odeslaného tipu zapsat kurz při tipu i kurz těsně před výkopem. Když kurz před výkopem klesl, tip byl dobrý i při prohře; dlouhodobě záporné CLV = typ sázky přehodnotit.
6. **Korelace v Bet Builderu:** nohy ze stejného zápasu spolu souvisí (stejný hráč střely + na bránu, výhra favorita + góly). Kurz Bet Builderu je nižší než součin – psát „asi“, nepočítat šanci jako součin nezávislých nohou a nedávat jednoho hráče do více tiketů, pokud to jde.
7. **Sestavy:** hráčské tipy jen po potvrzené sestavě (2 zdroje), v poháru počítat s rotací.
8. **Bet Buildery (uživatel 16. 12.):** skládat z kombinace střel na bránu, střel, rohů, karet a faulů – „cokoliv z toho, ale nejlepší“. U každého zápasu vzít nohy s nejvyšší úspěšností (sezóna + posledních 5 + soupeř) a reálným kurzem z Betana. Rohy/karty/fauly brát jen jako „více než“ s velkou rezervou nebo u hráče s faulem v ≥ 80 % startů; týmová „méně než“ jen výjimečně (viz bod 2).

## Tikety s kurzem 4–5 (od 17. 12. 2026, má přednost před pravidlem 5 tiketů a jistotami)
Uživatel 17. 12.: „sóla jsou za 100 Kč k ničemu, chci tikety s kurzem 3 až 7, ideálně kolem 4–5, ať je to sranda“.
1. **Výstup = 2–3 tikety denně**, každý celkový kurz **3,5–6 (cíl 4–5)**, stejný vklad. Sóla a „jistoty“ za 1,2–1,3 už neposílat.
2. **Složení:** 3–4 nohy po ~1,45–1,75, **každá noha z jiného zápasu** (nezávislé, kurz = součin). Bet Builder z jednoho zápasu jen jako 1 noha.
   Jeden hráč nejvýš v jednom tiketu.
3. **Nohy (uživatel 17. 12.):** hlavně **střely na bránu a střely hráčů**, k tomu **rohy, karty, fauly a góly hráčů**.
   Ostatní trhy jen výjimečně, když vyjdou výrazně nejlíp. Vždy zhodnoť všechny tyto trhy a vyber nohy s nejlepší hodnotou podle kurzu.
   Fauly a týmová „méně než“ (rohy/karty) jen s velkou rezervou (hráč faul v ≥ 80 % startů, „více než“ přednostně), protože dřív vycházely hůř.
   Každá noha musí mít hodnotu: kalibrovaná šance × nejlepší kurz > 1,05. Šanci tiketu napsat poctivě (součin, typicky 20–25 %, tj. vyjde asi 1 z 4–5).
4. **Tři sázkovky:** uživatel má **Betano, Tipsport, Fortuna**. U každé nohy uvést, kde je kurz nejvyšší, a tiket postavit u sázkovky, kde vyjde nejlíp.
5. **Načasování:** uživatel sází večer a kolem 16–17 h, přes den ne. Tikety skládat hlavně ze zápasů s výkopem **od 17:00**.
   Kandidáty poslat dřív, finální tiket po potvrzených sestavách (~45 min před prvním výkopem tiketu).
6. **Zprávy piš krátce a jednoduše** (uživatel: „piš to jednodušeji, ať to nemusím číst“): tiket, nohy s kurzem, celkový kurz, jedna věta proč. Žádné dlouhé rozbory.
7. Dál platí: potvrzené sestavy ve 2 zdrojích, žádné poháry s rotací, žádní střelci outsidera, CLV a vyhodnocení každého tipu.

## Zprávy o hráčích a týmech (od 17. 12. 2026, uživatel: „nonstop čti zprávy, furt se posouvej“)
Každý běh (ráno, odpoledne, večer) čte zprávy z více zdrojů (klubové weby, místní média, BBC/Sky, Marca/AS, Gazzetta, Kicker, L'Équipe, Record/A Bola, iSport, Fanatik…) k týmům, které hrají v příštích ~3 dnech v top 10 ligách:
- zranění, karty, návraty, rotace, předpokládané sestavy,
- forma hráčů (kdo teď hodně střílí / je bez formy),
- trenér (nový trenér, pod tlakem, odvolání, změna rozestavění),
- morálka a nálada v kabině (krize, hádky, série proher, finanční problémy, „týmu je to jedno“ vs. tým jede).
Zapiš to stručně do `data/zpravy/<den>.md` (větev data; `scripts/save_data.sh zpravy <soubor>` uloží do data/zpravy/): tým → body → zdroj (URL). Každé tvrzení o absenci nebo krizi potvrď ve 2 nezávislých zdrojích, jinak napiš „nepotvrzeno“.
Při stavbě tiketů vždy přečti posledních ~3 dny zpráv. Tým v krizi / se špatnou náladou: jeho střelce nebrat, proti němu spíš střely a rohy soupeře. Nový trenér nebo změna rozestavění: sezónní čísla brát opatrně.

## Denní rozvrh (od 18. 12. 2026)
- **09:47 Zprávy + poučení:** vyhodnotit včerejší tikety (každá noha zvlášť, zapsat do data/pouceni.md), přečíst zprávy (sekce výše), uložit data/zpravy/<den>.md. Nic neposílat, jen v threadu 2–3 věty.
- **16:12 Tikety dne:** 2–3 tikety s kurzem ~4–5 ze zápasů od 17:00 (sekce „Tikety s kurzem 4–5“), krátce.
- **19:12 Kontrola sestav:** u tiketů z 16:12 zkontrolovat oficiální sestavy (2 zdroje). Když hráč nehraje v základu, napsat náhradní nohu. Když je vše OK, jedna věta.
- GitHub (backtest.yml) dál přepočítává kalibraci 3× denně.

## Jak vyhodnocovat zápas (učení 17. 12. 2026 – zpětný test ~9 800 startů + ověřené postupy)
**Co říkají naše data (data/backtest/backtest_fotbal.md):**
- Střelci **outsidera** (tým vystřelí výrazně míň než soupeř): všechny trhy na střely vycházejí o 2–5 b. hůř, než model čeká → nebrat.
- Střelci **výrazného favorita**: 1+ střela vychází o ~3 b. líp → nejlepší typ nohy na tiket.
- **Silná obrana soupeře** (povoluje málo střel): −4 až −5 b. u všech trhů → nebrat ani s vysokým p.
- **Gól hráče** model nadhodnocuje o 3–4 b. ve všech situacích → gól jen u penaltového exekutora favorita a s kurzem, kde je velká rezerva.
- **2+ střely na bránu** nadhodnocené o ~4 b. → raději 1+ SnB nebo 2+/3+ střely celkem.
- **1+ faul:** syrový Poisson přestřeluje (řekne 75–85 %, reálně 69–77 %). Brát jen když Poisson ≥ 80 % a odečíst ~7 b. **2+ fauly nesázet** (model 60–75 % → reálně 46 %).
- **Žlutá karta hráče:** z historie hráče se předpovědět nedá (model 30–50 % → reálně ~20 %). Jen výjimečně: přísný rozhodčí + derby/vyhrocený zápas + hráč v souboji s rychlým křídlem, a kurz ≥ 4.
**Kontrolní seznam před každou nohou (z ověřených postupů, statshub/OLBG/NBC Sports):**
1. Role a minuty: hraje celý zápas v základu, kope standardky/penalty, střílí i z dálky (objem střel).
2. Soupeř: kolik střel/rohů povoluje doma/venku, jestli hraje hluboký blok.
3. Scénář: kdo bude mít míč a územní převahu (→ střely a rohy favorita); derby a pohárová finále bývají zavřenější (méně střel, víc karet).
4. Rozhodčí (karty, fauly): jeho průměr karet na zápas, ve 2. poločase padá víc karet; derby, zápasy o záchranu/titul, velký rozdíl sil → víc faulů outsidera.
5. Rohy: rohy získané týmu vs. povolené soupeře doma/venku, křídla a krajní obránci, kteří centrují; tým s převahou míče proti bloku = víc rohů.
6. Únava a program: 3. zápas za 7 dní, cestování po evropských pohárech → rotace a méně střel.
7. Zprávy: trenér, nálada, zranění (sekce „Zprávy o hráčích a týmech“), vše ve 2 zdrojích.
8. Kurz: porovnat Betano / Tipsport / Fortuna, noha jen když kalibrované p × nejlepší kurz > 1,05.

## Rohy a karty – co říká zpětný test (17. 12. 2026, data/backtest/backtest_tymy.md, 3 207 zápasů, 9 lig, 2 sezóny)
Model = průměr „co tým získá“ + „co soupeř povolí“ (celá sezóna). Klíčové je **rozdělení sil podle kurzu na výsledek**:
**Rohy**
- **Výrazný favorit (kurz ≤ ~1,5):** jeho rohy model hodně podceňuje → favorit 5+ rohů vyšlo 76 % (model 60 %), 6+ rohů 64 % (model 46 %), 4+ rohy 87 %. Nejlepší rohová noha na tiket.
- Ve stejných zápasech **outsider získá málo rohů:** outsider 3+ rohy jen 59 % (model 73 %) → nesázet; „outsider pod 4,5 rohu“ 75 %.
- Celkem rohů nad 8,5 / 9,5 v zápasech s výrazným favoritem o ~7–8 b. líp než model.
- **Rohy celkem „pod“** nevychází (model přestřeluje o 4–8 b.) → nesázet, výjimka jen vyrovnaný zápas a „pod 11,5“.
- Vyrovnaný zápas (favorit < 45 %): model sedí, žádná výhoda.
**Žluté karty**
- **Vyrovnaný zápas** = víc karet: 3+ žluté 79 % (model 71 %), 4+ žluté 62 % (model 54 %), každý tým 2+ žluté ~65 %. Nejlepší karetní noha.
- **Výrazný favorit** = málo karet: 4+ žluté jen 45 %, favorit 2+ žluté 44 % → nesázet „více“; „pod 5,5 žluté“ 84 %.
- Rozhodčí podle jeho průměru (jen Premier League v datech) zpřesnění nepřinesl → bonus, ne důvod tipu. Derby a zápasy o záchranu/titul brát podle zpráv.
**Pořadí síly noh pro tiket (rohy/karty):** favorit 5+ rohů (kurz ≤ 1,5 favorit) > outsider pod 4,5 rohu > 3+ žluté ve vyrovnaném zápase > 4+ žluté ve vyrovnaném zápase. Vždy jen když p × nejlepší kurz > 1,05 – sázkovky favoritovy rohy taky znají, takže kurzy na ně bývají nízké.

## Odkazy místo dlouhého textu (od 18. 12. 2026, uživatel: „posílej jen linky na vytvořené tikety“)
- V tips.json má každý zápas `bookmaker` = {book, url, slips}. `url` = odkaz na zápas u sázkovky, `slips` = odkazy/kódy na tiket pro jednotlivé sázky (když je sázkovka dává).
- Tiket posílej co nejkratší: „🎟️ Tiket 1 – kurz X“ a pod tím jen nohy jako odkazy: `[Hráč 1+ SnB @1,55](odkaz)`. Když existuje odkaz na tiket (`slips`), použij ho; jinak odkaz na zápas (`url`). Žádné dlouhé důvody, max 1 krátká věta na tiket.
- Odkaz, který otevře celý hotový tiket najednou, umí jen sázkovka sama (sdílení tiketu ve svém účtu) – nevymýšlej ho. Když odkaz chybí, napiš jen sázkovku a zápas.

## Týmové fauly, střely a střely na bránu (noční zpětný test 18. 12. 2026, data/backtest/backtest_tymy.md)
- **Hlavní poznatek:** průměrový model (útok + obrana) ve všech 9 ligách **podceňuje dominanci výrazného favorita** (kurz ≤ ~1,5): favorit 14+ střel 80 % (model 58 %), favorit 5+ na bránu 78 % (model 58 %), 6+ na bránu 65 %, střely celkem 22+ 84 %, na bránu celkem 8+ 77 %, outsider pod 10,5 střely 65 %, outsider pod 3,5 na bránu 64 %.
  → U zápasů s výrazným favoritem ber u jeho týmových statistik šanci **o ~15–20 b. vyšší** než průměry. Sázkovky to ale vědí taky – noha jen když kurz pořád dává hodnotu.
- **Fauly:** výrazný favorit = méně faulů (favorit pod 12,5 faulu 70 %, fauly celkem pod 24,5 67 %); vyrovnaný zápas = víc faulů (celkem 22+ 73 %).
- **Ligy:** Bundesliga má málo faulů (celkem 22+ jen 42 %, pod 24,5 80 %), Süper Lig hodně (22+ 85 %, 24+ 73 %). Ve všech ligách platí efekt favorita výše.
- Vyrovnaný zápas (favorit < 45 %): týmové střely a rohy model trefuje, výhoda není – tam hledat spíš karty a fauly „více“.

## Simulace tiketů (noční zpětný test 18. 12. 2026, 2 sezóny, každý den nejlepší nohy z různých zápasů)
Skutečná úspěšnost tiketů složených podle našich pravidel (data/backtest/backtest_tymy.md, sekce „Simulace tiketů“):
- Favorit dominuje (rohy/střely/na bránu favorita s kurzem ≤ 1,5), 4 nohy po ~1,45–1,8: vyšlo 27 % (férový kurz ~3,7); 3 nohy: 35 % (~2,9).
- Karty/fauly „více“ ve vyrovnaných zápasech, 4 nohy: vyšlo 45 % (~2,2); 3 nohy 60 %.
- Mix obou, 4 nohy po ~1,45–1,8: vyšlo 32 % (férový kurz ~3,2).
**Doporučení pro tiket s kurzem 4–5:**
1. **4 nohy po ~1,45–1,65** z různých zápasů je nejlepší cesta (3 nohy na kurz 4–5 potřebují nohy po ~1,7, což jsou slabší sázky).
2. **Míchat dva typy:** 2 nohy „favorit dominuje“ (jeho rohy, střely na bránu, střely hráčů favorita) + 1–2 nohy „karty/fauly ve vyrovnaném zápase“. Typy na sobě nezávisí, tiket je stabilnější.
3. Tiket má hodnotu, jen když nabízený celkový kurz je **vyšší než férový** (u 4 noh ~3,2–3,7). Když sázkovka nabízí na stejné nohy jen ~3, nesázet – vypisuje vyšší hranici (např. favorit nad 6,5 rohu místo 4,5). Vždy porovnej hranici sázkovky s tou z testu.
4. Simulace používá pevné hranice (např. favorit 5+ rohů), reálná hranice u sázkovky bývá jiná → šanci počítej pro hranici, kterou sázkovka opravdu nabízí.

## Statistiky před kurzem (od 18. 12. 2026, uživatel: „nemusíš řešit tolik kurz, ale spíš se fakt soustředit na statistiky“)
- Nohy vybírej **podle statistik**, ne podle hodnoty kurzu. Pořadí: úspěšnost v sezóně (doma/venku zvlášť), soupeř (co povoluje), scénář zápasu (favorit/vyrovnaný), potvrzená sestava, zprávy.
- Noha na tiket jen když statistika drží: hráč ≥ 80–85 % startů (např. 13/16, 14/17; uživatel 18. 12.: „spíš to dej na 80–85 %“) a stejný směr doma/venku i u soupeře; týmová noha ≥ 80–85 % v relevantním rozdělení (doma/venku, favorit/vyrovnaný).
- Kurz slouží jen k tomu, aby tiket vyšel na ~4–5 a aby se vybrala nejlepší sázkovka. Pravidlo „p × kurz > 1,05“ už není podmínka, jen poznámka.
- Nohy s 80–85 % mají kurzy ~1,15–1,35, takže tiket na ~4–5 potřebuje víc noh (5–7, každá z jiného zápasu). Šanci tiketu napiš poctivě.
- **„Méně než“ je stejně v pořádku jako „více než“** (uživatel 18. 12.). Rozhoduje jen statistika ≥ 80–85 %. Ze zpětného testu drží: jasný favorit → žluté celkem pod 5,5 (84 %); Bundesliga fauly celkem pod 24,5 (80 %); outsider pod 4,5 rohu (75 %, jen s rezervou nebo vyšší hranicí). Rohy celkem „pod“ model přeceňuje → jen když konkrétní data obou týmů dávají ≥ 85 % (např. Fiorentina venku pod 10,5 v 8/8).
- U každé nohy uveď hlavní číslo (např. „12/16 startů, doma 7/8“), ne výhodu v procentech.

## Poctivý názor, žádné přitakávání (uživatel 19. 12. 2026)

Když se uživatel zeptá, jestli je tip / noha / tiket blbost („a co tenhle tiket, není to blbost?“):
- Neříkej automaticky „máš pravdu“. Posuď to podle čísel: sezónní průměr doma/venku, úspěšnost (x/N),
  síla obrany soupeře (kolik střel na bránu / rohů / karet soupeř povoluje), sestavy a absence, poučení z data/pouceni.md.
- Když čísla sedí (např. Leipzig doma ~5 střel na bránu a Dortmund povoluje nadprůměr), řekni jasně, že je to v pohodě, a proč.
- Když nesedí, řekni to stejně jasně, s čísly, a navrhni lepší variantu (nižší hranici nebo jinou nohu).
- Jedna věta verdikt (✅ v pohodě / ⚠️ riskantní / ❌ blbost) + 2–3 čísla jako důkaz. Žádná záruka.

## Poučení před každým tiketem (od 18. 12. 2026, uživatel: „vždycky se poučuj a podle toho stav dál“)
- Před stavbou tiketu přečti `data/pouceni.md` a `data/bilance.md` (větev data).
- Každou nohu porovnej s poučeními. Když noha jde proti poučení, vyhoď ji nebo vysvětli, proč tentokrát neplatí.
- 18. 12.: „Favorit více než X karet“ prohrálo (Bayern 0 karet). Karty „více“ dávej jen do vyrovnaných zápasů. U dominujícího favorita dávej spíš „méně karet“ nebo jeho rohy. Střelci 1+ na bránu hlavních útočníků v základu (4/4) zůstávají základ.

## Formát tiketů: vždy 3 (od 19. 12. 2026, uživatel: „v tomhle stylu to dělej vždy takhle 3“)

**Povinné srovnání se soupeřem u KAŽDÉ nohy (uživatel 19. 12.: „na tyhle věci fakt nezapomínej“):**
- Střely / střely na bránu hráče nebo týmu → kolik jich soupeř povoluje (doma/venku) a řádek „podle soupeře“ z `eval.yml players=` (silná/střední/slabá obrana).
- Rohy → rohy získané týmem vs. rohy, které soupeř povoluje (doma/venku).
- Karty / fauly → fauly a karty obou týmů, vyrovnanost zápasu (kurz na výsledek); rozhodčí jen jako poznámka (test PR #4: nic nepřidal).
- Do tikety.json i do chatu dej u každé nohy krátké „proč“ se dvěma čísly: vlastní průměr + co soupeř povoluje (např. „Leipzig doma 5,8 SnB, Dortmund venku povoluje 4,9“). Noha bez tohohle srovnání na tiket nepatří.
- Nejdřív betbuildery po zápasech (3–4 nohy ≥ ~80–85 %, rohy, karty MÉNĚ, týmové střely na bránu, střelci), kurzy z Betana.
- Z nich 3 tikety (nohy řádek po řádku: sázka · kurz · zápas):
  - 🟢 Jistotka ≈ 2: jen nejsilnější nohy (85–100 %).
  - 🟡 Střední ≈ 4–5: jistotka + další nohy.
  - 🔴 Větší ≈ 10+: střední + další nohy (případně tip na ~17).
- Upozorni, že společné nohy shodí všechny tři tikety, proto do jistotky jen nejsilnější sázky.

## Všechno až po sestavách (od 20. 12. 2026, uživatel: „ty tipy tam posílej až po sestavách… vždycky to celý zápas vyhodnoť po sestavách“)
- Každý zápas (hráčské i týmové nohy) vyhodnoť znovu, až je **oficiální** sestava. Předpokládaná sestava nestačí.
- Po sestavě zkontroluj: hraje střelec od začátku? Točí favorit sestavu (víc než 3 změny → jeho rohy/SnB/střely „více“ vyhodit)? Chybí klíčový obránce či záložník (karty/rohy se mění)?
- Noha, která po sestavě neobstojí (< 80 %), jde z tiketu ven nebo se vymění za jinou ≥ 80 % ze zápasu s potvrzenou sestavou.
- Bot po potvrzené sestavě označí nohy `"overeno": "HH:MM"` (`bot/lineupcheck.py`) a web píše „✅ ověřeno po sestavě“ / „⏳ čeká na sestavu“. Tiket má štítek „✅ vše ověřeno – můžeš vsadit“, až jsou ověřené všechny nohy.
- Do chatu piš uživateli, že vsadit má až po štítku ✅. Žádná záruka.

## Změny strategie dělá Claude sám (uživatel 21. 12. 2026)
Uživatel: „chci abys to dělal sám i ty velké změny“. Počet noh, trhy a hranice šancí smíš měnit bez ptaní, ale jen když to podloží zpětný test nebo bilance (hranice úspěchu daná předem). Každou změnu zapiš do Wordu (`zapis.py`) a napiš uživateli 1 větu. Vklad 100 Kč na tiket se nemění.
Zpětný test 21. 12.: únava (≤ 3 dny od minulého zápasu týmu) −2 b. u hráčů (`props.TIRED_PEN`); brzké střídání v posl. 3 startech šanci nesnižuje; jistota hráče až od 12 startů a ≥ 70 % startů 75+ min.

## Výsledek zápasu: výhra / neprohra / bez remízy favorita (uživatel 21. 12. 2026)
Uživatel: „klidně už začínej dávat na fakt ty favority… Money line, pokud to není vyrovnaný zápas“. Bot (`sheet.result_tips`) dává „Výhra X“ jen když trh (kurz 1X2 bez marže) − 2 b. ≥ 80 % (kurz zhruba ≤ 1,22); jinak „Neprohra X“ nebo „Bez remízy“, pokud ≥ 80 %. Vyrovnané zápasy nikdy. Před tiketem ověř sestavy (rotace favorita před pohárem!). Max. 1 výsledková noha na zápas.

## Jen předpovědi, žádné tikety (od 24. 12. 2026 23:36, uživatel: „nechci tikety, chci abys čistě předpovídal, jak ty predikce na různé věci vyjdou nebo ne“ – MÁ PŘEDNOST před vším o tiketech níže)
1. Žádné tikety, nohy, sázky ani výzvy k sázení. Nic nového do tikety.json.
2. Před výkopem: čísla z modelu (přednost data/sestavy/cisla-<den>.json se sestavou), pak `python -m bot.predikce zapis <cisla.json> data/predikce/<den>.json /mnt/project-files/predikce/<den>.md` – všechna pásma 55–95 % (nad i pod), v md jedna linka na trh nejblíž 80 %.
3. Po zápasech: `python -m bot.predikce vyhodnot data/predikce/<den>.json /mnt/project-files/predikce/<den>.md` (skutečná čísla z football-data.co.uk, vychází út/pá; dřív ručně z eval.yml). Hlavní měřítko = kalibrace: v pásmu „75–85 %“ má vyjít ~80 %.
4. Kurzy jen pro porovnání (šance z kurzu), nikdy nemění naše čísla.

## Nejdřív čísla, pak kurz (od 26. 12. 2026, uživatel 24. 12. 17:10 – PLATÍ PRO KAŽDÝ TIKET)
1. Pro každý zápas NEJDŘÍV bez kurzů spočítej čísla pro každý tým: rohy, žluté karty, střely na branku, střely mimo (když jsou data), fauly, góly – „Barcelona čekáme 6,1 rohu, Real 4,8…“ (statistiky doma/venku, soupeř, forma, sestavy). Nástroj: `python3 /mnt/project-files/analyzy/predikce.py "<domácí>" "<hosté>" <log>` (čekané číslo + linka, kterou to podrží na ≥ 85 %).
2. Čísla napiš uživateli / do rozboru u každého zápasu.
3. Teprve POTOM hledej linku na Betanu. Když Betano nabízí jen těžší linku než naše (např. my „víc než 7,5 rohu“, Betano jen 8,5+), sázku ŠKRTNI. NIKDY neposouvej čísla ke kurzu („tak možná 9“ = zakázáno).
4. Na tiket jen sázky, které sedí na čísla + analýzu. Co je mimo čísla, škrtnout a jít dál.
5. PŘEHLED K VÝBĚRU (uživatel 24. 12. 17:15): u každého zápasu vypiš sázky s naší šancí ≥ 80 % a kurzem Betana 1,20–1,40 (sázka · naše % · kurz · % na nulu = 1/kurz). Uživatel si vybírá sám. Když je naše % pod nulou kurzu (např. 80 % u 1,20 – na nulu 83 %), napiš „dlouhodobě ztrátové“. Soubor /mnt/project-files/analyzy/prehled/<den>-*.md, po sestavách přepočítat.
6. Po zápasech vyhodnoť KAŽDÝ řádek přehledu (i nevsazené) a porovnej, jestli byla blíž naše %, nebo šance podle kurzu.

## Tiket jistot (od 24. 12. 2026, uživatel 23. 12. 23:34, MÁ PŘEDNOST před „Tiket s kurzem 5+“)
„Pojď fakt sázet jistoty, vykašli se na pravidla co máme a prostě mi dávej ty top top tiket“ + „kurz neřeš, prostě ty top sázky vyber“.
1. Jeden tiket za 100 Kč (od 24. 12. 17:26 jen test, uživatel nesází → "placed": false): 3 NEJJISTĚJŠÍ nohy dne (každá ≥ 85 %), KAŽDÁ Z JINÉHO ZÁPASU. Backtest s NOVÝM modelem (24. 12., trénink 2025/26, test 2026/27, data/backtest/backtest_tikety_model.md): 3 nohy → trénink 82 %, test 37/40 (92 %); 4 nohy trénink jen 78 % (pod laťkou 80 %), test 83 %; 5+ noh pod 80 %. Starý výpočet měl u 4 noh 28/30. Méně noh (1–2) jen když 3 silné nejsou.
2. Celkový kurz se neřeší (žádné minimum).
3. Jen trhy, které Betano nabízí; top ligy (hlavně top 5).
4. Pořád až po sestavách a zprávách, 15 min před výkopem prvního zápasu. Když nejsou nohy kolem 85 %+, „dnes nesázet“.

## Tiket s kurzem 5+ (23. 12. 2026, NAHRAZENO „Tiket jistot“ od 24. 12.; od 23. 12. 2026, uživatel 22. 12. 23:18, MÁ PŘEDNOST před bodem „Žádné tikety přes víc zápasů“ níže)
Uživatel: „nech všechny pravidla, ale jenom uprav to, že to bude kurz 5+“.
1. Všechno ostatní platí: celá analýza (čísla + %, X, web), oficiální sestavy ze 2 zdrojů, nová kontrola X, každá noha ≥ 80 %, jen trhy Betana, vklad 100 Kč, nic dopředu.
2. Celkový kurz tiketu **aspoň 5**. Jeden zápas na to s nohami ≥ 80 % skoro nikdy nestačí (5 noh ≈ 2–3), proto **smíš do jednoho tiketu spojit buildery z více zápasů** (3–5 noh na zápas, max. 3 zápasy).
3. Tiket pošli 15 min před výkopem **prvního** zápasu v něm. U pozdějších zápasů jen týmové nohy (ne hráči) a napiš „sestavy ještě nejsou venku“. Zápasy se stejným výkopem jsou ideální.
4. Ke každému tiketu napiš: nohy (sázka · kurz · %), celkový kurz, **šanci, že vyjde celý** (součin % nebo `trhy.joint`), Žádná záruka. Když Betano nejde přečíst, napiš, že kurz je odhad.
5. Když nohy ≥ 80 % na kurz 5 nestačí, tiket neposílej: „Dnes nesázet – nohy ≥ 80 % dají jen kurz X“ a vypiš nejlepší nohy.
7. **Jen top 5 lig** (uživatel 23. 12. 18:03: „pojď se soustředit na top 5 lig“): Anglie (Premier League), Španělsko (LaLiga), Německo (Bundesliga), Itálie (Serie A), Francie (Ligue 1). Jiné ligy a poháry do tiketu ne; kontrola od 24. 12. varuje.
6. `bot/kontrola.py` od 23. 12. hlídá: kurz ≥ 5, nohy ≥ 80 %, vklad 100 (víc zápasů v tiketu s polem „wave“ už nevaruje).

## Bet builder na zápas 15 min před výkopem (uživatel 21. 12. 2026 12:06, MÁ PŘEDNOST před vším o tiketech níže)
Uživatel: „Už nikdy mi neposílej tikety, pokud jsi neudělal všechno… sázet po zápasech, bet buildery na určitý zápas 15 minut do výkopu za stovku.“
1. **Nic neposílej dopředu.** Celá analýza předem: čísla a % (tips.json), výtažek z KAŽDÉ analýzy (weby + X novináři/analytici, bod 6), shody = potvrzení, rozpory = noha ven. Ukládej do `data/<den>/rozbor.json` → web **rozbor.html** (analýza ke každému zápasu, klik na zápas vede sem).
2. **15 min před výkopem** (úlohy „Bet builder 15 min před výkopem“, :13/:28/:43/:58): znovu oficiální sestavy (2 zdroje) a znovu X (nové zprávy), pak **1 bet builder na 1 zápas**: 3–5 noh, každá ≥ 80 %, jen trhy Betana, vklad 100 Kč. Žádné tikety přes víc zápasů. Když nejsou 3 nohy ≥ 80 %, napiš „nesázet“.
3. V tikety.json builder = tiket s `"wave": "HH:MM"`, nohy jen z jednoho zápasu (`bot/kontrola.py` hlídá zápasy, počet noh, vklad a nohy < 80 %).
4. Poučení 21. 12. (Trabzonspor): výsledková noha (výhra/neprohra) jen když favoritovi nechybí hlavní střelec a neprohrál 2 poslední zápasy; jinak ji vyhoď, i když model dává 80 %+.
5. **Čtení Betana (poučení 21. 12., Benfica):** u každého trhu klikni na **„ZOBRAZIT VŠE“** – bez toho Betano ukáže jen 3 hranice kolem středu (Benfica jen 6,5–8,5 SnB), celý žebříček je např. karty 1,5–9,5, SnB týmu 1,5–7,5. Bez rozbalení nikdy nepiš „Betano to nenabízí“.
6. **Oficiální sestavy:** Betano záložka „Sestavy“ s nápisem „OZNÁMENÉ SESTAVY“ = zdroj č. 1, druhý zdroj X (klub/novinář, „ilk 11“, „onze“, „alineación confirmada“). Ranní zprávy o absenci vždy přepiš sestavou (21. 12. Salah „chyběl“ ráno, ale hrál).
7. U builderu napiš i **společnou šanci** (všechny nohy naráz): `python3 /mnt/project-files/analyzy/joint.py <repo> <log> "<domácí>" "<hosté>" <klíče>` nebo „Návrh builderu z čísel“ na rozbor.html. Tři nohy po 80–85 % dají jen ~55 %.
8. Hned po zprávě pošli i push notifikaci (uživatel 21. 12.: „pošli push notifikaci“).

## Tikety 3 / 5 / 8 nohou, všechny nohy ≥ 80 % (od 21. 12. 2026, MÁ PŘEDNOST před vším starším o formátu tiketů)
Uživatel 21. 12. (karta): „Kratší tikety 3 / 5 / 8“. Důvod: nohy trefujeme ~92 % (44/48, 13.–20. 12.), tikety shazoval počet noh (15 noh po 90 % ≈ 21 %). Nejlepší nohy do nejkratšího tiketu. Níže platí vše stejně, jen počty jsou 3 / 5 / 8 místo 5 / 10 / 15.

Původně (20. 12.):
Uživatel 20. 12.: „nechci, aby to byla nižší procenta, jen chci, aby tam bylo hodně věcí… u jistoty třeba pět nohou a u rizikovějšího patnáct“ + karta: „Ano, ať je vždy 5 / 10 / 15“.
- **Každá noha ve všech třech tiketech má šanci ≥ 80 %** (po srážkách z poučení). Žádné slabší nohy do většího tiketu (žádné 3+ střely na 64 % apod.). Riziko roste jen počtem noh.
  - 🟢 **Jistotka**: 3 nejjistější nohy.
  - 🟡 **Střední**: 5 noh.
  - 🔴 **Větší**: 8 noh.
- Nejdřív ber nohy, které ještě v žádném tiketu nejsou. Když jich nad 80 % není dost, doplň nejlepšími z předchozích tiketů (uživatel souhlasil, že se pak nohy opakují). Když ani tak nejsou, tiket bude kratší, ale **nikdy nepřidávej nohu pod 80 %**.
- Jen zápasy s výkopem od 16:30 (tikety vycházejí 16:12). Max. 2 nohy z jednoho zápasu v tiketu. Jeden týmový trh (např. karty méně) max. ~40 % tiketu, když jsou k dispozici jiné nohy nad 80 %. Střelce (1+ SnB / 1+ střela hlavních střelců v základu) ber co nejvíc, jsou náš nejlepší trh.
- Kurzy už necílíme (~2 / ~4,5 / ~10 neplatí), vyjdou z počtu noh. Vklad 100 Kč na každý tiket.
- Síto z „Kvalita vnořených tiketů“ níže platí pro všechny nohy. V tikety.json jména `Jistotka`, `Střední`, `Větší`. Bot: `main.separate_tickets` (`SEPARATE_LEGS`, `SEPARATE_LEG_MIN_P = 0.80`).

## Kvalita vnořených tiketů (od 20. 12. 2026, uživatel: „dneska jsou super zápasy, chci fakt dobrý tickety“)
Tikety jsou vnořené (🟢 ⊂ 🟡 ⊂ 🔴), takže **jedna slabá noha shodí dva nebo tři tikety** (19. 12. Guirassy shodil Střední i Větší). Proto před uložením tikety.json projdi každou nohu tímhle sítem:
1. **Do žádného tiketu:** rohy „méně“ (celkem i týmové; 19. 12. Milan 7 rohů, backtest: přeceněné), karty „více“ u favorita (18. 12. Bayern 0), 2+ fauly, žlutá karta hráče, hráč bez potvrzené sestavy v pohárech.
2. **Hráč hostů** (hlavně útočník proti silnému domácímu) jen se šancí ≥ 80 % po srážce −4 b. Jinak ho vynech.
3. **Nejspolehlivější typy** (vyšly 18.–19. 12. skoro vše): týmové „více“ favorita (rohy, SnB), 1+ střela / 1+ SnB hlavního střelce domácích v základu, karty „méně“ v klidném zápase / u dominujícího favorita. Nohy navíc do 🟡 a 🔴 ber napřed z těchto typů.
4. U každé nohy srovnání se soupeřem (2 čísla), jak říká „Formát tiketů: vždy 3“. Zprávy z `data/zpravy/<dnes>.md` (zranění, rotace) zkontroluj u každého hráče.
5. Kurzy cílit pořád ≈2 / ≈4–5 / ≈10+, vklad 100 Kč na každý tiket. Žádná záruka.
Bot to dělá i sám (`main._nested_risky`), ty to ale zkontroluj ručně i u nohou, které přidáváš ty.

## Soubor tikety.json – povinně ke každým tiketům (od 19. 12. 2026)
Kdykoliv pošleš tikety (16:12 úloha i vlákno s uživatelem), ulož je i strojově do `data/<den>/tikety.json` (větev data).
**Nikdy nepřepisuj vsazené tikety:** když `data/<dnes>/tikety.json` už existuje a některý tiket má `"placed": true`, dnešní soubor neměň
(jen doplň zprávu do `log`). Nové tikety pak patří na zítřek (`data/<zítra>/tikety.json`) nebo jen do chatu jako návrh.
Uživatel si tikety často vsadí dopoledne a pošle booking kódy – ty jsou v poli `booking` a skutečný kurz v `odds`.
**Tikety se posílají na web** (uživatel 19. 12.: „chci abys ty tikety posílal na tu web stránku“): hned po uložení
`tikety.json` spusť `tikety.yml` ručně (`gh api -X POST repos/Bena23022008/betting-bot/actions/workflows/tikety.yml/dispatches -f ref=main -f 'inputs[mode]=sestavy' -f 'inputs[day]=<den>'`),
počkej na doběhnutí (~1–2 min) a do chatu pošli hlavně odkaz https://bena23022008.github.io/betting-bot/tikety.html
+ krátký výpis (sázka · kurz · zápas). Návrh na zítřek se na stránce ukáže taky (sekce „Návrh na zítřek“). Discord je vypnutý.
Formát a trhy popisuje `bot/tickets.py`. Na tom stojí čtyři automatiky (workflow `tikety.yml`):
1. **Kontrola sestav** (každých 30 min 14:00–22:30): po oficiální sestavě nahradí hráče, který nehraje, prvním hráčem z `alt`, který hraje; jinak nohu vyřadí. Opravu pošle do Discordu. → **Ke každé hráčské noze dej 1–2 náhrady do `alt`** (stejný zápas, ≥ 80 %, s kurzem).
2. **Hlídání kurzů** (17:20): u rohů/karet/gólů celkem porovná kurz s Betanem; kurz výrazně nahoru = varování do Discordu (trh tipu přestal věřit).
3. **Vyhodnocení a bilance** (22:15, 23:50, 7:10): spočítá nohy z PitchAPI (střely, na bránu, góly, karty – červená = 2, fauly), rohy chybí → `data/<den>/chybi.txt`. Uživatel čísla dopíše → zapiš do `data/<den>/doplneni.json` (`{"rohy": {"Zápas": [domácí, hosté]}, "legs": {"L7": 9}}`) a spusť `tikety.yml` mode=vyhodnoceni. Web: `bilance.html`.
4. **Samoučení**: `data/calib_legs.json` = úspěšnost podle typu sázky. Před stavbou tiketu ji přečti: typ s příznakem „vyhýbat se“ nedávej, šanci nohy vynásob „factor“. Bot to u hráčských tipů dělá sám (`bot/selfcalib.py`).
Každá noha: `match` (plné názvy), `home`, `away`, `league`, `kickoff` (UTC), `market`, `line`, `side`, `odds` (Betano), `p` (naše šance 0–1), `book`, u hráče `player` + `team`, u týmu `team`. Tikety: `name` (Jistotka/Střední/Větší), `legs`, `stake` 100, `placed` (true jen když uživatel řekl, že vsadil).


Skutečné peníze: když uživatel napíše vklad / výplatu / předčasný výběr, zapiš k tiketu `"stake"`, `"placed": true`, a `"payout": <Kč>` (vyplacená výhra) nebo `"cashout": <Kč>` (vybráno předčasně). Bilance pak počítá skutečné částky.

## Ranní zprávy ke tiketům ze 2 zdrojů (od 19. 12. 2026, bod 4)
Ranní úloha (9:47) po obecných zprávách projde `data/<dnes>/tikety.json` (večerní návrh) a u KAŽDÉHO týmu a hráče z tiketu:
- zranění, karty (tresty), nemoc, rotace před pohárem → potvrď ve 2 nezávislých zdrojích (oficiální web klubu / tisková konference trenéra + jeden ze: Sky/Kicker/Gazzetta/Marca/AS/Sportschau/squawka/fantacalcio). Squawka sama nestačí.
- Do `data/zpravy/<den>.md` přidej sekci „Ke tiketům“: u každé nohy ✅ potvrzeno 2× / ⚠️ jen 1 zdroj / ❌ nehraje. Pokud ❌, navrhni náhradu z `alt` a uprav `tikety.json` (tikety se zatím nevsadily).
- Zprávy jen čteš (žádné hromadné stahování webů), max. pár stránek na zápas.

## Nové údaje v eval.yml players= (od 19. 12. 2026, body 3 a 7)
- „podle soupeře“: úspěšnost hráče proti silné / střední / slabé obraně (třetiny podle střel na bránu, které tým dovolí). Proti silné obraně ber číslo z řádku „silná obrana“, ne sezónní průměr.
- „rotace“: kolikrát hrál v základu po ≤ 3 dnech odpočinku. Když má tým zápas po poháru/Evropě a hráč po krátkém odpočinku často nehraje, hráčskou nohu nedávej před oficiální sestavou.
- Rozhodčí (bod 2): zpětný test (PR #4) ukázal, že průměr karet rozhodčího k přesnosti nic nepřidal → nepoužívat jako důvod nohy, jen jako poznámku.

## Živě, kurzy, týden (od 19. 12. 2026, body 1, 5, 6, 8, 10)
- `tikety.yml` každých 5 min během zápasů posílá do Discordu ✅/❌ nohy a 💸 tip na cash-out (poslední noha po 70. min).
- Hlídání kurzů v 17:20 navíc srovná Betano s Fortunou (jen polská Fortuna z OddsPapi; Tipsport není) a napíše 💡, když je jinde kurz o 4 %+ lepší.
- Neděle 21:40: týdenní report + rozpočet (`data/rozpocet.json`, upozornění při prohře 30 % / 50 % měsíčního rozpočtu).

## Discord vypnutý, vše na webu (od 19. 12. 2026, uživatel: „místo Discordu web, vypni ho klidně“)
- `config.DISCORD_ENABLED = False`: nic se do Discordu neposílá (ani send.yml, ani automatiky). Tikety, zprávy o sestavách/kurzech a živý stav jsou na https://bena23022008.github.io/betting-bot/tikety.html, bilance na bilance.html.
- Tikety uživateli dál piš i do vlákna v projektu a odkaz na tikety.html přidej.
- Vsazené tikety (`placed: true`) automatika sestav nemění, jen upozorní.

## Hodiny pro tikety – náhrada za nespolehlivý cron (od 19. 12. 2026)
GitHub 19. 12. plánované běhy (cron) vůbec nespouštěl. Proto „hodiny“: jeden job (`eval.yml` vstup `hodiny`, skript `bot/clock.py`)
běží ~5,8 h a sám spouští `tikety.yml` (živě po 5 min během zápasů z tiketů, sestavy po 30 min, kurzy 17:20, vyhodnocení 22:15 a 23:50).
- **Ranní úloha (9:47)** na konci spustí: `gh api -X POST repos/Bena23022008/betting-bot/actions/workflows/eval.yml/dispatches -f ref=main -f 'inputs[hodiny]=5.8'` (pokryje ~10–16 h).
- **Úloha s tikety (16:12)** po uložení tiketů spustí totéž znovu (pokryje ~16–22 h).
- **Večerní úloha (22:27)** spustí `hodiny=2` (vyhodnocení 23:50).
- Když tips.yml ve 12:00 neproběhl (žádný běh „Krok 1“ s dnešním datem), spusť ho ručně: `-f 'inputs[day]=today'` na `tips.yml`.


## Kontrola tiketů před zveřejněním (od 19. 12. 2026)
Po každém zápisu `data/<den>/tikety.json` spusť `python -m bot.kontrola data/<den>/tikety.json`.
Každý řádek ❌ oprav dřív, než tiket pošleš na web (chybějící noha, „více i méně“ na totéž, výsledek nesedí se skutečností, chybí hráč/tým/čas).
⚠️ jsou jen upozornění (např. hranice není „,5“, kurz × šance < 0,85) – posuď je a případně nohu vyměň.
Testy celého webu: `python -m unittest discover -s tests -t .` (běží i automaticky u každého PR).

## Rohy automaticky (od 19. 12. 2026)
Vyhodnocení (tikety.yml, režim vyhodnoceni) si rohy stáhne samo z API-Football (`bot/af_rohy.py`, dnes + včera) a zapíše je do `data/<den>/doplneni.json`.
Uživatele se na rohy ptej jen tehdy, když po vyhodnocení zůstanou v `chybi.txt` (zápas API-Football nemá nebo ještě neskončil). Ruční čísla od uživatele mají vždy přednost.

## Jen trhy, které Betano nabízí (od 20. 12. 2026)

- Betano **nenabízí „1+ střela“ hráče** (20. 12. Fernandes, Madueke, Asllani, Hložek). Na tiket dávej jen trhy, které jsou v nabídce: 2+ / 3+ střely, 1+ / 2+ střely na bránu, gól.
- Hráčskou sázku bez kurzu z Betana (book „odhad“) před odesláním ověř přímo na stránce zápasu. Když trh není, nohu vyhoď; když nic ≥ 80 % nezbude, napiš „nesázet“.
- `bot/kontrola.py` na obojí upozorní.
- Hráčské tipy nad 80 % už bot vytváří (dolní hranice odhadu kurzu je 1,01 místo 1,30). Proto ve vlnách hledej střelce i v tipech bota.

## Než napíšeš „nemám data“ (uživatel 20. 12. 2026)
Uživateli nikdy nepiš, že informace chybí, dokud nezkusíš všechno tohle:
1. Živý stav zápasů z tiketů (skóre, minuta, rohy, karty): větev `data`, `data/<den>/tikety.json` → `live_matches`. Čerstvě: spusť `tikety.yml` s `mode=live` a počkej minutu.
2. Ostatní zápasy s tipy: `data/<den>/live_vse.json`.
3. Odehrané zápasy (střely, SnB, fauly, karty hráčů): `eval.yml` s `day=YYYY-MM-DD` a čti log.
4. Vyhodnocení tiketů: `tikety.yml` s `mode=vyhodnoceni`.
5. Web, jednotlivé stránky: vyhledat a otevřít stránku zápasu (theScore, Yahoo). Zkontroluj datum zápasu.
6. Kurzy Betano: vestavěný prohlížeč na stránce zápasu betano.cz (jen číst).
Až když selže všechno, napiš, co jsi zkusil. Divná čísla (např. 14 karet) si ověř ve druhém zdroji.

## NHL na Betanu (od 20. 12. 2026, zpětný test týmů)
- Betano nabízí u NHL: střely na bránu týmu a zápasu („X+“, 4 čáry), počet dvouminutových trestů týmu a zápasu („X+“, jen více), hráče (střely na bránu, body, asistence, gól). Méně než u týmových trhů není.
- Čáry jsou kolem průměru. Přes 80 % vychází hlavně „tým 2+ trestů“ (kurz 1,15–1,25). Zápas 5+ trestů ~75–78 %.
- Hráčské čáry (např. 2,5+ / 3,5+ střel) jsou ~50 %: do jistých tiketů NE, jen jako value singly, když p × kurz > 1,03.
- Kanadský bod: model přestřeluje o 4–5 pb. Gól hráče jen value (kurz 2,5+). Moneyline a góly zápasu nehrát.
- Kandidáti jsou v `data/<den>/hokej.json` → `candidates` (druh „Tresty“, „Střely“). Kurz vždy přečti na Betanu.
- Poučení 20. 12.: tiket 4× „tým 2+ trestů“ vyšel 3/4 (Colorado 0 trestů v prodloužení). 4 nohy po ~88 % = jen ~60 %. Max. 3 trestové nohy na tiket; nejvíc věř týmům s vysokým průměrem trestů (tabulka `data/backtest/nhl_tymy.json`), ne disciplinovaným (Colorado).

## Rozbory zápasů z webu (uživatel 21. 12. 2026)
Před každým tiketem přečti u každého zápasu ručně (jednotlivé stránky, žádné hromadné stahování) aspoň 2–3 z těchto zdrojů:
1. **Sports Mole** (sportsmole.co.uk, „… prediction, team news, lineups“): předpokládané sestavy, zranění, tresty.
2. **Livesport / Flashscore**: předpokládané a oficiální sestavy, chybějící hráči.
3. **Sports Illustrated** (si.com/soccer, „… preview, predictions, lineups“): rozbor a sestavy u velkých zápasů.
4. **Oficiální weby klubů a lig** (např. laliga.com, „match pack“ klubu): oficiální zprávy o zraněných.
5. **FotMob** (stránka zápasu): sestavy, hodnocení hráčů, zranění.
Tipařské weby (docsports, betclan apod.) ber jen jako názor, nikdy jako fakt. Squawka se u absencí mýlila (14. 12.).
Zranění nebo absence platí až po potvrzení ve 2 zdrojích. Co jsi z rozborů vzal, napiš 1 řádkem k noze („proč“).
6. **X (Twitter), vyhledávání podle klubu** (uživatel 21. 12.): před každým zápasem ve vestavěném prohlížeči (uživatel je tam přihlášený) zadej do vyhledávání X název klubu, případně „<klub> lineup“ / „<klub> injury“, karta Nejnovější. Přečti jen první desítky příspěvků, ručně, jedno hledání na tým. Hledej: oficiální sestavy, zranění, nemoci, rotaci a novinky od trenéra. Příspěvek z X je jen tip: platí, až když ho potvrdí oficiální klubový účet nebo jiný zdroj z tohoto seznamu. Když prohlížeč není dostupný, napiš to a pokračuj ostatními zdroji.
   Hlavně ale hledej i **rozbory a tipy známých lidí** (uživatel 21. 12.): „<domácí> <hosté> prediction“, „<klub> tip“, „<domácí> vs <hosté>“, karta **Top** (populární příspěvky účtů s hodně sledujícími). Zapiš si, co tvrdí (např. „Betis je dnes v krizi, hraje bez 5 hráčů“) a proč. Jejich názor porovnej s našimi čísly: když souhlasí, je to plus; když říkají opak, napiš to uživateli i s jejich důvodem a rozhodni podle čísel. Názor sám o sobě nikdy nezvyšuje šanci nad naše statistiky.
   **Novináři a analytici** (uživatel 21. 12.: chce články a rozbory od novinářů a expertů, ne tipaře se záznamem tipů). Před zápasem hledej na X `from:<účet> <klub>` u účtů pro danou ligu (karta Nejnovější), čti jejich postřehy a odkazy na články:
   - Anglie: @David_Ornstein, @Matt_Law_DT, @sistoney67, @SamLee (City), @lauriewhitwell (United), @_pauljoyce (Liverpool), @charles_watts (Arsenal), @JackPittBrooke (Spurs), @AdamCrafton_, @RorySmith, @oilysailor
   - Zranění a sestavy Anglie: @BenDinnery, @PremierInjuries, @FFScout
   - Španělsko: @sidlowe, @GuillemBalague, @BumperGraham, @relevo
   - Itálie: @JamesHorncastle, @NickyBandini, @footballitalia, @DiMarzio, @Marcotti
   - Německo: @honigstein, @Plettigoal, @iMiaSanMia (Bayern), @Bundesliga_EN
   - Francie: @LaurensJulien, @GFFN, @LEquipe
   - Taktika a data: @Zonal_Marking, @jonawils, @MC_of_A, @Caley_graphics, @11tegen11, @OptaAnalyst, @OptaJoe, @StatsBomb, @TifoFootball_
   - Obecně: @TheAthleticFC, @SportsMole, @FabrizioRomano (jen přestupy a novinky z klubů)
   Platí stejné pravidlo: zpráva o zranění nebo sestavě platí po potvrzení druhým zdrojem, rozbor je názor a šanci nad naše čísla nezvyšuje.

## Tenis nanečisto (od 24. 12. 2026)

Uživatel 24. 12.: „sám se nauč sázet na tenis, najdi nejlepší strategii, a za 2 týdny chci vidět výsledky“ + „najdi 80% úspěšnost v sázení, je jedno, jestli tiket o 5 nohou nebo 10“. Bez peněz, fotbalu se netýká.

- Workflow `tenis.yml` (denně v 17:07 v Praze spustí úloha Claude, záloha 18:10): přepočítá odhady, vybere tikety na příštích 26 h s kurzy Betana a vyhodnotí hotové. Výsledky: větev data, `data/tenis/<den>.json`, `data/tenis/bilance.md`, zpětný test `data/backtest/backtest_tenis.md`.
- Hotový denní výběr se zpětně nemění. Strategii neměň podle pár dní výsledků, jen podle zpětného testu (výběr 2021–2024, ověření 2025+).
- Chybějící výsledky (seznam na konci bilance.md) ověř na webu a doplň do `data/tenis/vysledky.json`: `[{"w": "vítěz", "l": "poražený", "score": "6-4 6-3", "date": "2027-01-02"}]`; skóre z pohledu vítěze, skreč = „RET“ na konci (sázka se počítá jako vrácená). Zdroj výsledků se jinak obnovuje jen v pondělí.
- Když OddsPapi hlásí vyčerpaný limit (250 dotazů měsíčně, sdílený s fotbalem), opiš kurzy ze stránek zápasů na Betanu (jen číst, `?bt=8`, rozbalit Gamy, Handicap, Vyhraje set, vyhrané gamy, tiebreaky, sety a „ZOBRAZIT VŠE“) do `data/tenis/kurzy-<den>.txt` (formát v `tenis_tipy.parse_betano`) PŘED spuštěním workflow. Dotazy navíc ani nový účet nikdy.
- Zjištění 24. 12.: odhady sedí (sázky 80–95 % vychází v ověření podle odhadu). Tiket s úspěšností 80 % jde složit (4 nejjistější sázky na gemy: 83 %), ale musel by mít kurz aspoň 1,20. Betano za jisté sázky platí asi o 6–7 % méně, než odpovídá jejich šanci, a s každou další nohou se ztráta násobí. Proto radši méně noh.
- Úspěšnost vždy uváděj spolu se ziskem. O sázení za peníze rozhoduje uživatel.

## Hokej – předpovědi jako u fotbalu (od 2. 1. 2027, uživatel: „rozjet hokej podobným stylem jak fotbal“, „i U20 hokej“)
- NAHRAZUJE starší sekce „NHL value tipy“ a „NHL na Betanu“. Žádné tikety, žádné sázení. **Uživatel 2. 1.: nechce rozbory, jen JISTOTY jako u fotbalu** = naše ≥ 80 % a skutečný kurz ≥ 1,20. V chatu i na webu jen ty a jak vyšly; ostatní předpovědi zůstávají jen v datech.
- NHL: `bot/nhl_model.py` (týmy: góly, střely na bránu, tresty; hráči: střely, body, góly, asistence; data MoneyPuck.com, vždy uvést). MS U20: `bot/u20_model.py` z výsledků a střel turnajů, méně přesné.
- Běh: workflow `hockey.yml` (inputs co=den, den=<americký den>, u20="FIN:SUI@2027-01-02T18:00Z,…", případně zapasy= stejně pro NHL). Výstup na větvi data: `data/hokej/<den>.json`, `.md`, `bilance.md`. Web: část „🏒 Hokej“ na `jistoty.html` (`web_jistoty`), nasadí ji tikety.yml mode=rozbor. Živý stav volitelně `data/<den>/hokej_live.json` ve stejném tvaru jako jistoty_live.json.
- Předpověď se přepočítá z čerstvých dat do začátku zápasu, potom se už nemění. Den = americký den (zápas ve 2:30 v Praze patří k předchozímu dni).
- Ručně se na větvi data doplňuje jen `data/hokej/u20_vysledky.json` (výsledky a střely U20) a `data/hokej/prodlouzeni.json` ({"den|FLA|MTL": true/false} = padl gól v prodloužení?), když bilance hlásí „padl gól v prodloužení?“.
- Brankáři (NHL): před zápasem zjistit, kdo chytá (Daily Faceoff nebo web klubu, 2 zdroje), a uložit na větev data `data/hokej/brankari-<den>.json` = {"FLA": "Jméno Příjmení", …} jen pro potvrzené, pak spustit hockey.yml. Model podle toho upraví góly soupeře i body hráčů; bez jména počítá s obvyklým brankářem. Ve zpětném testu to pomohlo nejvíc ze všech pokusů.
- Pokusy s modelem: hockey.yml co=pokusy (výběr na starších sezónách), co=pokusy den=porovnej (dřív proti teď na všech trzích) → `data/backtest/uceni_nhl.md`. Nechat jen to, co pomůže na starších sezónách i na aktuální.
- Kurzy: přečíst na Betanu a uložit `data/hokej/kurzy-<den>.json` (formát v hlavičce bot/nhl_predikce.py, góly umí rozebrat `betano_goly`), pak spustit hockey.yml, který je k předpovědím přidá. Jistota = naše ≥ 80 % a skutečný kurz ≥ 1,20. Kurz nikdy nemění naše číslo. Góly na Betanu: „(zákl. hrací doba)“ = prodl false, bez toho = prodl true; „Vítěz“ = i s prodloužením.
- Nastavení modelu měnit jen po `co=uc` / `co=test` (výběr na starších sezónách, test na aktuální).
