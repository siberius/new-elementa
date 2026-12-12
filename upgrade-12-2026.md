# New Elementa | Zadání pro postupné přepracování

**Výchozí stav:** webová verze v70, 12. prosince 2026. **První vydání upgradu:** opravená data, srozumitelné projekce a spolehlivý provoz na školním zařízení. Nové laboratoře přidávej až na ověřený základ. Podkladem je [Audit a Rozvoj New Elementa](<Audit a Rozvoj New Elementa.pdf>), zejména oddíly 1–6. Níže jsou rozhodnutí pro tuto aplikaci. Čísla výkonu a četnosti převzatá z auditu musí před použitím potvrdit měření nebo kontrola dat.

## Proč ponechat kolmé bloky

**Kolmé uspořádání dává smysl jako prostorová mapa periodické soustavy.** Žák může sledovat periodu podle barvy a přitom z natočení pásu rozlišit oblast s/p, d nebo f. Společný střed umožňuje mapu otáčet jako jeden celek. Pravý úhel je autorská grafická konvence. Chemie prvku z něj nevyplývá a skutečné orbitaly mají vlastní prostorové rozložení. Právě toto rozlišení patří do vysvětlení modelu.

Zachovej společný střed, tři vzájemně kolmé roviny v základní poloze, současné přiřazení bloků, pořadí sedmi period i možnost roviny pro výuku rozložit a zase složit. Kružnice v rovině f je přípustná. Přesnější legendu vytvoř názvem „pásy ve třech kolmých rovinách“. Návrh auditu na řešení kolizí se týká obrysu pásů a jejich obsahu. Otáčení rovin vůči sobě ani výměna výchozí projekce za jinou nejsou součástí opravy.

## Jak má programátor postupovat

1. Vezmi jeden očíslovaný krok. Vyhledej funkci nebo HTML ID uvedené v kroku. Čísla řádků se po editaci mění. Vložená knihovna Three.js a aplikační kód jsou ve stejném souboru, upravuj aplikační část.
2. Zachyť výchozí případ v češtině i angličtině. Ulož vstup, očekávaný výsledek a skutečný výsledek do místního protokolu v `testing/`. Pokud již aplikace podmínku splňuje, zaznamenej výsledek a pokračuj.
3. Proveď nejmenší úplnou opravu a ověř níže uvedenou podmínku dokončení. V případě neúspěchu se vrať k reprodukci daného kroku. Další funkce stavěj až na výsledku, který prošel.
4. Výstupem pro školu zůstává samostatný `index.html` s vloženou knihovnou i daty. Instalovaná webová aplikace navíc používá `sw.js`, manifest, ikony a stránku soukromí. TypeScript a Vite uvedené v auditu ponech jako samostatnou budoucí variantu. Migrace má smysl teprve s automatickým porovnáním obou výstupů, včetně otevření HTML z disku bez sítě.
5. **Kurikulární soulad patří do přípravy výuky.** V interním podkladu pro každou misi uveď očekávaný výsledek učení, činnost žáka a pozorovatelný doklad porozumění. V aplikaci ukaž otázku, pomůcku a zpětnou vazbu. Označení RVP ani jeho rozepsaný název neuváděj v žádném jazyce v rozhraní, nápovědě, režimu učitele ani v exportu pro žáka. Při kontrole projdi viditelný text i přístupné názvy.

## A. Opravit vědecká data a jejich zobrazení

**A1. Zjistit všechny spotřebitele údajů.** Přečti JSON ve skriptu `#data`. Najdi každé použití `atomic_mass`, `electron_configuration_semantic`, `shells`, `melt`, `boil`, `density` a `category`. Tabulka musí zahrnout hlavní detail `Bi()`, nouzový detail `buildFallbackTable()`, kartu dne `renderEotd()` a výukové texty. Založ místní ověřovací sadu s He, Pb, Tc, La, Lu, Ds, Rg, Nh, Hs, Cn, Hg a Og. Ověř přesně 118 různých protonových čísel 1 až 118.

**A2. Hmotnosti.** V aktuálním JSON jsou například He `4.0026022` a Pb `207.21`. Ověř každý řádek proti konkrétnímu vydání tabulky CIAAW. Poslední číslici nikdy hromadně neodřezávej. Ulož samostatný typ záznamu: bodová standardní relativní atomová hmotnost s nejistotou, interval s dolní a horní mezí, nebo nukleonové číslo vybraného izotopu dle citované tabulky. Zápis hodnot a nejistot uchovej jako desetinný text včetně významných nul. Ke každému záznamu přiřaď vydání a zdroj. Jeden společný formátovač použij ve všech místech z A1. **Hotovo:** He ukáže hodnotu a její nejistotu odděleně, Pb obě meze, Og zápis [A] s vysvětlením. Standardní relativní hmotnost a nukleonové číslo jsou bez jednotky. Počet neutronů lze počítat teprve po výběru konkrétního izotopu.

**A3. Konfigurace a slupky.** U La je v datech přímo řetězec `[Xe] 5d16s2`. Oprav zdrojový zápis a uprav formátovač `_x()`, aby vykresloval jednotlivé ověřené tokeny. Pro La má být výsledkem [Xe] 5d¹ 6s². Ověř kapacity s/p/d/f jako 2/6/10/14. Pro kontrolu slupek rozviň jádro vzácného plynu a sečti obsazení podle hlavního kvantového čísla. U Ds a Rg porovnej zvolenou odbornou předpověď s grafem slupek, označ ji jako předpověď a uveď zdroj. **Hotovo:** u každého neutrálního atomu s úplnými daty souhlasí součet se Z i rozdělení po jednotlivých slupkách. Samotný součet chybu Ds/Rg neodhalí.

