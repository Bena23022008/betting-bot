# Zadání agentů pro souboj tří cest (uživatel 24. 12. 2026)

Každý agent se spouští nový a dostane jen svoje zadání a podklady. Nesmí vidět čísla modelu, skutečnost ani odhad jiného agenta.
Neposílat mu nic z `ai/souboj/` ani z `ai/odhady/`.

## Společné pro všechny
> Jsi fotbalový analytik. Přečti soubor PODKLADY a odhadni pro každý zápas (Z01, Z02…) průměrný očekávaný počet pro domácí
> a pro hosty. Jde o očekávanou hodnotu s jedním až dvěma desetinnými místy, ne o tip na přesný výsledek. Zvaž útok jednoho proti obraně druhého,
> domácí výhodu, velikost vzorku (málo zápasů = blíž k průměru ligy), minulou sezónu, formu a rozhodčího.
> Uvažuj sám zápas po zápase. Nepiš na odhady skript ani vzorec v kódu a nečti žádný jiný soubor než PODKLADY.
> Zkratky: g góly, s střely, sot střely na branku, c rohy, f fauly, y žluté. Výsledek zapiš jako JSON do souboru VÝSTUP
> ve tvaru {"Z01": {"g": [domácí, hosté], …}, …} se všemi zápasy a vrať jen jednu větu, že je hotovo.

## Cesta 2: jeden agent
Odhaduje všechno: g, s, sot, c, f, y.

## Cesta 3: tým agentů (tři samostatní)
- **góly a střely:** g, s, sot. Hledá, kdo bude mít převahu a jak kvalitní šance.
- **rohy:** c. Hledá tlak do stran, převahu a kolik rohů soupeř dovolí.
- **karty a fauly:** f, y. Hledá tvrdost obou týmů, vyrovnanost zápasu a přísnost rozhodčího.

Dělení podle trhu bylo vybráno proto, že jde vyzkoušet i na starých zápasech a agenti neopakují stejnou práci.

## Dopředu (se zprávami)
Stejná zadání, ale podklady mají jména týmů a agent si smí přečíst zprávy (absence, tresty, trenér, datum každého článku).
Kurzy a tipy ignoruje. Zapisuje se před výkopem.

## Laťka předem (24. 12. 2026)
Vítěz je cesta s nejmenší chybou „Vše dohromady“ ve zpětném testu, když je proti druhé cestě celý 95% interval na jedné straně nuly.
Jinak zůstává model, protože je zdarma a hned. Odhady zapsané před zápasem se uvádějí zvlášť; za týden jich bude málo,
takže samy o vítězi nerozhodnou, jen ukážou, jestli zprávy pomáhají. Dávky se pouští všechny, žádná se nevynechá podle výsledku.
Zadání agentů se během týdne nemění.