**A4. Skupiny, kategorie a odkazy.** Ponech konvenci skupiny 3 Sc–Y–Lu–Lr. Sjednoť hlavní model, `TeGrid()` a nouzovou 2D tabulku. Řady f obsahují La–Yb a Ac–No, každá po 14 prvcích. Odděl chemickou rodinu od popisu fyzikálních vlastností. F a Cl mohou mít rodinu halogenů, u At a Ts ukaž míru jistoty samostatně. U Nh ověř skupinu 13 a blok p, reviduj současný štítek „probably transition metal“. Pro Hg, Nh a Mc používej ověřené odkazy na prvek. **Hotovo:** každý prvek má v každé aktivní mapě právě jednu volitelnou pozici, Lu/Lr otevřou správný detail, odkaz pro Hg vede na chemický prvek.

**A5. Fyzikální veličiny.** Pro přechod fáze ukládej druh přechodu, teplotu v K, tlak, stav poznání a zdroj. Pro hustotu také jednotku, fázi a podmínky měření. Hodnota bez doložených podmínek se nesmí automaticky stát bodem tání při atmosférickém tlaku. Prověř zejména He, C, As, Hs (nyní 126 K) a Cn (nyní 3570 K pro var). Do uzavření odborné kontroly zobraz „údaj neověřen“. Doplnění oxidačních čísel, ionizačních energií, afinity, poloměrů, alotropů a charakteru oxidů rozděl po veličinách. U poloměru vždy pojmenuj definici. **Hotovo:** chybějící údaj zůstává odlišitelný od nuly, predikce od měření a sublimace od varu. Totéž platí v EN a bez WebGL.

**A6. Mise a výročí.** Reviduj 16 původních misí v `TeMissions`. U F rozliš barvu F₂, elektronegativitu a elektronovou afinitu. U Cr a Cu vysvětli rozdíl mezi orbitalem a podslupkou. U Cs upřesni definici poloměru. Směrové nápovědy nahraď označením periody a bloku, které žák pozná i po otočení kamery. Kalendář kontroluj po měsících. Začni hesly 27. 4., 28. 7., 10. 9. a 17., 19., 20. 12. Porovnej `vyroci.json` s vloženým `#vyroci`, odliš doložené redakční opravy od přilepených čísel poznámek. Zachovej správné indexy, izotopová čísla a odborné názvy. **Hotovo:** oba zdroje poskytují stejná schválená hesla, všech 366 dat má smysluplný český i anglický text. Na 12. 12. se po výběru otevře Cf. Zachovej existující pravidla šesti výročních upozornění.

Pro opravy hodnot vycházej z primárního zdroje konkrétní veličiny. Položka „unknown_url“ v bibliografii auditu nestačí. Při neshodě zapiš varianty do pracovního protokolu a odlož jen sporný údaj. [CIAAW](https://ciaaw.org/atomic-weights.htm) · [NIST Atomic Spectra Database](https://www.nist.gov/pml/atomic-spectra-database)

## B. Geometrie, ovládání a výkon

| Krok | Implementace | Podmínka dokončení |
|---|---|---|
| B1. Test kolmých rovin | Před úpravou ulož normály odvozené z transformací `Ls` a referenční středy sektorů z `Yc()` a `ux()`. Měř v modelových souřadnicích ve složené poloze. | Absolutní skalární součin každé dvojice jednotkových normál je pod 0,000001. Společný střed, přiřazení s/p, d, f i pořadí period zůstávají zachovány. |
| B2. Čitelné hranice | Na společné ose porovnej vnější okraj d-pásu periody p s vnitřním okrajem s/p pásu p+1 pro p = 4, 5, 6. Započti protažení i tloušťku geometrie. Uprav nejprve šířku pásu. Pro H a He odvoď středy ze stejných skupinových směrů jako pro Li a Ne. | Na všech třech hranicích zůstane kladná mezera. Polopřímky H/Li a He/Ne souhlasí. Kliknutí do středu každé dlaždice vrací původní Z. Průsečnice samotných rovin jsou záměrné. |
| B3. Koule | Ponech jediný povrch se sedmi rovnoběžkami period. V `calcSphereCoords()` použij společnou mřížku 32 úhlových pozic. Skupiny 1 a 2 obsadí pozice 0 a 1, řada f pozice 2 až 15 a skupiny 3 až 18 pozice 16 až 31. Prázdné pozice v kratších periodách zachovej. Uprav legendu i popis kamery. | Fe a Os mají stejný azimut, stejně Sc a Lu. U pólů zkontroluj výběr sousedních prvků na šířce 390 px. Překryté vedlejší popisky skryj před popiskem vybraného prvku. |
| B4. Tabulka | Doplň chybějící `tableSearchInput` a `tableSearchClear` do `#tableNav`. Ve `setupTableControls()` ponech jedinou obsluhu události input, Enter vybere první shodu, Escape vyčistí dotaz. Sjednoť stav ikony, titulek a přístupný název u `#btnTableTilt`. Při vysunutí vrstev ukaž, kam patří oddělené řady f v periodách 6 a 7. | Hledání Fe, železo, iron a 26 vybere Z=26. Vyčištění obnoví původní zvýraznění. Hlavní hledání v menu, návrat z detailu a filtr period dál fungují. |
| B5. Životnost GPU objektů | Sleduj vytváření v `cl()` a uvolnění v `fx()`. Ten již některé materiály i textury uvolňuje. U každého zbývajícího objektu urči vlastníka. Pro pohyb posuvníku měň transformaci existující skupiny všude, kde se topologie nemění. Sdílenou geometrii uvolni až při zániku posledního uživatele. | Ve stejném zařízení a pohledu zaznamenej počty geometrií, textur a vlastních živých materiálů po zahřátí a po 10 a 100 cyklech posuvníku tam a zpět. Po ustálení se vracejí na výchozí úroveň. |
| B6. Plynulost | Změř klid, rotaci a změnu projekce se všemi periodami. Zapiš rozlišení, DPR, zařízení, draw calls a medián i 95. percentil délky snímku. Po jednom porovnej levnější materiál bez transmission, sdílené popisky a dávkové vykreslování opakovaných objektů. Při instancování udrž mapu instance → Z pro výběr. | Stejný scénář je po změně měřitelně rychlejší na referenčním telefonu, výběr 118 prvků souhlasí. Renderování v klidu může usnout, při gestu, doběhu kamery, animaci, změně rozměrů či dat se znovu probudí. Odhady 826 volání a 290 MB z PDF nejsou výsledek tohoto měření. |
| B7. Jazyk a dostupnost | Po obrazovkách nahraď křehké překlady závislé na přesné shodě textu stabilními klíči. Začni `#aboutFold`, `#teachTabs`, porovnáním, filtry a titulky kamer. Oprav zbytkovou volbu „predict“ podle skutečně podporovaných režimů. Pro čtečku oznamuj krátce změnu prvku v samostatném stavovém poli. Při mazání pokroku dej dostupnou volbu zrušit. | Přepnutí CZ → EN → CZ u otevřené mise zachová výběr i pokrok. Klávesnicí lze najít Fe, přečíst detail a vrátit fokus. Jediná změna výběru vyvolá jedno stručné oznámení. |

Před odstraněním skrytého `#flat` ověř volající `TeGrid()`, výukové záložky a nouzový `#webglFallback`. Jde o různé části aplikace. Každé odstranění má vlastní kontrolu spuštění bez WebGL. Grafický materiál, jehož vlastnosti mají nést odborný význam, dostane legendu. Dekorativní lesk nevstupuje do vyhodnocování úloh.


### Ověření implementace B

- **Kolmé bloky.** Model dál používá tři roviny se společným středem. Maximální absolutní skalární součin dvou normál je \(3{,}33	imes10^{-16}\). Přiřazení všech 118 prvků k rovinám a periodám souhlasí s výchozí verzí. V obou směrech společné osy X byly u hranic period 4/5, 5/6 a 6/7 při minimálním rozestupu naměřeny mezery přibližně 0,048, 0,047 a 0,045 jednotky. Kontrola promítla vrcholy u osy včetně zkosených hran. Ověřeno 118 zásahů do vlastního středu dlaždice. H a Li i He a Ne mají společné směry.
- **Koule a tabulka.** Fe a Os, Sc a Lu, La a Ac, Yb a No i He a Og sdílejí očekávaný azimut. V mobilním Chromu šlo jednotlivě klepnout na H i He poblíž pólu. Dotazy `Fe`, `železo`, `iron` a `26` vybraly železo. Escape obnovil zvýraznění, Enter otevřel detail a zavření vrátilo fokus do vyhledávání. V perspektivním pohledu spojnice přiřadily řady f k periodám 6 a 7 a reagovaly na filtr period.
- **Ovládání a jazyky.** Jedním prstem lze otáčet, roztažením dvou přibližovat a tahem dvěma posouvat model. Tažení ani gesto více prsty neotevírá detail. Výšku detailu lze měnit za madlo, jeho obsah lze samostatně rolovat. Přepnutí CZ → EN → CZ v otevřené misi zachovalo odpověď, vysvětlení i pokrok. Zrušení potvrzovacího dialogu zachovalo data. V Chrome prošel také test hlavního vyhledávání a návratu fokusu a všech 732 kombinací jazyka a dne v kalendáři.
- **Životnost objektů.** Posuvník mění transformace stávajících pásů, hran a kotev. Po zahřátí, po 10 a po 100 cyklech obsahovala základní scéna 238 geometrií načtených do GPU, 118 textur a 725 materiálů ve scéně. Identifikátory pásů a jejich materiálů zůstaly stejné. Vlastní geometrie a materiály zanikajících dlaždic se při změně barev uvolní. Sdílené geometrie, sférické vodicí prvky a spojnice vztahů patří celé scéně.

#### Měření plynulosti

Chrome 158, AMD Radeon 680M, 390 × 650 px, DPR 1, všechny periody, popisky zapnuté, samovolná rotace vypnutá. Tři série po 60 snímcích pro každou situaci. Tabulka uvádí prostřední hodnotu ze tří sérií a nejvyšší naměřené p95. U klidové scény se měří interval časovače prohlížeče, který ověřuje, že kreslení skutečně ustalo.

| Scénář | Původní stav, medián / nejhorší p95 | Po úpravě, medián / nejhorší p95 | Volání vykreslení na snímek před úpravou → po úpravě |
|---|---:|---:|---:|
| Klid | 40,0 / 55,7 ms | 16,7 / 17,0 ms | 826 → 0 |
| Otáčení | 40,7 / 51,5 ms | 17,0 / 22,4 ms | 826 → 590 |
| Přechod z elips do koule | 16,5 / 20,4 ms | 16,6 / 18,4 ms | 163 → 170 |

Po dočasném obnovení materiálu s vlastností `transmission` v upravené verzi stoupl při otáčení medián na 27,8 ms a počet volání na 826. Materiál bez `transmission` proto zůstal v aplikaci. Sdílený atlas popisků a dávkové vykreslování dlaždic zůstávají k posouzení podle měření na skutečném telefonu. Testy gest proběhly v mobilní emulaci Chromu a údaje o výkonu pocházejí z počítače.


## C. Rozšíření po stabilizaci

Jedna položka představuje samostatně předveditelný přírůstek. Nejdřív dodělej jeden úplný příklad včetně vysvětlení, CZ/EN a chybějících dat. Teprve potom rozšiřuj datový rozsah.

| Pořadí a předpoklad | První použitelná verze | Co musí dokázat žák nebo učitel |
|---|---|---|
| C1. Proč tento model, po B1–B4 | U přepínače pohledů krátké vysvětlení toho, co kódují úhel, poloha a barva. Při změně pohledu podrž Z a zvýrazněnou skupinu. | Žák sleduje Cl ve třech pohledech a vysvětlí, které vlastnosti Cl zůstaly stejné. |
| C2. Trendy, po A5 | Jedna veličina, nejprve první ionizační energie. Jedna stupnice s jednotkou, výškou i textovou hodnotou. Režim odchylek porovná sousedy téže periody. | Žák předpoví trend, vybere dvojici Be/B a vysvětlí odchylku s pomocí konfigurace. Chybějící hodnota nevytvoří sloupec o výšce nula. |
| C3. Teplota, po A5 | Posuvník 0–6500 K při výslovně uvedeném tlaku. Začni prvky s ověřenými přechody, zvlášť zobraz mez přechodu, sublimaci a nedostatek dat. | Žák porovná Ga a Hg při dvou teplotách. U He nedostane pro běžný tlak automatickou předpověď tuhnutí. |
| C4. Vazby a vznik prvků | Dvě oddělené úlohy. Pro Na/Cl a Cl/Cl vykresli bod ve van Arkelově–Ketelaarově diagramu z průměru a absolutního rozdílu elektronegativit téže škály. Pro kosmický původ zobraz zdrojované procesy s možností více příspěvků k prvku. | Žák vysvětlí přibližný charakter vazby a u jednoho prvku uvede dva možné zdroje jeho jader. |
| C5. Čtyři úrovně misí | Objevitel vybírá podle pozorování, Analytik zdůvodní volbu, Badatel prověří odchylku, nejvyšší úroveň vyžaduje obhajobu modelu na datech. V režimu odpovídání odděl výběr, potvrzení a zpětnou vazbu. Detail s řešením odemkni po potvrzení. | Výběr nesprávného prvku lze před potvrzením změnit. Po potvrzení žák dostane vysvětlení a další pokus. Staré záznamy `elementa.teach.v1` načti bez ztráty splněných úloh. Nové úlohy identifikuj stabilním ID, protože tentýž prvek může řešit více úloh. |
| C6. Pokročilé projekce | Janetovu levokrokovou tabulku nabídni jako volitelnou projekci po C1. Mapu nuklidů implementuj zvlášť s osami N a Z, výběrem konkrétního nuklidu a vazbou na původní detail prvku. | Přepnutí projekce zachová Z. Dva izotopy téhož prvku sdílejí Z a mají různá N. |
| C7. Kvantové laboratoře | Začni jedním vodíkovým orbitalem s popisem hustoty pravděpodobnosti. Pro spektra použij ověřené čáry NIST s jednotkou a ionizačním stupněm. Pro relativistické jevy nabídni pouze zdrojovanou dvojici výpočtů za stejných podmínek. | Žák rozliší orbital od dráhy, emisní čáru od celkové barvy plamene a modelový výpočet od naměřené vlastnosti. |
| C8. Příprava hodiny | Učitel zvolí 5–10 misí, výchozí pohled a skrytí značek. Do odkazu a místně generovaného QR kódu vlož verzi formátu a povolená ID. Projektor zvětší popisky, vypne rotaci a umožní srovnat dva až tři prvky. | Odkaz otevřený v čistém prohlížeči reprodukuje zadání bez účtu. Chybný odkaz vrátí použitelný výchozí pohled. Sdílené zadání neobsahuje jména ani osobní pokrok. |


### Pilot C1–C3 v pracovní kopii

| Krok | Co je v aplikaci | Co prošlo funkční kontrolou |
|---|---|---|
| C1. Čtení modelu | Tlačítko s informacemi vedle přepínače pohledů vysvětluje aktuální geometrii i význam zvolené barvy. Příklad zvýrazní chlor a jeho skupinu. | Po přepnutí Elipsy → Koule → Tabulka zůstalo vybrané Z = 17 a všech šest členů skupiny 17 v konvenci aplikace. Opětovné spuštění příkladu zvýraznění zachovalo. |
| C2. Ionizační energie | Graf s jednotnou stupnicí 0–25 eV. Volitelně zvýrazní pokles proti sousednímu prvku téže periody. Text u Be a B vysvětluje rozdíl mezi podslupkami 2s a 2p. | Be 9,322699 eV, B 8,298019 eV a rozdíl −1,025 eV po zaokrouhlení. Chybějící hodnota u Og má textové vysvětlení a prázdné místo v grafu. |
| C3. Skupenství | Rozsah 0–6500 K při 101 325 Pa. Doložené příklady Ga, Hg, He a grafitu. Samostatné stavy pro přechod nebo rozmezí přechodu a nedostatek podkladů. | Při 293 K je v modelu Ga pevné a Hg kapalná. Při 310 K jsou oba prvky kapalné. Ověřeno tání Ga, var He, rozmezí sublimace grafitu a chování při neplatné teplotě. |

Graf obsahuje 108 hodnot NIST pro neutrální atomy. Odhady a teoretické hodnoty mají označení v detailu grafu. Zbylých deset prvků je v grafu dostupných k výběru a uvádí chybějící hodnotu. [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html)

Teplotní laboratoř zachycuje rovnovážné skupenství v uvedeném tlaku. U rozporu zdrojů pro var gallia a sublimaci grafitu zobrazuje rozpětí. Odkazy u vzorků vedou k hodnotám a fázovému diagramu. [RSC gallium](https://periodic-table.rsc.org/element/31/gallium), [PubChem gallium](https://pubchem.ncbi.nlm.nih.gov/element/31), [RSC mercury](https://periodic-table.rsc.org/element/80/mercury), [PubChem helium](https://pubchem.ncbi.nlm.nih.gov/element/He), [OpenStax fázový diagram uhlíku](https://openstax.org/books/chemistry/pages/10-exercises), [RSC carbon](https://periodic-table.rsc.org/element/6/carbon)

Chrome pokryl češtinu na 390 px, angličtinu na 1200 px, dostupnost hlavičky na 320 px a omezený pohyb. Ověřeno také offline z místního souboru i po obnovení z cache PWA. Regresní kontrola prošla pro náhradní tabulku se 118 prvky, konfigurace, kalendář a šest výročních upozornění se simulovaným příjemcem. Ověření porozumění se žáky zbývá. Další části C7 a C8 mají samostatná zadání.



### C4. Vazby a vznik prvků

- **Vazby.** Trojúhelník vypočítá z Paulingových elektronegativit průměr na vodorovné ose a absolutní rozdíl na svislé. Na–Cl má souřadnice (2,045 a 2,23), Cl–Cl (3,16 a 0). Obě dvojice mají vysvětlení přístupné i jako text. Vrcholy označují krajní typy a model slouží k posouzení převládajícího charakteru vazby. [Aalto University](https://wiki.aalto.fi/spaces/SSC/pages/206570359/Van%2BArkel-Ketelaar%2BTriangles)
- **Vznik prvků.** U helia lze porovnat nukleosyntézu v raném vesmíru s fúzí vodíku ve hvězdách. U železa aplikace odděluje supernovu po kolapsu jádra hmotné hvězdy od supernovy typu Ia a vysvětluje, proč v obou případech může stejný rozpadový řetězec přispět ke vzniku železa-56. [NASA o raném vzniku prvků](https://science.nasa.gov/astrobiology/learning-resources/alp/are-we-really-made-of-star-stuff/), [NASA o hvězdné fúzi](https://science.nasa.gov/universe/stars/), [Rodríguez a kol.](https://arxiv.org/abs/2209.05552), [Keegans a kol.](https://arxiv.org/abs/2306.12885)

V Chromu ověřeno offline v obou jazycích při šířce 390 px, navíc v češtině při 320 px a v angličtině při 1200 px. Kontrola zahrnovala dotyk, klávesnici, vypočtené i vykreslené souřadnice, dvě rozbalitelné cesty u každého prvku, zachování volby při přepnutí laboratoře a návrat fokusu po zavření. Prošly také průchody C1–C3 a kontrola 732 kombinací jazyka a dne. Porozumění žáků zatím nebylo ověřeno ve výuce.



### C5. Čtyři úrovně misí a převod pokroku

- **Objevitel** určí prvek podle pozorované vlastnosti. **Analytik** připojí zdůvodnění z nabídnutých možností. **Badatel** porovná číselné údaje pro Be/B nebo Hg/Ga. **Obhájce modelu** vybere dva doklady, které potvrzují totožnost a periodu chloru při změně pohledu. Všechny úrovně jsou přístupné přímo. [NIST Atomic Spectra Database](https://physics.nist.gov/PhysRefData/ASD/ionEnergy.html), [RSC gallium](https://periodic-table.rsc.org/element/31/gallium), [RSC mercury](https://periodic-table.rsc.org/element/80/mercury)
- **Průchod misí.** Klepnutí na model nebo výběr v seznamu nastaví kandidáta. Před potvrzením lze kandidáta změnit. Po nesprávném pokusu dostane žák vodítko a může opravit výběr nebo zdůvodnění. Po úspěchu se zpřístupní karta hledaného prvku. Dokončení s nápovědou či pomocí po chybě má vlastní označení.
- **Pokrok.** Nová verze ukládá splnění a právě zvolenou misi pod stabilními ID. Migrace mapuje původní čísla na původní úlohy. Záznam o splnění původní úlohy s Hg neoznačí novou badatelskou úlohu se stejným prvkem. Původní záznam zůstává v úložišti pro případ chyby při zápisu. Volba Vymazat pokrok odstraňuje obě verze. Import a export probíhají místně.
- **O programu.** Sekce „Jak se s aplikací učit“ vysvětluje badatelské učení, porovnávání reprezentací a práci s daty, postupné nápovědy a formativní zpětnou vazbu. Každý postup má příklad z aplikace.

V Chromu ověřeny všechny úrovně česky při šířce 390 px a anglicky na desktopu, změna jazyka u rozpracované odpovědi, přímé klepnutí do 3D, potvrzení, další pokus a otevření karty až po úspěchu. Migrace a práce se souborem ověřeny na syntetických datech včetně zrušeného výmazu, neznámého ID a simulované chyby zápisu. Porozumění žáků ve výuce zbývá ověřit.




### C6. Janetova tabulka a mapa nuklidů

V nabídce **Další pohledy** je Janetova tabulka se 118 prvky v osmi řádcích a 32 sloupcích. Zachovává polohy podle levokrokového rozložení včetně He nad Be a Lu/Lr ve sloupci navazujícím na blok d. Volba prvku je dostupná v seznamu, klepnutím na buňku i šipkami v mřížce. [Chemistry International · Janetova tabulka](https://publications.iupac.org/ci/2007/2902/mar07.pdf#page=24), [F. G. Stewart · historie levokrokové tabulky](https://link.springer.com/article/10.1007/s10698-019-09334-7)

Mapa obsahuje 13 nuklidů H, He, C, N a O. Na vodorovné ose je počet neutronů N, na svislé počet protonů Z. Uhlík-12 a uhlík-14 mají oba Z = 6, jejich N je 6 a 8. Při změně pohledu zůstává stejné Z a při návratu k mapě se obnoví naposledy zvolený nuklid daného prvku, pokud se mezitím nezměnil prvek. Oba nuklidy otevírají stejný detail uhlíku. U prvku mimo sadu se zobrazí informace o chybějících datech. [NIST · izotopová data](https://physics.nist.gov/cgi-bin/Compositions/stand_alone.pl)

V Chromu ověřeno offline česky na 320 a 390 px a anglicky na 390 a 1200 px. Prošla kontrola 118 unikátních prvků a vybraných pozic, dotykového posouvání, klávesnice, návratu z mapy a otevření původní karty uhlíku. Oba pohledy se načetly také offline z cache PWA. Výchozím pohledem zůstává dosavadní 3D model.


### C7. Malý panel orbitalů vodíku

Z karty vodíku lze vedle elektronové konfigurace otevřít 2D řez hustotou pravděpodobnosti ve stavech 1s a 2s. Oba řezy mají stejnou prostorovou i nelineární jasovou stupnici. Hustota 1s plynule klesá. U 2s je při poloměru 2 a₀ nulová a za uzlem opět vzroste. Otázka s rozbalitelnou odpovědí vede žáka k porovnání obou řezů. [OpenStax · kvantový model vodíku](https://openstax.org/books/university-physics-volume-3/pages/8-1-the-hydrogen-atom)

Panel přidává přibližně 5,5 kB do samotného HTML. Kreslí se až po otevření, používá Canvas 2D a při práci nevyžaduje síť. V Chromu ověřeno offline česky na 320 a 390 px, anglicky na 390 a 1200 px, dotykem i klávesnicí. Kontrola řezu 2s měřila hodnoty pixelů před radiálním uzlem, v uzlu a za ním. Ověřen je návrat do detailu vodíku a načtení panelu offline z cache PWA.


## Testovací vydání v71

Testovací sestava je určená pro [GitHub Pages](https://siberius.github.io/new-elementa/) na samostatném původu. Obsahuje pracovní verzi po A, B, C1–C6 a malý panel vodíkových orbitalů z C7. Pokrok a offline cache se ukládají odděleně od ostrého školního webu. První otevření proveď s připojením k internetu.

1. Na telefonu otevři železo přes hledání, přepni pohled a zavři detail. U chloru porovnej elipsy, kouli a Janetovu tabulku.
2. V Dalších pohledech porovnej uhlík-12 a uhlík-14. Na kartě vodíku přepni mezi 1s a 2s.
3. Potvrď odpověď v misi, znovu otevři aplikaci offline a zkontroluj uložený pokrok. Testovací upozornění ověř v izolovaném profilu prohlížeče.

Místně prošla aktualizace cache v70 → v71 se zachováním pokroku. Na zveřejněné testovací adrese prošlo první načtení PWA, obnovení offline a výběr uhlíku-14. Pilot se žáky a kompilace balíčku pro Google Play zbývají.

### Produkční vydání v71

Dne 12. prosince 2026 byla stejná verze nasazena na [školní web New Elementa](https://school.vibemaker.cz/new-elementa/). Přenos zahrnul `index.html`, `privacy.html` a `sw.js`. Zpětné stažení přes FTPS potvrdilo shodu všech tří souborů s testovaným kandidátem. Přes produkční HTTPS byly samostatně ověřeny HTML a service worker s cache v71. Místní test nad přesnou produkční verzí v70 potvrdil oznámení o aktualizaci, výměnu cache, zachování uloženého pokroku a offline start v71.


### Opravné vydání v72

V kartě prvku se rozložení rovin na kouli skryje a zůstane akce **Zaostřit na prvek**. Nastavení průsvitnosti pásů patří k elipsám a automatické otáčení je dostupné v elipsách a na kouli. Vstup do koule se řídí skutečnou polohou kamery.

Opravu jsme potvrdili na testovací adrese a 12. prosince 2026 nasadili na [školní web New Elementa](https://school.vibemaker.cz/new-elementa/). Nasazení zahrnulo `index.html` a `sw.js` s cache v72. Místní test nad produkčními soubory v71 ověřil oznámení o aktualizaci, zachování pokroku a offline start.

### Vydání v73

V nabídce **Další pohledy** lze přepnout mezi Janetovou a klasickou tabulkou se stejným vybraným prvkem. Tlačítko **Sdílet prvek** předá přímý odkaz systémové nabídce nebo ho zkopíruje do schránky. Když kopírování selže, aplikace zobrazí odkaz k ručnímu zkopírování. Přímý odkaz otevře kartu také v náhradní tabulce bez WebGL.

Dne 12. prosince 2026 jsme nasadili `index.html` a `sw.js` na [školní web New Elementa](https://school.vibemaker.cz/new-elementa/). Místní test nad produkční v72 potvrdil oznámení o aktualizaci, zachování uloženého pokroku a offline start s cache v73. Na [GitHub Pages](https://siberius.github.io/new-elementa/) jsme ověřili přepínání tabulek v obou jazycích, kopírování a otevření přímého odkazu. Systémovou nabídku sdílení jsme ověřili simulací v Chromu.

## Kontrola před předáním každého vydání

- Otevři kopii samotného `index.html` z disku s vypnutou sítí. Najdi Fe, otevři kartu dne a spusť misi. Samostatně na lokálním HTTP serveru ověř instalovanou PWA po prvním načtení, přechod ze staré cache a opětovné spuštění offline.
- Vypni WebGL. V náhradní tabulce musí být 118 volitelných prvků a správný detail Lu. Při běžném vykreslení zopakuj kontrolu v režimech Elipsy, Koule a Tabulka.
- Na mobilní šířce 390 px a na desktopu ověř hledání, potvrzení Enterem, Zpět, odkaz `#element-26`, přepnutí jazyka a obnovení uloženého pokroku. Při omezení pohybu musí být možné dokončit tutéž úlohu.
- Ověř 29. únor, změnu místního data, odmítnutí oprávnění zvonečku a jediné oznámení po povolení ve vybraný den. Aktualizaci cache proveď až pro společně otestované soubory vydání.
- Do protokolu zapiš verzi, zařízení, prošlé případy a konkrétní neověřené údaje. První předání končí opravami A a B. Pilot C1–C3 vyhodnoť na tom, zda žák dokáže předpověď vysvětlit a ověřit. Další moduly lze zadávat jednotlivě.

## Pracovní zadání pro jednotlivé implementace

**Volba modelu.** Pro vedení celé přestavby doporučuji GPT-6.2 Astra s úrovní uvažování high. Největší riziko je souběh několika správně vypadajících, ale navzájem neslučitelných výsledků. Například karta může ukázat správnou konfiguraci a vedle ní chybný graf slupek. Pro práci s nižšími náklady použij GPT-6.2 Sol na medium po jednom ohraničeném úkolu. První vhodné úlohy jsou oprava La, hledání v liště tabulky a lokalizace jediného panelu. Posouzení rozporných odborných zdrojů, vlastnictví GPU objektů a změnu formátu uložených misí svěř Astře. Jde o doporučení podle povahy projektu, nikoli výsledek měření modelů na tomto repozitáři. [Průvodce výběrem modelu](https://developers.openai.com/api/docs/guides/model-selection)

### První samostatné zadání ke zkopírování

> Oprav pouze zobrazení konfigurace lanthanu v New Elementě. V index.html vyhledej vložený JSON se 118 prvky, položku s number 57 a funkci _x(). Nejprve otevři stávající detail La a zachyť text a obsahy jednotlivých značek sup. Porovnej plnou konfiguraci, zkrácenou konfiguraci a pole shells. Rozděl slepené tokeny v chybném zdrojovém poli. Ověř v běžném detailu, že popisky podslupek jsou 5d a 6s a jejich samostatné exponenty jsou 1 a 2. Ověř také čitelný výpis v nouzové tabulce. Zkontroluj sousední Ba a Ce. Předlož diff a výsledky. Hromadnou migraci ostatních prvků ponech na následující úkol A3.

Tento krok ověří práci modelu na skutečné chybě během jedné malé změny. Teprve po něm zadej validátor všech konfigurací. Při jeho tvorbě rozliš neúplný token, nepovolenou obsazenost a rozpor s grafem. Každé hlášení obsahuje Z a původní hodnotu. Pokud silnější model dostane jen jeden úkol na kontrolu, ať projde právě hlášení, která by vedla ke změně odborného údaje.

### Datový kontrakt a pořadí migrace A1–A5

Pro každý údaj odděl hodnotu, její význam a původ. Následující rozhraní popisuje tvar vloženého JSON. Soubory aplikace mohou zůstat v JavaScriptu.

```ts
type AtomicWeight =
  | { kind: "standard"; value: string; uncertainty: string; sourceId: string }
  | { kind: "interval"; low: string; high: string; sourceId: string }
  | { kind: "isotope"; massNumber: number; sourceId: string }
  | { kind: "unknown" };
```

1. V místním pracovním přehledu eviduj pro každý záznam Z, původní hodnotu, navrženou hodnotu, typ, přesný odkaz na tabulku, vydání a důvod opravy. Klíč sourceId odkazuje na jeden záznam v seznamu zdrojů dostupném offline. Stejnou edici používej konzistentně v celé sadě.
2. Na čtyřech případech předveď formátování. Syntetický vstup standard s value „12.340“ a uncertainty „0.005“ musí v CZ dát „12,340 ± 0,005“. Interval „10.20“ až „10.30“ uchová obě koncové nuly. Typ isotope s číslem 294 dá „[294]“ a vysvětlení nukleonového čísla. Typ unknown dostane lokalizovaný text. První dvě dvojice jsou testovací čísla a do databáze prvků nepatří.
3. Číselný výpočet a zobrazení odděl. Pro kreslení trendu převeď pouze ověřenou číselnou veličinu. Interval zobraz dvěma mezemi nebo jej z bodového grafu vysvětleně vynech. Pole isotope do grafu standardních hmotností nepatří. Prázdný vstup nikdy nekonvertuj přes Number(null).
4. Na místní větvi převeď všechny výpisy vyjmenované v A1. Nouzový režim startuje samostatným skriptem i při selhání hlavního modulu. Sdílený čistý formátovač proto musí být dostupný již před inicializací WebGL. Kontrola proběhne i s vynuceným selháním vytvoření kontextu.
5. Teprve až budou dohledatelné zdroje, vyplň 118 záznamů. Ověř totožnost množiny protonových čísel před a po migraci. Stará pole odstraň až po dohledání všech čtenářů. Neupravená hodnota z původního datasetu se při migraci nesmí samovolně označit jako ověřená.

**Druhý kontrolní případ pro konfigurace:** Ds může mít správný součet 110 elektronů ve dvou vzájemně rozporných reprezentacích. Rozviň [Rn], seskup obsazení podle hlavního kvantového čísla a porovnej výsledný vektor po jednotlivých položkách. Rozdíl v šesté nebo sedmé slupce má vytvořit hlášení i při správném součtu. V detailu použij jednu zdrojovanou variantu pro text i graf. Druhou doloženou variantu lze uvést v odborné poznámce.

### Recept pro geometrii bez změny kolmých bloků

- **Referenční měření.** Ze stejného stavu kamery ulož pohled na složené elipsy a seznam Z, rovina, perioda, začátek sektoru, konec sektoru a střed. U geometrických kontrol použij světové souřadnice před projekcí kamerou. Snímek slouží ke kontrole zakrytí popisků.
- **První perioda.** Yc() pro H/He dnes rozděluje celý kruh na dva sektory. Pouhé dosazení nového středu by odtrhlo popisek od klikatelné plochy. Odvoď začátek, střed i konec ze společných osmi pozic s/p. H obsadí pozici 0 jako Li, He pozici 7 jako Ne. Šest volných pozic zůstane bez dlaždice. Po úpravě otestuj zásah paprskem do obou středů a do mezery.
- **Mezery mezi pásy.** Pro průsečnici dvou rovin promítni hraniční vrcholy obou pásů na stejnou jednotkovou osu. Na každé polose počítej vzdálenost vnitřní hrany vyšší periody od vnější hrany nižší periody. Záporný výsledek dolož konkrétní dvojicí period a vrcholy. Uprav nejprve šířku, přeměř všechny tři dvojice sousedních period a obě poloosy. Konstanty z auditu nekopíruj do testu jako cílové hodnoty.
- **Koule.** Nejdřív otestuj čistý výpočet pozic. V navržené 32sloupcové mřížce jsou La/Ac na pozici 2, Yb/No na 15, Sc/Y/Lu/Lr na 16, Fe/Ru/Os na 21 a vzácné plyny na 31. Při kontrole použij rozdíl úhlů modulo celý obrat. Pak teprve připoj nový výpočet ke kreslení rovnoběžek, poledníků, výběru a animaci kamery.
- **Průchod žáka.** Vyber Os v tabulce, přejdi do koule a do elips, rozlož a slož roviny. Při každém kroku se musí zvýraznit Z=76, odpovídat popisek i detail a zůstat dostupná cesta zpět. Tentýž scénář ověř s vypnutou animací.

### Rozpad výkonové opravy B5–B6

1. Vytvoř měřicí scénář se všemi periodami, stejným DPR a vypnutou samovolnou rotací. Jedním cyklem se rozumí přesun posuvníku z minima na maximum a zpět. Vždy počkej na poslední vykreslení. Zaznamenej počet objektů ve scéně, renderer.info.memory.geometries, textures a počet vlastních vytvořených a uvolněných materiálů. Počítadlo textur samo neprokazuje spotřebu VRAM v MB.
2. Sleduj jeden typ objektu od vytvoření po odstranění. U popisku dx() je samostatný canvas, textura a materiál. U sdílené geometrie zjisti počet uživatelů. Uveď, kdo ji vytvoří a kdo ji uvolní při zrušení celé scény. Samotné odebrání potomka ze scény GPU prostředek neuvolní.
3. První změna má odstranit opakovanou alokaci při pohybu posuvníku. V druhé změně oprav doložené chybějící uvolnění. Třetí změna porovná materiály se stejnou geometrií. Až čtvrtá může spojit dlaždice do dávek. Po každé změně zopakuj scénář z prvního bodu. Uvedením posledního fungujícího kroku lze snadno vrátit například optimalizaci, která poškodí výběr.
4. Výsledky zapisuj pro stejné zařízení třikrát. Porovnej medián a nejhorší naměřenou sérii. Vedle prázdné scény ověř zapnuté popisky a otevřený detail. Při dávkovém vykreslení vyzkoušej první i poslední instanci, odfiltrovanou periodu a návrat po změně jazyka.

### Stavový postup jedné mise a kompatibilita pokroku

Pilot použije existující první úlohu ZŠ s cílem Hg. Zvol stabilní ID, například zs-liquid-metal. V rozhraní se ukazuje lokalizovaný název. Učební cíl je spojit popis skupenství za daných podmínek s konkrétním kovem. Úspěch lze pozorovat ve výběru a v následném vysvětlení.

| Událost v režimu odpovídání | Stav po události | Co ověřit |
|---|---|---|
| Žák klepne na Fe | Kandidát Z=26 | Detail s řešením je zavřený. Počet splněných misí se nemění. |
| Žák před potvrzením vybere Hg | Kandidát Z=80 | První kandidát se nahradí. Přechod mezi pohledy zachová výběr. |
| Žák potvrdí Fe v samostatném pokusu | Zpětná vazba a další pokus | Nápověda popíše rozdíl ve skupenství. Misi lze opakovat. |
| Žák potvrdí Hg | Splněna právě jedna mise | Uloží se stabilní ID a zobrazí se vysvětlení. Opakované potvrzení počet nezvýší. |
| Žák opustí misi bez potvrzení | Běžné prohlížení | Další klepnutí otevře standardní detail prvku. |

Ve v70 volá Bi() zároveň TeNote(), TeHandleElementClick() a otevírání detailu. Odděl „prozkoumáno“ od „odpověď potvrzena“. Stav odpovídání má rozhodovat o chování při výběru dříve, než se otevře detail. Zachovej vyhledávání a běžné kliknutí mimo misi.

Starší TeSaveProgress() zapisuje do solved.zs cílové Z. V migraci proto použij **pevnou mapu původních misí v70**. Pro starý záznam solved.zs = [80] obnov pouze původní misi o rtuti. Nová druhá úloha s cílem Hg zůstane nesplněná. Při načítání nového formátu přeskoč neznámé ID, ostatní úspěchy, jazyk a nastavení zachovej. V nové relaci otevři uložený pokrok dvakrát a porovnej výsledek. V případě selhání zápisu zachovej dosavadní čitelný záznam.

### Zkouška před rozšířením pro celou třídu

Pilot učitelského odkazu může nést například fragment `#lesson=v1&view=sphere&missions=zs-liquid-metal&blind=1`. Tento příklad ověřuje jednu misi při vývoji. Hotové sestavy mají rozsah uvedený v C8. Současný fragment `#element-26` musí dále otevřít železo. Učitel otevře odkaz na čistém zařízení, žák absolvuje první úlohu a po obnovení stránky pokračuje ve své vlastní relaci. Neznámá verze konfigurace nabídne běžný start. QR kód zakóduje přesně tutéž adresu místně a bez údajů o žákovi.

**Předání další směně nebo modelu:** do krátkého zápisu uveď ID dokončeného kroku, změněné funkce, vstupy skutečně spuštěných zkoušek, pozorovaný výsledek a jeden následující krok. Pro první iteraci stačí reprodukce La, opravený detail ve dvou režimech a zpráva o kontrole Ba/Ce. Tím vznikne vzor pro další opravy před plošným zásahem do všech 118 prvků.

### Návrh pro dlouhodobou údržbu zdrojů výročí

- Ke každé historické události vyber doklad, který výslovně potvrzuje datum a popis události. Pro vědecký článek použij DOI, pro dějiny instituce její archiv a pro udělení ceny oficiální databázi pořadatele.
- Pro další čtení o prvku lze nabídnout příslušné heslo v Britannice, na Wikipedii ve zvoleném jazyce nebo v periodické tabulce Royal Society of Chemistry. V rozhraní pojmenuj odkaz podle cíle, například „ECS · První zasedání“ nebo „Britannica · Hliník“. U Wikipedie může interní ověřovací protokol uchovat také trvalý odkaz na konkrétní revizi.
- Spolu s adresou uchovej název dokumentu, instituci nebo autora, rok vydání, DOI či jiný identifikátor, datum věcného ověření a případně číslo stránky. Vložený český a anglický text má dát smysl i bez sítě.
- Před vydáním a při pravidelné redakční kontrole projdi cílové adresy včetně přesměrování. U přesměrování ověř také název a obsah cíle, protože přesun na domovskou stránku může vrátit stav 200. Timeout, zákaz přístupu pro roboty či předplatné vyžadují zvláštní vyhodnocení. Při zániku stránky hledej stejný dokument podle citace a případně připoj veřejnou archivní kopii.
