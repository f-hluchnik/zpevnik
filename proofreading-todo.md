# Proofreading of the whole songbook (2 Dec 2026)

The 577 songs that are not in skaut-kravare (those 172 were checked before printing), read
against `master` after PR #178. Every song was read in full; the reading was split among six
helper agents with the same checklist and checked by me: a random sample of the certain errors
was confirmed against the song files, and every quoted "Now" text was matched against the
files by a script (the few that do not match exactly differ only in line breaks or chord macros).

**976 places in 474 songs** — typo: 235 · comma: 453 · consistency: 98 · structure: 35 · chord: 16 · title: 21 · check: 118. Plus **315 footnote candidates** (and 26 more in the skaut-kravare songs, section B)
and a fact-check of the 104 existing footnotes (section A).

**Kinds:** `typo` a certain error · `comma` punctuation · `consistency` the same thing written
differently within a song · `structure` numbering, cues, written-out repeats · `chord` ·
`title` · `check` suspicious, to compare with a recording (not a certain error).

Not reported on purpose: colloquial Czech and dialect (Nohavica's Ostrava, Moravian, Slovak
songs), empty `\artist{}`, style. "a nebo" was dropped from the findings: it is as correct as
"anebo". The comma findings follow the standard rules; in song lines you may choose to keep
some out, but be consistent within a song.

## A. Fact-check of the existing footnotes

Of the 104 footnotes, 25 are in skaut-kravare and were checked on 2 Dec; two points from then are still open and listed at the end. Below, the other 79: only those that need a change. Everything not listed was checked and is fine (or is a translation of Romani, Portuguese etc. that could not be checked).

### Factual errors

| Song | Footnote on | Problem | Suggested fix |
|---|---|---|---|
| A Horse with No Name | rings | The footnote explains "rings" as the fairy circles of the Namib desert and Pilbara. That is a guess: the song is about the American desert (Arizona, California) and nothing ties its "rings" to Namibia. The termite theory is also dated "2012" (it was published in 2013) and called false, while the origin is still disputed. | Remove it, or start with "Možná jde o…" and shorten: "Kruhové plochy bez trávy v pouštích Namibie a Austrálie; jejich původ je dodnes sporný (termiti, nebo soutěž trav o vodu)." |
| Bella ciao | title | "Během druhé světové války se stala hymnou italských partyzánů" — historians found little evidence that it was sung during the war; the partisan version spread after it. | "…píseň spojovaná s italským protifašistickým odbojem; rozšířila se hlavně po válce." Also the hyphen after the title → `--`. |
| Hej hola, zpívej si sám | Toto Cutugno | "(*1943)": he died in 2023. | `(1943--2023)`; "zpíval například L'Italiano" fine. |
| Moskevská virtuálka | Bulat | "arménsko-abchazsko-gruzínského původu": his father was Georgian and his mother Armenian. | "básník a šansoniér gruzínsko-arménského původu (1924--1997)". |
| Prší | McBain | "Evan Hunter, známý též jako Evan McBain": the pen name is **Ed McBain**. Also a `\\` line break inside the footnote. | "Ed McBain, vlastním jménem Evan Hunter (narozen jako Salvatore Lombino, 1926--2005), americký spisovatel a scenárista; napsal např. scénář k Hitchcockovu filmu *Ptáci*." |
| Our Last Summer | flower-power | "vznikl na přelomu 60. a 70. let": Allen Ginsberg coined it in 1965. | "Heslo \uv{flower power} zavedl básník Allen Ginsberg v roce 1965; květiny se staly symbolem nenásilí a hnutí hippies." |
| Svátek má Žofie | mordie | "z fr. mort de Dieu, smrt Bohu": *mort de Dieu* means "God's death" (an oath, like "u všech všudy"), not "death to God". | "z fr. *mordieu* (*mort de Dieu*, \uv{smrt Boží}), stará kletba" |
| The Passenger | title | "Jima Morissona": the name is **Morrison**. "The Lords" in straight quotes. | "…básní \uv{The Lords} Jima Morrisona (The Doors)…" |
| Maluj zase obrázky | Pamír | "Třetí nejvyšší pohoří světa": after the Himálaj, Karákoram and Hindúkuš it is the fourth. | "Vysokohorská oblast ve Střední Asii se štíty přes 7000 m." |
| Zpátky do trenek | Chamberlain | The footnote names Austen Chamberlain, the British statesman. In a song about people in shorts (Shane, Tom Sawyer, Hillary, Sparta, Timur…) that is doubtful; the basketball player Wilt Chamberlain or the actor Richard Chamberlain are as likely. | Ask the author's intent, or remove. |
| Zpátky do trenek | Timur | Explained as Tamerlane. "Nosí je pražská Sparta, Timur" is about wearing shorts: much more likely Timur of Gajdar's *Timur a jeho parta* (Soviet pioneers in shorts). Also "turkitský" → "turkický", and *lenk* is Persian, not Turkish. | "Timur, hrdina sovětské knihy pro mládež *Timur a jeho parta* (Arkadij Gajdar, 1940)." (if that is what the author meant) |
| Ob-la-di Ob-la-da | brah | Half English, half Czech ("it is brah by the way, it's african for bro - vysvětluje Paul…"), and the quote could not be confirmed. | Czech, hedged: "Na konci verše zpívá Paul McCartney \uv{brah}; sám to prý vysvětlil jako africký výraz pro \uv{brácho}." or remove. |
| Letní romance | thermidor | "nastolilo vládu velké finanční a průmyslové buržoazie" is a one-sided (Marxist) reading. | "…svrhlo Robespierrovu vládu a ukončilo jakobínskou hrůzovládu." |
| Orlice | hvízdák | "rod Anas… podrod Mareca": hvízdáci are now their own genus *Mareca*. | "Hvízdák je kachna rodu *Mareca*, v Česku hlavně hvízdák euroasijský." |

### Language and form

| Song | Footnote on | Fix |
|---|---|---|
| Depeše | Aznavour | "(1924 -- 2018) Je": a missing period, and `1924--2018` without spaces. The facts are right (Prague concerts 2016 and 2018; the 1969 one was cancelled after Palach's death). |
| Orlice | pěvuší | "na tomto mísně" → "místě". |
| Rocky Raccoon | Gideon's Bible | "za Česku republiku" → "Českou"; "Gedeonské Bible" → "gedeonské bible". The detail about praying on the 9th of every month could not be confirmed: I'd drop it. |
| Soske | refrain | "refrainu" → "refrénu" (also in Láska je tu s vami, already fixed). |
| Nobody Knows You When You're Down and Out | bootleg | "Moonshine" → "moonshine" (lowercase); bootleg = pašovaný/nelegálně prodávaný, moonshine = pálený načerno. |
| Zpátky do trenek | Sgt. Pepper | "Eduardovského… Viktoriánském" → "edvardovského… viktoriánském"; Manfred Mann "(1940)" → "(*1940)". |
| Taši delé | title | "pančhenlamovi" and "pančenlámy" in one footnote: use one spelling (pančenlama). |
| Pepita | pepito | The second paragraph (Střída…) is textile theory with no link to the song: I'd cut it. |
| Akce Z, Svatojánské proudy, … | | fine |

### Open from skaut-kravare (2 Dec)

- **Ahasver** (Blues folsomské věznice and Vřelé díky z pupku have the same footnote): Byron and Dyk's *Krysař* could not be confirmed as works with Ahasver; Vrchlický and Apollinaire's *Pražský chodec* are right. I'd keep only those two.
- **Larischové** (Těšínská): no source says Park Pokoju was the palace garden; it lies next to the palace on the site of the old moat.



## B. Footnote candidates in the skaut-kravare songs

The helpers read only the 577 other songs; these are from my reading of the 172 skaut-kravare
songs on 2 Dec. Only facts I am sure of.

- **Slavíci z Madridu** — "mantily": Mantila je krajkový šátek nebo závoj, který Španělky nosí přes hlavu, často připevněný na vysokém hřebenu ve vlasech.
- **Morituri te salutant** — title: Latinsky \uv{Ti, kdo jdou na smrt, tě zdraví}; podle římského dějepisce Suetonia tak pozdravili císaře Claudia odsouzenci před bojem.
- **Král a klaun** — "inter arma silent musae": Latinsky \uv{ve válce mlčí Múzy}; obměna Ciceronova výroku \emph{inter arma silent leges} (ve válce mlčí zákony).
- **Válka růží** — title: Válka růží (1455--1487) byla série občanských válek o anglický trůn mezi rody Lancasterů (červená růže) a Yorků (bílá růže).
- **Casey Jones** — title: John Luther \uv{Casey} Jones, americký strojvůdce, zahynul v roce 1900 při srážce vlaků v Mississippi; vlak včas zabrzdil, takže kromě něj nikdo nezemřel.
- **Salome** — "sťali už Křtitele": Podle Bible Salome tančila před králem Herodem, a když jí slíbil cokoli, požádala na radu své matky o hlavu Jana Křtitele.
- **Stará archa** — "Šem, Ham a Jáfet", "Ararat": Noemovi synové; Ararat je hora na východě Turecka, na níž podle Bible přistála Noemova archa.
- **Milionář** — "Železný", "Čech": Vladimír Železný, tehdejší ředitel TV Nova, a Vladimír Čech, moderátor soutěže \emph{Chcete být milionářem?}
- **Mladičká básnířka** — "Darmoděj": Píseň Jaromíra Nohavici z roku 1982.
- **Kometa** — "pan Kepler": Johannes Kepler (1571--1630), německý astronom, který v Praze na dvoře Rudolfa II. objevil zákony pohybu planet. "triedr": dalekohled pro obě oči.
- **Vlaštovko, leť** — "Jurij Gagarin": Sovětský kosmonaut, v roce 1961 první člověk ve vesmíru.
- **Blues folsomské věznice** — "anton": Policejní vůz pro převoz zadržených.
- **Karavana mraků** — "stetson": Kovbojský klobouk se širokou krempou, podle výrobce Johna B. Stetsona. "inch": palec, 2,54 cm.
- **Jožin z bažin** — "JZD": Jednotné zemědělské družstvo, za socialismu družstvo, do kterého museli vstoupit soukromí zemědělci.
- **Dáme klukovi školy** — "kšandy": šle. "licousky": vousy po stranách tváře, kotlety.
- **Velrybářská výprava** — "brigga": briga, dvoustěžňová plachetnice. "grog": rum s horkou vodou a cukrem. "rejdař": majitel lodi.
- **Bratříčku, zavírej vrátka** — "maringotky": Maringotka je obytný vůz kočovných artistů; v písni z roku 1968 jsou \uv{hranaté železné maringotky} tanky.
- **Rosa na kolejích** — "Pajda": Trampský bůh, kterého trampové vzývají u ohně a na cestách.
- **Píseň zhrzeného trampa** — "kanady": vysoké šněrovací boty, oblíbené u trampů. "čundr": výlet do přírody se spaním venku.
- **Okoř** — title: Zřícenina gotického hradu severozápadně od Prahy, oblíbený cíl trampů.
- **Hoja hoj!** — "hmoždíře a palcáty": Hmoždíř je krátké dělo s vysokou dráhou střely, palcát středověká úderná zbraň s těžkou hlavicí.
- **Nagasaki Hirošima** — "do Židenic": Židenice je čtvrť v Brně.
- **Pochod marodů** — "pepka": lidově mrtvice. "natáhnout perka": zemřít.
- **Oranžový expres** — "brzdař": železničář, který na vlaku obsluhoval ruční brzdy.
- **Buráky** — "Sever válčí s Jihem": Americká občanská válka (1861--1865) mezi severními státy a jižními státy, které chtěly zachovat otroctví.
- **Růže z Texasu** — "kolťák": revolver značky Colt. "Rio Grande": řeka na hranici Texasu a Mexika.

## C. The songs (by file name)

Each song lists its findings, then any footnote candidates with a suggested text.

### acrosstheuniverse — Across the Universe

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `while they pass the slip away` | ? (does not make sense as written; compare with a recording) | check |
| v. 3, line 1 | `shades of earth ... open views` | ? (looks altered; compare with a recording) | check |

### ahorsewithnoname — A Horse With No Name

| Where | Now | Should be | Kind |
|---|---|---|---|
| remark | `D\6 (0-2-0-2-0-0-0)` | 7 fret numbers for 6 strings; one too many (Em\7 and Em\9 have 6) | typo |
| v. 1, line 2 | `there were sand and hills` | `there was sand and hills` (as in v. 3, line 2) | consistency |
| v. 3, line 3 | `life undergroud` | `life underground` | typo |

### aintnograve — Ain't No Grave

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1–2 vs line 4 | `grave can't hold my` / `grave can hold` | the same line is written once with "can't", once with "can"; unify (compare with a recording) | consistency |

### alenkavrisidivu — Alenka v říši divů

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `pět vlídných vět - jedné` | `pět vlídných vět -- jedné` (dash) | comma |
| v. 3, line 2 | `není kam - adresa schází` | `není kam -- adresa schází` (dash) | comma |
| v. 2, line 1 | `okna dokořán,` | `okna dokořán` (no comma before "a" joining two predicates of the same subject) | comma |
| C | `mít úžas, jak Alenka` | `mít úžas jak Alenka` (as in R, both times) | consistency |

### alisongross — Alison Gross

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 5, line 2 | `\uv{kdybys jen chtěl` | `\uv{Kdybys jen chtěl` (as in v. 4) | typo |
| 2nd R2 (after v. 5) | `Stůj a mlč\dots` | there are two `\chorus[2]` blocks with different text, the second given only as its first and last line; check whether it should be labelled/written out differently | structure |

### allihavetodoisdream — All I Have To Do Is Dream

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `Drea - ea` | `drea - ea` (lowercase, continues the line; as in v. 1, v. 4) | consistency |
| v. 3, v. 4, line 1 | `I need you so, that I could die` | `I need you so that I could die` (no comma before "that" in English) | comma |

### allmyloving — All My Loving

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `tomorow` | `tomorrow` | typo |
| v. 1, v. 2, v. 3, line 3 | `write home everyday` | `write home every day` (adverb, two words) | typo |
| v. 1 vs v. 3, line 1 | `Close your eyes, and I'll` | the same line has a comma in v. 1, none in v. 3; unify (English uses none) | consistency |
| v. 2, lines 1–2 | `I'll pretend, that I'm kissing, the lips` / `and hope, that my dreams` | `I'll pretend that I'm kissing the lips` / `and hope that my dreams` (no commas before "that" or the object in English) | comma |
| R, line 2 | `darling I'll be true` | `darling, I'll be true` (vocative) | comma |

### allyouneedislove — All You Need Is Love

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `nothing, you can sing,` | `nothing you can sing,` (as in the parallel lines) | comma |
| v. 1–3 | `can do, that can't be done` etc. | English does not put a comma before a defining "that" / "how"; drop them throughout (at least be consistent) | comma |

### alwayslookonthebrightsideoflife — Always Look on the Bright Side of Life

| Where | Now | Should be | Kind |
|---|---|---|---|
| R2, line 1 | `look an the bright side` | `look on the bright side` | typo |

### amerika — Amerika

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `pá, pá pá pá pá.` (no `\\`) | line 1 of the chorus lacks the closing `\\`, so both lines run together | structure |
| v. 5, line 1 | `do vlásek stromů` | `do vrásek stromů` (as in v. 2) | typo |

### andelska — Andělská

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, v. 5, line 4 | `andělskou počtu mám` | ? "počtu" next to "v kastlíku" (letterbox) is unexpected; check whether it is a deliberate pun or a typo (compare with a recording) | check |
| v. 2, line 1 | `se skutálí o jedné slzy` | ? "o jedné slzy" is ungrammatical (v. 4 has "do jedné básně"); compare with a recording | check |
| v. 4, line 3 | `a s první tmou,` | `a s první tmou` (no comma between the adverbial and its clause "ta kometa zamíří") | comma |
| R3, line 2 | `a tak,` | `a tak` (as in R1, R2) | consistency |

Footnote candidates:
- "kastlík" (v. 1, v. 5): Kastlík je hovorově poštovní schránka (z němčiny, Kasten = skříňka).
- "Letnou" (v. 4): Letná je vyvýšená pláň a čtvrť v Praze nad Vltavou, naproti Starému Městu.

### anickadusickanekasli — Anička, dušička, nekašli

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `Já ťa chytím polúbím aj` | `Já ťa chytím, polúbím aj` (list of verbs) | comma |
| v. 4, line 2 | `žabulenka vyskoč ven` | `žabulenka, vyskoč ven` (vocative) | comma |
| v. 2, line 1 | `pri tebja` | ? unusual form even for dialect; compare with a recording | check |

Footnote candidates:
- "Močila konopu" (v. 4): Konopí se dříve máčelo ve vodě (v potoce nebo rybníce), aby se z jeho stonků daly získat vlákna na příze a provazy.
- "žandárem" (v. 4): Žandár (četník) byl příslušník policejního sboru, který za Rakouska-Uherska a první republiky hlídal pořádek hlavně na venkově.
- "Mistřína" (v. 1, v. 3): Mistřín je obec na Slovácku (dnes součást obce Svatobořice-Mistřín u Kyjova).

### apak — A pak

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `jezdce na koních` (end of line) | `jezdce na koních,` (comma before "co hledají", as in line 3) | comma |

Footnote candidates:
- "hrana zazvoní" (v. 1): Hrana je zvonění umíráčkem, kterým se oznamovala něčí smrt; „zvonit někomu hranu“ tedy znamená, že je s ním konec.

### auldlangsyne — Auld Lang Syne

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `auld lang syne.` | `auld lang syne?` (the line is a question, like line 1) | comma |
| v. 2, line 1 | `run about a braes` | ? "a" before a plural looks wrong; compare with a recording | check |
| v. 3, line 2 | `seas between us brod` | "brod" is not a word (typo for "broad", Scots "braid") | typo |
| v. 3, line 1 | `from morning sun till noon` | ? "noon" breaks the rhyme with "syne" kept in every other verse; compare with a recording | check |
| v. 4, line 1 | `a hand my trusty friend and` | `a hand, my trusty friend, and` (vocative) | comma |

Footnote candidates:
- "Auld Lang Syne" (title): Skotsky „dávno minulé časy“, volně „staré dobré časy“; píseň na verše Roberta Burnse se tradičně zpívá o půlnoci na Silvestra.
- "gowans" (v. 2): Skotsky sedmikrásky (nebo jiné drobné luční květy).
- "willie waught" (v. 4): Skotsky pořádný, vydatný doušek, „dobrý lok“ na přátelství.

### autobusyprijizdeji — Autobusy přijíždějí

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `\rep{Že tu zůstat nechcem} našim` | `\rep{Že tu zůstat nechcem,} našim` (the subject clause ends here; the other verses also have the comma) | comma |

Footnote candidates:
- "Pod jednou či pod obojí" (v. 5): Narážka na husitské spory: katolíci přijímali svaté přijímání „pod jednou“ (jen chléb), husité (kališníci) „pod obojí“ způsobou, tedy chléb i víno z kalicha.

### autumnleaves — Autumn Leaves

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 and C, line 1 | `my darling.` (next line `when autumn`) | `my darling,` (the sentence goes on in lowercase) | comma |
| R, line 2 | `hear Old winter's song` | ? capital "Old" in mid-line; check whether intended | check |

### azvzletnouptaci — Až vzlétnou ptáci

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `průzračnou, jak dětský smích` | `průzračnou jak dětský smích` (comparison without a verb) | comma |
| v. 4, lines 3–4 | `chvíli předtím nežli vzlétnou,` / `hejna ptáků` | `chvíli předtím, nežli vzlétnou` / `hejna ptáků` (comma before "nežli"; no comma between the verb and its subject "hejna") | comma |
| v. 5, line 1 | `malý Lučín si tam hrával` | ? "Lučín" (v. 1 has "malý chlapec") looks like a name or a garbled word; compare with a recording | check |

### babickamary — Babička Mary

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 8 | `tu babička za pár dní zabila` | `tu babičku za pár dní zabila` (object; the subject is "agitace") | typo |
| v. 2, line 7 | `Dopila a aby se neřeklo,` | `Dopila, a aby se neřeklo,` (comma before "a" followed by an inserted subordinate clause) | comma |
| R (2nd), line 2 | `babička Mary jde do` | `babička Mary, jde do` (closing comma of the apposition, as in the first R "babička Mary, ta zkrotí") | comma |
| v. 2, line 8 | `s šlajsnou` | `se šlajsnou` in standard Czech; keep if it is sung so (check) | check |

Footnote candidates:
- "Kordiller" (v. 1): Kordillery jsou mohutné pásmo hor na západě Severní a Jižní Ameriky; přirovnání k nim je tu žertem o Posázaví.
- "Medníka" (v. 1): Medník je zalesněný vrch nad soutokem Sázavy a Vltavy u Pikovic, známý jarním kvetením kandíku psího zubu.
- "Ledva" (v. 3): Zastarale „sotva, jen co“.
- "Manitou" (R, 3rd): Manitou je v náboženství severoamerických indiánů (hlavně Algonkinů) duchovní síla, často chápaná jako „Velký duch“.
- "putykáře" (v. 2): Putyka je hovorově špatná hospoda, putykář její hostinský.

### barbarskepobrezi — Barbarské pobřeží

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `\uv{Vidím loď, velkou loď!,} křičí` | `\uv{Vidím loď, velkou loď!} křičí` (no comma after "!") | comma |
| v. 8, line 1 | `\uv{Slitování mějte!,} ty krysy` | `\uv{Slitování mějte!} ty krysy` | comma |
| v. 3, line 2 | `snad?` / `žádnou vlajku` | `Žádnou vlajku` (capital after "?") | comma |

Footnote candidates:
- "barbarském pobřeží" (v. 1): Barbarské pobřeží (podle Berberů) se říkalo severoafrickému pobřeží dnešního Maroka, Alžírska, Tuniska a Libye, odkud po staletí vyplouvali piráti.
- "ráhnoví" (v. 2): Ráhno je vodorovné břevno na stěžni, na kterém visí plachta; ráhnoví jsou všechna ráhna lodi. Hlídka na nich stála, aby viděla daleko.
- "galéra" (v. 2): Galéra je válečná loď poháněná hlavně vesly, na které často veslovali otroci nebo trestanci.

### basniktenmapravoveta — Básník, ten má právo veta

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `do talíře, a po zemi pokluše` | `do talíře a po zemi pokluše` (same subject, no comma before "a") | comma |
| v. 2, line 3 | `malá naděje,` (next line `a ten, kdo`) | `malá naděje` (no comma before "a" joining two main clauses) | comma |

Footnote candidates:
- "recese" (v. 1): Recese je česky žertovné, recesistické jednání, kdy se něco dělá naoko vážně, ale pro legraci.

### bellaciao — Bella ciao

| Where | Now | Should be | Kind |
|---|---|---|---|
| title footnote | `\uv{Sbohem, krásko}} - italská` | `\uv{Sbohem, krásko}} -- italská` (dash) | comma |
| v. 2, line 2 | `O partigiano porta mi via` (no `\\`) | line lacks `\\`, so it runs into "che mi sento di morir" (v. 3, 4, 6 have the second half on the same line; v. 5 has the same problem) | structure |
| v. 5, line 2 | `E le genti che passeranno` (no `\\`) | as above | structure |
| v. 2, lines 1–2 | `porta mi via` | `portami via` (Italian writes the clitic joined to the imperative) | typo |
| v. 4, lines 1–2 | `Mi seppellire lassù` | ? ungrammatical in Italian; compare with a recording | check |
| remark, line 3 | `cítím že umírám` | `cítím, že umírám` | comma |
| remark, line 6 | `říkat: \uv{jaká krásná` | `říkat: \uv{Jaká krásná` (direct speech starts with a capital) | comma |

### beranekavlk — Beránek a vlk

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `ukryt bývá stáda v noci loupí` | `ukryt bývá, stáda v noci loupí` (two clauses) | comma |
| v. 1, line 3 | `Vale ať dá spáse` | ? hard to understand; compare with a recording | check |

Footnote candidates:
- "Riu riu čiu" (R): Riu, riu, chiu je refrén španělské vánoční písně (villancico) z 16. století; slova napodobují zpěv slavíka.

### betty — Betty

Footnote candidates:
- "grunt" (R): Grunt je hovorově (z němčiny) pozemek nebo statek; tady kus půdy, kde chce zlatokop kopat.
- "dílec" (v. 2): Dílec je tu vyměřený kus pozemku (claim), který úřad přidělil zlatokopovi k těžbě; zatloukal se kolíky.

### bigbangtheorytheme — Big Bang Theory Theme

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `autothrops` | `autotrophs` | typo |
| v. 1, line 5 | `wall.(We built` | `wall. (We built` (missing space) | typo |
| v. 2, line 1 | `realy` | `really` | typo |
| v. 2, line 1 | `"Since the dawn of man"` | `` ``Since the dawn of man'' `` (straight `"` in LaTeX gives two closing quotes) | typo |
| v. 2, line 2 | `in less time, than it takes` | `in less time than it takes` | comma |
| v. 2, line 7 | `The oceans and Pangea,` (no `\\`) | line lacks `\\` and runs into "see ya, wouldn't…" | structure |
| v. 3, line 2 | `(we're catching viruses)` | `(We're catching viruses)` (other spoken insertions start with a capital) | consistency |
| B, line 3 | `it won't be hurt` | ? looks wrong; compare with a recording | check |
| B, line 3 | `Em\add{7}` | `Em\7` (as everywhere else in the song) | chord |

### blackbird — Blackbird

| Where | Now | Should be | Kind |
|---|---|---|---|
| 2nd solo (after R) | `\solo[1]{` | `\solo[2]{` (two `\solo[1]`, then `\solo[3]`) | structure |
| R, line 3 | `Into the light` | `into the light` (continues the sentence after "fly,") | comma |

### blazekI — Blažek I

Footnote candidates:
- "chachar ... zdrhně na Zapad" (v. 3): Za komunistického režimu se z Československa nedalo volně vycestovat; kdo utekl („emigroval“) na Západ, opustil i své místo v práci. „Chachar“ je ostravsky darebák, výtečník.
- "šichtu" (v. 4): Šichta je pracovní směna, hlavně v dolech a fabrikách (z němčiny).

### blazekII — Blažek II

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 2 | `seženeš lidi, a počkáš` | `seženeš lidi a počkáš` (last item of a list) | comma |

Footnote candidates:
- "Živnobanky" (v. 7): Živnobanka je hovorově Živnostenská banka, tradiční česká banka.
- "marky" (v. 6, v. 7): Německé marky, tehdejší měna Německa (do zavedení eura v roce 2002).
- "robě" (v. 9): Ostravsky „roba“ = žena, manželka.

### bluesnacestuposledni — Blues na cestu poslední

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, lines 1–2 | `kam ti vlastně dali,` / `věnce, kytky` | `kam ti vlastně dali` / `věnce, kytky` (no comma between verb and object) | comma |

### botyprotilasce — Boty proti lásce

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 6 | `všechno hezké pošlapou` | `všechno hezké pošlapou.` (final period, as in v. 2, v. 3) | comma |
| last block | `\vers{ \emph{rec:} Pozor, boty!` | spoken text should use `\rec{Pozor, boty! Pochodem v chod!}` (the macro for spoken text) | structure |

### botyzkuzetoulavejchpsu — Boty z kůže toulavejch psů

Footnote candidates:
- "fidlej" (R): Fidlat je hovorově hrát na housle (z anglického fiddle = housle), často ne zrovna mistrovsky.

### breclavskakasarna — Břeclavská kasárňa

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Dočkajte děvčata tři měsíce` | `Dočkajte, děvčata, tři měsíce` (vocative) | comma |
| v. 3, line 4 | `v Břeclavskej hospodě` | `v břeclavskej hospodě` (adjective, lowercase) | typo |

Footnote candidates:
- "šohajek" (v. 2): Šohaj je na Slovácku mládenec, milý; šohajek je zdrobnělina.

### brejden — Brej den

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `můžuj vám vzít míru` | ? "můžuj" is not a word (probably `můžu vám`); compare with a recording | check |
| v. 3, line 3 | `v černé kronice,` | `v černé kronice` (no comma between the adverbial and "budou zítra psát") | comma |

Footnote candidates:
- "v černé kronice" (v. 3): Černá kronika je rubrika v novinách, kde se píše o neštěstích, nehodách a zločinech.

### brnojezlatalod — Brno je zlatá loď

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. a, line 6 | `od života ještě více přát.` | `od života ještě více přát?` (question) | comma |
| 1st v. b, line 2 | `Kdo má trochu filipa do Brna` | `Kdo má trochu filipa, do Brna` (as in the 2nd v. b) | comma |

Footnote candidates:
- "tři ječná zrna" (v. a): Ječné zrno je bolestivý hnisavý zánět na okraji očního víčka; podle pověry ho může přivodit i černá kočka (tady srna) přes cestu.

### budemilehkazem — Bude mi lehká zem

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `sirkou škrtni ať se ohřejem'` | `sirkou škrtni, ať se ohřejem'` | comma |
| R, line 1 | `Má lásko jen ty smíš kázat mi nad hrobem` | `Má lásko, jen ty smíš kázat mi nad hrobem,` (vocative; the sentence goes on in line 2) | comma |
| v. 2, line 1 | `svá vysvědčení pohlednici z Brém` | `svá vysvědčení, pohlednici z Brém` (list) | comma |
| v. 3, line 3 | `sovo, který myši jíš` | ? "sova" is feminine ("která"); check whether "který" is deliberate | check |
| v. 3, footnote | `vzít pali = vzít roha ... du pali = odcházím` | start with a capital and end with a period, like the other footnotes | comma |

Footnote candidates:
- "jak zvony hledá Řím" (v. 4): Podle lidové pověry na Zelený čtvrtek zvony „odlétají do Říma“ a až do Bílé soboty mlčí.

### carminaamorosa — Carmina amorosa

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `et ab ipso petinus` | `et ab ipso petimus` (Latin "we ask") | typo |
| v. 1, line 4 | `ut sumam nobis` | ? classical Latin writes "summam"; medieval texts may have one m; check against the source | check |

Footnote candidates:
- "More festi querimus…" (v. 1): Latinsky, volně: „Jak je o svátcích zvykem, hledáme ctnostného muže, jemuž žehnáme jako slavnému hostiteli, a prosíme ho o laskavý dar, aby nám daroval tři zlaťáky (solidy).“

### carodejnicezamesbury — Čarodějnice z Amesbury

Footnote candidates:
- "Amesbury" (title, v. 1): Amesbury je městečko v americkém Massachusetts; jeho obyvatelka Susanna Martinová byla roku 1692 oběšena během čarodějnických procesů v Salemu.
- "Spektrální důkazy" (v. 6): Při čarodějnických procesech v Salemu soud uznával jako důkaz svědectví, že se svědkovi ve snu nebo vidění zjevil přízrak (duch) obviněné.

### ceresne — Čerešně

| Where | Now | Should be | Kind |
|---|---|---|---|
| title, `\toctitle` | `Čerešně` | `Čerešne` (Slovak has no "ě"; the text uses "čerešne") | title |
| v. 1, line 4 | `čerešně za blúzku` | `čerešne za blúzku` | typo |
| v. 3, line 4 | `zpod blúzky` | `spod blúzky` (Slovak spelling) | typo |
| v. 2, line 5 | `neublížia kým hľadia` | `neublížia, kým hľadia` | comma |

### ceresnicky — Čerešničky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Kdo vás najde ten vás posbírá` | `Kdo vás najde, ten vás posbírá` | comma |

### cernaostrava — Černá Ostrava

| Where | Now | Should be | Kind |
|---|---|---|---|
| R | `Černá, Ostrava černá` | ? the comma after the first "Černá" differs from the title "Černá Ostrava"; check whether intended | check |

Footnote candidates:
- "Nad Tatrou sa blyska" (v. 14): Nad Tatrou sa blýska je slovenská hymna; do roku 1993 tvořila druhou část československé hymny, hned po české Kde domov můj.
- "farala" (v. 17): Fárat znamená sjíždět do dolu, pracovat jako horník v podzemí.
- "pajdak" (v. 23): Pajdák je studentsky pedagogická fakulta, škola pro budoucí učitele.
- "Klausa ... Špidla" (v. 12): Václav Klaus a Vladimír Špidla byli čeští politici, oba v různých letech předsedové vlády.

### cernejpasazer — Černej pasažér

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `nemám cíl, ani směr` | `nemám cíl ani směr` (as in line 2) | consistency |

### cernosskeghetto — Černošské ghetto

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `šeptá zas tam v ghettu` | `šeptá zas, tam v ghettu.` (comma and final period, as in v. 3, line 4) | comma |
| v. 2, line 4 | `směl by stát tam v ghettu.` | `směl by stát, tam v ghettu.` (the refrain "tam v ghettu" is set off by a comma in the other lines) | consistency |
| B, line 2 | `jen hudba zní když poslední` | `jen hudba zní, když poslední` | comma |

### cernymuz — Černý muž

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3 (1st version), line 2 | `Herpers-Ferry jal` | `Harpers Ferry` (the town is Harpers Ferry; spelling of the name, hyphen optional) | typo |
| v. 5 (Matuška version), line 2 | `doposledka jako stála stál` | `do posledka jako skála stál` (`stála` makes no sense, the simile is "stál jako skála"; `do posledka` is written as two words) | typo |

Footnote candidates:
- "John Brown" (v. 1): John Brown (1800–1859) byl americký bojovník proti otroctví. Roku 1859 se s malou skupinou pokusil přepadnout zbrojnici v Harpers Ferry a vyzbrojit otroky; byl zajat a v Charles Townu popraven.
- "šik" (v. 2, 1st version): Šik je seřazený bojový útvar vojska; „věrných přátel šik" je tedy zástup věrných druhů připravených k boji.

### certvikdykotvyzvednem — Čert ví, kdy kotvy zvednem'

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `všechen rum přespalubu` | `přes palubu` (as in the first half of the line) | typo |
| v. 1, line 2 | `koukej jak se klátí` | `koukej, jak se klátí` (comma before the subordinate clause) | comma |
| R1, line 2 | `kdy kotvy zvednem' nejdřív na tři krále` | `zvednem', nejdřív na Tři krále` (comma before the added phrase; the feast is spelled Tři králové, capital T) | typo |

### cervenarekatucny — Červená řeka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 2 | `ze skal se ozvalu` | `ozvalo` | typo |
| v. 4, line 1 | `\uv{Miláčku můj.},` | `\uv{Miláčku můj},` (no period inside the quote before the comma) | comma |
| v. 1, 5 line 3 | `A v těch Mlžnejch horách, na konci štreky,` | the repeated line has commas in v. 1 (`horách, na konci štreky,`), none in v. 2–4, and only a final comma in v. 5; unify | consistency |
| coda, line 2 | `poslal je na jednu nejdelších cest` | probably `na jednu z nejdelších cest` (preposition seems missing); compare with a recording | check |

Footnote candidates:
- "štreka" (v. 1): Štreka (z němčiny Strecke) je železniční trať.

### ceskapisnicka — Česká písnička

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `ale je nejhezčí v všech` | `ze všech` | typo |

### cestadom — Cesta dom'

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `kilometr zapijeme lákem` | add comma at line end (`lákem,`); a new clause follows (`za každou vokurkou si poškrábeme nos`) | comma |
| v. 3, line 2 | `to jenom jeho Duch ví` | capital `Duch` looks unintended (`duch`); check whether a proper name is meant | check |

### cestanaisland — Cesta na Island

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Jó tenkrát v tom roce` | `Jó, tenkrát v tom roce` (comma after the interjection) | comma |

Footnote candidates:
- "kanady" (v. 2): Kanady jsou vysoké šněrovací boty do terénu, oblíbené u trampů.
- "kolt" (v. 1): Kolt je revolver, pojmenovaný podle amerického výrobce zbraní Samuela Colta.

### chajdamala — Chajda malá

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `nad ní černá skála,` | `nad ní černá skála.` (verse ends with a comma; all other verses end with a period) | comma |

### chaloupka — Chaloupka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1–6, last line | `pak tě dívčinko tam povedu` | `pak tě, dívčinko, tam povedu` (vocative commas; same in every verse) | comma |
| v. 4, line 1 | `na dvorečku kurník kulatý` | `Na dvorečku` (verse starts with a lowercase letter) | typo |
| v. 3, line 1 | `mimo zeliny, budou také` | `Na zahrádce mimo zeliny budou také vonné květiny,` (comma between the adverbial and the verb is wrong) | comma |
| v. 3, line 3 | `Ptactvo bude houští cvrčet` | probably `v houští` (preposition seems missing); compare with a recording | check |
| v. 4, line 3 | `se prodává-vavalo draze` | looks like a sung stutter written into the text; check whether intended | check |
| v. 6, last line | `pak tě dívčinko tam odvedu` | all other verses have `povedu`; check whether the change is intended (and add the vocative commas) | check |

Footnote candidates:
- "besídka" (v. 1): Besídka je zahradní altánek, malá stavba nebo zákoutí ve stínu stromů.
- "jizba" (v. 5): Jizba je starší slovo pro světnici, obytnou místnost venkovského domu.
- "vůkol" (v. 1): Vůkol je zastaralé slovo pro „kolem, okolo".

### changetheworld — Change The World

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Change The World` | `Change the World` (the song's title has a lowercase article) | title |
| v. 1, line 1–2 | `pull one down for you.\\ Shinin'` | the sentence continues: `pull one down for you,\\ shinin' on my heart,` | comma |
| v. 1, line 3 | `this love I have inside, is everything` | no comma between subject and verb: `this love I have inside is everything` | comma |
| v. 2, line 3 | `our love would rule, this kingdom` | no comma before the object: `would rule this kingdom` | comma |

### chattanoogachoochoo — Chattanooga Choo Choo

| Where | Now | Should be | Kind |
|---|---|---|---|
| B, line 1 | `the Pensylvania station` | `Pennsylvania` | typo |
| v. 2, line 2 | `sattin and lace` | `satin` | typo |
| v. 1, line 2 | `track twenty nine` | `twenty-nine` (English hyphenates compound numbers) | typo |
| v. 1, line 1 | `Pardon me boy, is that` | `Pardon me, boy, is that` (vocative comma) | comma |
| B, line 6 | `then you know, that Tennessee` | no comma before `that` in English: `then you know that Tennessee` | comma |
| v. 2, line 3 | `until I tell her, that I'll` | `until I tell her that I'll` (same) | comma |
| B, line 3–4 | `nothing could be finer,\\ than to have` | no comma before `than` | comma |

Footnote candidates:
- "Chattanooga Choo Choo" (title): Chattanooga je město v americkém státě Tennessee; „choo choo" je dětské označení vlaku podle zvuku parní lokomotivy, takže jde o „vlak do Chattanoogy".

### chcibytpritom — Chci být při tom

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1, 2 | `lítne vzhůru ó, Pane můj` | `lítne vzhůru, ó, Pane můj` (comma before the address, as in v. 4) | comma |
| v. 1, line 4 | `chci bejt při tom ó, Pane můj` | `chci bejt při tom, ó, Pane můj` (as in v. 2–4) | comma |
| v. 4, line 3–4 | `já přijdu včas.\\ Protože já` | v. 1 has `já přijdu včas,\\ protože já`; unify | consistency |

### childrengowhereisendthee — Children Go Where I Send Thee

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `Children go, where I send thee` | `Children, go where I send thee` (vocative comma; no comma before `where`) | comma |
| R, line 3 | `Well, I gonna send thee` | looks like a missing word; compare with a recording | check |
| v. 4, line 2 | `eleven for the eleven deriders` | `deriders` does not fit the counting rhyme pattern; compare with a recording | check |
| v. 4, line 4 | `nine for the nine, that stood in the nine` | line does not make sense (`stood in the nine`); compare with a recording | check |
| v. 4, lines 4, 5, 7, 8 | `the nine, that stood` / `the eight, that stood` / `the six, that never` / `the five, that stayed` | no comma before a restrictive `that` in English (`the eight that stood at the gate`) | comma |

Footnote candidates:
- "Paul and Silas" (v. 2): Pavel a Silas byli první křesťanští misionáři. Podle Skutků apoštolů je ve městě Filipy zbili a uvěznili, ale v noci je zemětřesení vysvobodilo z okovů.
- "Hebrew children" (v. 3): Tři židovští mládenci Šadrak, Méšak a Abednego, které babylonský král Nabukadnesar podle knihy Daniel dal vhodit do ohnivé pece, protože se odmítli klanět jeho soše; vyšli z ní nezranění.

### chirpychirpycheepcheep — Chirpy Chirpy Cheep Cheep

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 / v. 2, line 2 | `Far, far away!` / `Far, far away.` | the same line ends with `!` in v. 1 and `.` in v. 2; unify | consistency |

### chodimechodime — Chodíme, chodíme

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Kohút z řady letí vesele si zpívá` | `letí, vesele si zpívá` (two clauses) | comma |
| v. 3, line 2 | `vstávaj milá hore už se rozednívá` | `vstávaj, milá, hore, už se rozednívá` (vocative; new clause) | comma |
| v. 4, line 1 | `Vstávaj milá, spíš-li` | `Vstávaj, milá, spíš-li` (vocative) | comma |
| v. 7, line 1 | `Když ju vyšívala radostně se smála` | `Když ju vyšívala, radostně se smála` (comma after the subordinate clause, as in line 2) | comma |

Footnote candidates:
- "jarabí" (v. 2): Nářečně (na Moravě a na Slovensku) „strakatý, kropenatý, pestře zbarvený".
- "vlčnovjané" (v. 4): Chlapci z Vlčnova, obce na moravském Slovácku, známé lidovým obyčejem Jízda králů.

### chytilajsemnapasecemotylka — Chytila jsem na pasece motýlka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `nežli usnu obleť moji postýlku` | `nežli usnu, obleť moji postýlku` (comma after the subordinate clause) | comma |

### cizesutokone — Čí že sú to koně

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 2 | `pri boku, priboku` | `pri boku, pri boku` | typo |
| v. 1, line 1–2 | `ve dvoře?\\ žaden s nima` | `Žaden` (line after a question mark starts lowercase) | comma |
| v. 2, line 2 | `Jezu, Jezu Maria volala` | `Jezu, Jezu Maria, volala` (comma after the exclamation before the verb of saying) | comma |

Footnote candidates:
- "čižmy" (v. 3): Slovensky a nářečně vysoké kožené boty, holínky, součást lidového kroje.
- "sobáš" (v. 4): Slovensky svatba, sňatek.

### cmelak — Čmelák

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2–3 | `pasou krávy.\\ pošeptáš, co tě láká` | `Pošeptáš` (line after a period starts lowercase) | comma |
| v. 3, line 1 | `nikdo neví kde jsme` | `nikdo neví, kde jsme` (comma before the subordinate clause) | comma |
| v. 2, line 1 | `když nechcem', nejdem do práce` | `nechcem'` has the elision apostrophe, `nejdem` does not (also `žijem'`); unify | consistency |

Footnote candidates:
- "dám fant" (R): Fant je zástava, kterou ve společenských hrách odevzdává ten, kdo prohrál nebo udělal chybu; „dát fant" tedy znamená uznat prohru a zaplatit.

### codelastodelejrad — Co děláš, to dělej rád

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 2 | `stačil pozvednou hlas` | `pozvednout` | typo |
| v. 3, line 3 | `řek' mi, \uv{Proč bych nebrečel?}` | `řek' mi: \uv{Proč bych nebrečel?}` (colon before direct speech) | comma |
| after v. 2, 3, 4 | (no `\cue{R}`) | v. 2 and v. 4 end with `povídal:` / `řek' naposled:`, which lead into the chorus, but no `\cue{R}` follows v. 2–4; add the cues if the chorus is sung after each verse | structure |

### cojsemmeldneskobedu — Co jsem měl dnes k obědu

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 10 | `koprovou vode dna dala` | `vode dna` makes no sense; compare with a recording | check |

Footnote candidates:
- "šodó" (v. 6): Šodó je sladký krém (pěna z vína nebo mléka šlehaná se žloutky a cukrem), který se podává k buchtičkám.
- "romadúr" (v. 6): Romadúr je měkký zrající sýr s výraznou vůní.
- "madam de Pompadour" (v. 6): Markýza de Pompadour byla milenkou francouzského krále Ludvíka XV. a vlivnou osobností jeho dvora.
- "žinčica" (v. 6): Žinčica je slovenský nápoj ze syrovátky, která zbude při výrobě ovčího sýra.
- "bačové" (v. 6): Bača je hlavní ovčák na salaši, který vede pastýře a vyrábí sýr.
- "od Fleků" (v. 6): U Fleků je stará a slavná pražská pivnice s vlastním pivovarem.

### cosatosupoce — Co sa to šupoce

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Špatný si synečku, špatný hospodář` | `Špatný si, synečku, špatný hospodář` (vocative) | comma |
| v. 4, 5, 6, line 1 | `Špatná si dcerečko, špatná …` | `Špatná si, dcerečko, špatná …` (vocative; three verses) | comma |
| v. 7, line 1–2 | `špatní manželé.\\ Že jste včera` | `špatní manželé,\\ že jste včera` (the `že` clause continues the sentence, as in v. 3–6) | comma |
| v. 1, line 2 | `vody nemajú` | add final period (`nemajú.`); the other verses end with a period | comma |

### ctrnactkubiku — Čtrnáct Kubíků

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. a, line 1 | `prchal Cose nostře` | `Cose Nostře` (proper name, Cosa Nostra) | typo |

Footnote candidates:
- "Cosa Nostra" (v. a): Cosa Nostra („naše věc") je sicilská mafie, zločinecká organizace působící i v USA.

### dablovynamluvy — Ďáblovy námluvy

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 7, lines 3–4 | `Co dělat mám já nešťastná, ach, co jen dělat mám?` / `Co dělat mám, já, nešťastná, ach co jen dělat mám.` | the same line is punctuated differently each time; e.g. `Co dělat mám, já nešťastná, ach, co jen dělat mám?` in both | consistency |

Footnote candidates:
- "do vínku" (v. 5): Vínek bylo věno, tedy majetek, který nevěsta dostala od rodiny do manželství; „dát do vínku" znamená dát jako věno.

### dance — Dance

| Where | Now | Should be | Kind |
|---|---|---|---|
| R4, line 2 | `tonight's a night we borrow` | R1 has `tonight's the night we borrow`; unify (compare with a recording) | consistency |
| R3, line 5 | `So, dance, while the music` | elsewhere `so dance` without the comma; unify | consistency |

### darmodej — Darmoděj

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 1–2 | `když jsem tak k němu došel\\ a v ústech` | `došel,\\ a v ústech` (comma closing the subordinate clause before the main clause continues) | comma |

Footnote candidates:
- "Hieronyma Bosche" (v. 4): Hieronymus Bosch (asi 1450–1516) byl nizozemský malíř, proslulý fantaskními obrazy pekla, démonů a podivných bytostí.
- "čírka" (v. 4): Čírka je malá divoká kachna.
- "podomní obchodník" (v. 5): Obchodník, který chodí dům od domu a nabízí zboží přímo u dveří.

### davidagolias — David a Goliáš

Footnote candidates:
- "saně" (line 1): Saň je drak; „jako saně" tu znamená „jako draci", ne sáňky.
- "Filištíni" (line 6): Filištíni byli starověký národ na pobřeží dnešního Izraele, podle Bible úhlavní nepřátelé Izraelitů; patřil k nim i obr Goliáš.
- "tobolky" (line 8): Tobolka je kožená taška nebo váček nošený u pasu.

### deepriverblues — Deep River Blues

Footnote candidates:
- "Muscle Shoals" (v. 3): Muscle Shoals je městečko v americkém státě Alabama na řece Tennessee.

### delamecomuzem — Děláme, co můžem

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3–4 | `neví,\\ nám, že jen křivdí touhle lží` | the comma after `nám` is misplaced: `neví,\\ nám že jen křivdí touhle lží` (the clause starts with `nám`); check the wording against a recording | comma |
| v. 2, line 3 / v. 5, line 3 | `naše fidli fidli nás` / `naše fidli, fidli, fidli nás` | unify the commas in the repeated phrase | consistency |
| v. 1, line 1 | `Jdem světa kraj` | looks like a missing preposition; compare with a recording | check |

Footnote candidates:
- "skřipky" (v. 3): Skřipky (hovorově) jsou housle.

### depese — Depeše

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, footnote | `(1924 -- 2018) Je označován` | `(1924 -- 2018). Je označován` (missing period ending the sentence) | typo |

Footnote candidates:
- "depeše" (title, v. 1): Depeše je naléhavá zpráva, zvláště telegram.
- "opiát" (v. 1): Opiát je omamná látka získaná z opia (z máku); v písni ve smyslu „droga, bez které nemůžu být".

### detijdoukamjeposlou — Děti jdou, kam je pošlou

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 7 | `ven ze čtyř stěn kdo chodí je ctěn` | `kdo chodí, je ctěn` (comma closing the relative clause) | comma |
| v. 4, line 2 | `kejt bylo devět` | `kejt` is unclear (a name? should it be capitalised?); compare with a recording | check |

Footnote candidates:
- "Sámo" (v. 1): Sámo byl franský kupec, který v 7. století sjednotil slovanské kmeny do tzv. Sámovy říše, prvního známého státního útvaru Slovanů ve střední Evropě.

### dezo — Dežo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `a já panebože ani tyč` | `a já, panebože, ani tyč` (commas around the interjection) | comma |
| v. 1, line 2 | `Říkám si \uv{Du bist ein Esel},` | `Říkám si: \uv{Du bist ein Esel},` (colon before direct speech) | comma |
| R, line 1 | `Mám bílou kůži ve tmě zářím,` | `Mám bílou kůži, ve tmě zářím,` (two clauses) | comma |

Footnote candidates:
- "Du bist ein Esel" (v. 1): Německy „jsi osel".
- "mameluk" (v. 2): Mamelukové byli původně otroci-vojáci v islámských zemích; hovorově se slovem mameluk nadává hlupákovi, ňoumovi.
- "skine" (v. 3): Skin (skinhead) je příslušník subkultury holohlavých mladíků, často rasisticky zaměřené; Dežo tak posměšně oslovuje plešatého zpěváka.

### digadigadoo — Diga Diga Doo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `digga digga doo` | `diga diga doo` (spelled `diga` everywhere else) | consistency |
| v. 1, line 2 | `near his heart beat` | `near` looks wrong in this line; compare with a recording | check |

Footnote candidates:
- "Zulu" (v. 1): Zulové jsou národ v jižní Africe (dnešní Jihoafrická republika).

### digadigadoplihal — Diga diga do

Footnote candidates:
- "tamaryškem" (v. 4): Tamaryšek je keř nebo nízký strom s drobnými šupinovitými listy, který roste ve Středomoří a na Blízkém východě.

### digadigadospiritual — Diga diga do

Footnote candidates:
- "flór" (v. 2): Flór je černá smuteční páska nebo závoj, který nosí pozůstalí na znamení smutku.

### dobreminenarada — Dobře míněná rada

| Where | Now | Should be | Kind |
|---|---|---|---|
| R (1st), line 3 | `Bež domů, Ivane` | `Běž domů, Ivane` | typo |

### dobrodruzstvisbohempanem — Dobrodružství s bohem Panem

Footnote candidates:
- "bohem Panem" (title): Pan je řecký bůh pastýřů, stád a lesů, napůl člověk a napůl kozel, který hraje na píšťalu (Panovu flétnu).
- "renomé" (v. 2): Renomé (z francouzštiny) je dobrá pověst, věhlas.
- "\uv{dal} a \uv{má dáti}" (v. 3): Účetní pojmy pro dvě strany účetní knihy (příjmy a závazky); dívka tu jako účetní bilancuje, co získala a co ztratila.

### dobrouzpravuhlasej — Dobrou zprávu hlásej

Footnote candidates:
- "úvozem" (v. 1): Úvoz je cesta zaříznutá do terénu, vedoucí mezi dvěma svahy.

### donebes — Do nebes

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `dojíš se chlebem` | `dojíš` is unclear here; compare with a recording | check |

Footnote candidates:
- "Vikárka" (v. 3): Vikárka (U Vikářů) je stará restaurace na Pražském hradě.
- "Nežárka" (v. 4): Nežárka je řeka v jižních Čechách, protéká Jindřichovým Hradcem a vlévá se do Lužnice.

### dontstopmenow — Don't Stop Me Now

| Where | Now | Should be | Kind |
|---|---|---|---|
| I, line 1 | `have myself real good time` | an article seems missing; compare with a recording | check |
| v. 1, line 1 | `I'm shooting star` | an article seems missing; compare with a recording | check |
| R2, line 1 | `such a good time I'm` | `such a good time, I'm` | comma |
| end | `\emph{fade out}` | `\note{fade out}`, as in the other songs | consistency |

### dorajenevedemost — Do ráje nevede most

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 6 | `takhle cestovka je` | `tahle cestovka je` (as in the coda) | typo |

### doyouhearthepeoplesing — Do You Hear the People Sing

| Where | Now | Should be | Kind |
|---|---|---|---|
| after v. 1 | the chorus written out a second time | `\cue{R}`, as after v. 2 | structure |
| R, line 2 | `a people, who will not` | no comma (a defining clause) | comma |
| v. 1, lines 1–2 | `our crusade, who will` | questions: `crusade? Who … with me? Beyond … to see? Then …` | comma |

### drakodbileskaly — Drak od bílé skály

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, lines 1 and 3 | `\chord{H}skály` | the verse has `Hm` in the same place; compare with a recording | chord |

### dreamalittledreamofme — Dream a Little Dream of Me

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2 | `just saying th - is.` | `just saying this.` (chord inside the word without spaces and hyphen: `th\chord{G}is`) | typo |
| v. 4, line 2 | `sweet dreams that leave all worries far behind you` | v. 3 has `leave all worries behind you`; v. 4 otherwise repeats v. 3 word for word, so either unify or check which is meant | consistency |

### drunkensailor — Drunken Sailor

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4 | `Stick him in a barrel with hosepipe on him.` | `... with a hosepipe on him.` (article missing; the traditional line is "with a hosepipe on him") | check |

### duhovavila — Duhová víla

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 (after `\groupbreak`, 2nd line) | `sál, \\ Koukej, koukej, duhový bál` | `koukej, koukej, duhový bál` (comma at line end followed by a capital; v. 2 and v. 3 have lowercase `houpá`) | comma |
| v. 2, line 2–3 | `\emph{Pokud se tance dotýká,}\\ Můj rytíři vánků` | comma at line end followed by a capital; the parallel place in v. 1 is `\emph{Pokud se deště dotýká, já\dots}` — check whether `já\dots` is missing here | check |

### dvahavrani — Dva havrani

Footnote candidates:
- "krhavým zrakem" (v. 2): Krhavé oči jsou zarudlé, zanícené a slzící; krhavý zrak je tedy kalný, nemocný pohled.

### dvakrat — Dvakrát

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `skupina spustila \uv{Andulko Šafářova}` | add final period (`...Šafářova}.`); all other verses end with `.` or `?` | comma |
| v. 6, line 1 | `Ještě se třpytí, jak slza na kameni` | `Ještě se třpytí jak slza na kameni` (no comma before a comparison without a verb) | comma |

Footnote candidates:
- "Eurydiko" (v. 4): Eurydika je v řecké mytologii manželka pěvce Orfea. Orfeus pro ni sestoupil do podsvětí a směl ji odvést zpět, nesměl se však na ni ohlédnout; ohlédl se, a ztratil ji navždy.

### dvebaby — Dvě báby

Footnote candidates:
- "glanc" (v. 1): Z němčiny (Glanz), lesk, nádhera.
- "dávaj všanc" (v. 1): Dát něco všanc (z němčiny) znamená vydat to v sázku, vystavit nebezpečí.
- "špacíru" (v. 4): Špacír (z němčiny spazieren) je procházka.

### eduvzalikfotografovi — Edu vzali k fotografovi

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 2 | `Dej, Edáčku hlavu ke straně` | `Dej, Edáčku, hlavu ke straně` (vocative; v. 2 has both commas) | comma |
| v. 5, line 1 | `co měl vyletět? Zvolal Eda` | `co měl vyletět? zvolal Eda` (the reporting clause after direct speech is lowercase) | comma |
| v. 5, line 2 | `do ruky ho znenadání raf',` | `raf'.` (verse ends with a comma; v. 6 starts a new sentence with a capital) | comma |

### ejbozemuj — Ej, Bože můj

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `ještě, že tak, že v hospůdce sedím` | `ještě že tak, že v hospůdce sedím` ("ještě že" is a compound conjunction, no comma inside) | comma |
| B, line 1 | `Ještě jednu Borovičku` | `borovičku` (common noun for the spirit, not a name) | typo |

### ejhorahora — Ej, hora, hora

| Where | Now | Should be | Kind |
|---|---|---|---|
| part 1, v. 1 | `a z tej horenky, kdosi ňa volá` | `a z tej horenky kdosi ňa volá` (no clause boundary, comma splits the sentence) | comma |
| part 2, v. 8, line 2 | `kázali nǎ chlapa spravit` | `kázali ňa chlapa spravit` (`ǎ` with a caron is a wrong character; line 1 has `ňa`) | typo |

Footnote candidates:
- "tragači" (part 2, v. 5): Tragač je nářeční slovo pro trakař.
- "Fašaňku" (part 2, v. 6) and "fašančárom" (part 3): Fašank je na Moravě a Slovensku masopust; fašančáři jsou masopustní maškary, které chodí v průvodu po vsi.
- "gajdoš" (part 3, v. 5): Gajdoš je dudák, muzikant hrající na gajdy (dudy).

### ejtahuckahospoda — Ej, ta hucká hospoda

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Ej, ta hucká hospoda, ej ta hucká hospoda` | `ej, ta hucká hospoda` (same line repeated, second time without the comma) | consistency |

### elcondorpasa — El Condor Pasa

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `A way, I'd rather sail away` | `Away, I'd rather sail away` (word split by a space before the chord: `A\chord{F}way`) | typo |
| v. 2, line 1 | `I'd rather be a forrest` | `I'd rather be a forest` | typo |
| v. 2, line 4 | `yes, I could, if I only could` | `yes, I would, if I only could` (as in v. 1 and the original) | consistency |

### escesijapoharvinazaplatim — Eščě si já pohár vína zaplatím

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Eščě si já pohár vína zaplatím` | `Ešče si já pohár vína zaplatím` (the lyrics have `Ešče`; `ě` after `č` is a typo) | title |
| v. 2, line 4 | `a my pijme, pijme, pijme pijme` | `pijme, pijme, pijme, pijme` (comma missing; v. 1 has `pijem, pijem, pijem, pijem`); also check `pijme` vs `pijem` of v. 1 | comma |

### estebylystyrytydnedohodu — Eště byly štyry týdně do hodů

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 1 | `Keby stě to mamko moja věděli` | `Keby stě to, mamko moja, věděli` (vocative) | comma |

Footnote candidates:
- "do hodů" (v. 1): Hody jsou na Moravě a Slovácku slavnost posvícení, oslava výročí vysvěcení místního kostela s muzikou a tancem.

### fallingslowly — Falling Slowly

| Where | Now | Should be | Kind |
|---|---|---|---|
| R2, line 4 | `Raise you hopeful voice` | `Raise your hopeful voice` (as in R1) | typo |

### feleenazelpasa — Feleena z El Pasa

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `sedala na kopci odkud vídávala` | `sedala na kopci, odkud vídávala` | comma |
| v. 4, line 2 | `a při tom se jí o jedný velký lásce zdá` | `a přitom se jí...` (meaning "and yet/meanwhile", one word) | typo |
| v. 4, line 3 | `než ty, co dřív znala se zdál` | `než ty, co dřív znala, se zdál` (closing comma of the inserted clause) | comma |
| v. 5, line 1 | `divný příběhy vyprávěla a hned neříkal` | the subject is the man (`neříkal`), so probably `vyprávěl`; compare with a recording | check |
| v. 7, line 3 | `neplač a směj se jak já jsem se smál` | `neplač a směj se, jak já jsem se smál` (comparison with a verb) | comma |

Footnote candidates:
- "prospektorů" (v. 4): Prospektor je hledač zlata a jiných nerostů, na americkém Západě typicky zlatokop.
- "honky tonk" (v. 3): Honky-tonk je v americkém slangu laciný hostinec s hudbou a tancem; podle něj se jmenuje i styl hry na piano a country hudby, která se v nich hrála.

### felicita — Felicità

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `andare lontano la felicitá` | `la felicità` (grave accent, as everywhere else) | typo |
| v. 1–5 (all lines) | `e' tenersi`, `e' il tuo`, … next to `è abbassare`, `è una telefonata` | `è` everywhere (`e'` is a typewriter substitute for `è`; the song mixes both) | consistency |
| v. 2, line 1 | `'acqua del fiume` | `l'acqua del fiume` | typo |
| v. 4, line 1 | `una sera a sorpressa` | `una sera a sorpresa` | typo |

### fi-li-mi — Fi-li-mi

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3 | verse without `\cue{R}` | v. 2, 4, 5, 6 are followed by `\cue{R}`, v. 3 is not; check whether the omission is intended | structure |
| 2nd `\chorus` | a second unnumbered `\chorus` with a different text (`fi-li-mi-fi-li-mi-jú-ri-ej`) | two blocks both labelled R, while the cues say `R`; consider `\chorus[1]`/`\chorus[2]` or a coda | structure |

### fiveshortminutes — Five Short Minutes

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `she casted me in plaster` | `cast` is the standard past tense; check the line against a recording | check |
| v. 3, line 2 | `they say, that robbin' the cradle` | `they say that robbin' the cradle` (no comma before "that" in English) | comma |
| v. 4, line 1 | `gonna be fourty five` | `gonna be forty-five` | typo |
| v. 4, line 2 | `I'll know, that I used to` | `I'll know that I used to` | comma |

### flymetothemoon — Fly Me To the Moon

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Fly Me To the Moon` | `Fly Me to the Moon` (official title; "to" lowercase, as "the") | title |
| v. 1, line 4 | `baby kiss me!` | `baby, kiss me!` (vocative) | comma |

### folsomprisonblues — Folsom Prison Blues

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `and that't what tortures me` | `and that's what tortures me` | typo |

### fornoone — For No One

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `you find, that all the words` | `you find that all the words` (Czech-style comma before "that"; not used in English) | comma |
| R, line 3 | `A love, that should have lasted years.` | `A love that should have lasted years.` | comma |
| v. 3, line 2 | `when she says, her love is dead` | `when she says her love is dead` | comma |
| v. 4, line 2 | `she says, that long ago she knew someone` | `she says that long ago...` | comma |
| v. 5, line 2 | `there will be times, when all the things` | `there will be times when all the things` | comma |

### fotbal — Fotbal

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Tribuna na stání, necpi se vřede` | `necpi se, vřede` (vocative) | comma |
| v. 2, line 3 | `Zelená je tráva, rozhodčí nekřepči!` | `rozhodčí, nekřepči!` (vocative) | comma |

Footnote candidates:
- "u Baníku" (v. 1): Baník Ostrava je ostravský fotbalový klub; sraz u Baníku znamená u jeho stadionu.
- "bulnul" (v. 2): Bulnout (slangově) znamená vynechat, ulít se, třeba ze školy nebo ze směny.
- "baloňáku" (v. 4): Baloňák je lehký plášť do deště ze šusťákové látky, typický pro 60. až 80. léta.

### fotky — Fotky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 4 | `že odstáva'j mi uši` | `že odstávaj' mi uši` (the apostrophe marks the dropped ending `-í`, so it goes after `j`) | typo |

Footnote candidates:
- "krempama" (v. 2): Krempa je okraj (střecha) klobouku.
- "tornu" (v. 3): Torna je vojenský batoh, původně z telecí kůže se srstí.

### frydekmistek — Frýdek-Místek

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `střílet, šílet, či shánět jed` | `střílet, šílet či shánět jed` (no comma before `či` joining items of an enumeration) | comma |

### gilotina — Gilotina

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Na rezavý gilotině, v rámci dobré zábavy` | v. 5 repeats the line without the comma (`Na rezavý gilotině v rámci zvrhlé zábavy`); unify (the comma is not needed) | consistency |
| R1, line 1 | `nohy, ruce, sádlo špek` | `nohy, ruce, sádlo, špek` (enumeration) | comma |

### girl — Girl

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2–3 | `when they said,\\ that a man must break his back` | `when they said\\ that a man...` (Czech-style comma before "that") | comma |

### goodriddance — Good Riddance

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Tatoos of memories` | `Tattoos of memories` | typo |

### greensleeves — Greensleeves

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `to cast me off discouteously` | `discourteously` | typo |
| v. 1, line 2 | `delightning in your company` | `delighting in your company` | typo |
| R, lines 1–2 | `greensleeves was my delight`, `and who, but my lady greensleeves` | `Greensleeves` (a name, capitalized as at the line starts); `and who but my lady Greensleeves` | consistency |
| v. 2, line 2 | `but my heart remains in captivity` | add final period (all other verses end with `.`) | comma |
| v. 4, line 1 | `if does the more enrapture me` | `it does the more enrapture me` | typo |
| v. 5, line 2 | `and yet thou wouldsts not love me` | `and yet thou wouldst not love me` | typo |
| v. 7, line 1 | `that thou may constancy mayst see` | `that thou my constancy mayst see` | typo |
| v. 8, line 1 | `Ah, greensleeves, now farewell` | `Ah, Greensleeves, now farewell` | consistency |

### guadalcanal — Guadalcanal

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 4 | `rád.\\ krásná Meredith, chceš se pomodlit` | `Krásná Meredith` (period followed by a lowercase letter; lines 1–2 have `Krásná`) | comma |
| v. 2, line 1 | `na ostrůvku malém o kterém ty sníš` | `na ostrůvku malém, o kterém ty sníš` | comma |

Footnote candidates:
- "Guadalcanal" (title): Guadalcanal je ostrov v Šalamounových ostrovech v Tichém oceánu; v letech 1942–1943 se o něj vedly jedny z nejtěžších bojů mezi Spojenými státy a Japonskem ve 2. světové válce.

### guantanamo — Guantanamo

Footnote candidates:
- "Guantanamo" (title): Guantánamo je záliv na jihovýchodě Kuby, kde mají Spojené státy od roku 1903 pronajatou námořní vojenskou základnu.

### harmonikarska — Harmonikářská

| Where | Now | Should be | Kind |
|---|---|---|---|
| a, lines 1–2 | `Dominik má ze všech nejvíce.\\ Jako harmonikář ambice.` | `nejvíce,` or no punctuation (one sentence: "má ze všech nejvíce jako harmonikář ambice"; the period splits it) | comma |
| b, line 4 | `to ty, jako harmonikář víš.` | `to ty, jako harmonikář, víš.` (closing comma of the inserted phrase) | comma |
| c, line 4 | `dej se radši na odbíjenou` | add final period (blocks a and b end with `.`) | comma |

### haubilouplani — Haů, bílou plání

| Where | Now | Should be | Kind |
|---|---|---|---|
| speaker A, 3rd line | `Bóže...` | `Bóže\dots` (three periods instead of `\dots`) | typo |

Footnote candidates:
- "Jana Eskymo Welzla" (dedication): Jan Welzl (1868–1948), zvaný Eskymo, byl český cestovatel a dobrodruh ze Zábřehu, který strávil asi třicet let na Novosibiřských ostrovech za polárním kruhem; jeho vyprávění zpracovali Rudolf Těsnohlídek a Bedřich Golombek.

### hejholazpivejsisam — Hej, hola, zpívej si sám

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `hity San Réma` | `San Rema` (genitive of San Remo has a short `e`); check whether `é` is deliberate | check |
| footnote (v. 1) | `zpíval například L'Italiano}` | add final period; the song title would read better in quotes: `\uv{L'Italiano}.` | comma |

### hejpanekrali — Hej, pane králi!

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `A vůbec, velkomožní pání` | `velkomožní páni` (vocative plural of `pán`; `pání` is a typo) | typo |

Footnote candidates:
- "et item" (intro): Latinsky „a rovněž, a také“; obrat z úředních a právnických listin.
- "bařtipáni" (v. 3): Bařtipán je hanlivě zbohatlík, nafoukaný boháč.

### hejteto — Hej teto!

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Hej teto!` | `Hej, teto!` (interjection and vocative are separated by a comma, as in `Hej, pane králi!`) | title |
| R1, R2, line 1 and 3 | `Hej teto, já ho zabil`, `Hej teto, nekřič na mě`, `Hej teto, co na to říci?` | `Hej, teto, ...` | comma |
| v. 1, lines 3–4 | `Ale křečka uhlídati,\\ nelze jen tak lehce, obzvlášť, když se vám moc nechce.` | `Ale křečka uhlídati\\ nelze jen tak lehce, obzvlášť když se vám moc nechce.` (no comma between the subject and the predicate; no comma inside `obzvlášť když`) | comma |

### help — Help!

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, line 2 | `I need someone, Help!` | `I need someone, help!` (comma followed by a capital) | comma |
| v. 2, line 2 | `seemed to vanish in the hase` | `vanish in the haze` | typo |
| v. 2, line 4 | `I know, that I just need you` | `I know that I just need you` (Czech-style comma) | comma |
| R2, line 2 | `Help me, get my feet back on the ground` | `Help me get my feet back on the ground` (as in R1) | consistency |
| R2, line 2 | `wn't you please` | `won't you please` | typo |

### herecomesthesun — Here Comes the Sun

| Where | Now | Should be | Kind |
|---|---|---|---|
| chord run before "Sun, sun, sun" | `\chords{A\7A\7 F C ...}` | `A\7 A\7` (missing space, the run prints one chord "A7A7") | chord |

### herethereandeverywhere — Here, There and Everywhere

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4 | the whole verse is a word-for-word copy of v. 3 | `\vers[4]{= \cue{3}}` or a cue, as the book does elsewhere | structure |

### heyjude — Hey Jude

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `to let her into you heart` | `to let her into your heart` (v. 3 has `your`) | typo |
| B, line 3 | `For well you know, that it's a fool` | `For well you know that it's a fool` (Czech-style comma) | comma |
| v. 3, line 3 | `better, beter, better` | `better, better, better` | typo |

### hittheroadjack — Hit the Road Jack

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2 | `Hit the road Jack and don't you come back` | `Hit the road, Jack, and don't...` (line 1 has `Hit the road, Jack.`) | consistency |
| v. 1, line 1 | `Oh, woman, oh woman` | `Oh, woman, oh, woman` | consistency |
| v. 1, line 3 | `I guess, if you say so, I'll have to` | `I guess if you say so, I'll have to` (v. 2 has no comma; Czech-style comma) | comma |
| v. 2, line 5 | `I'd have to pack my things and go` | `I'll have to pack...` (as in v. 1 and the original) | consistency |

### hladiny — Hladiny

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `kde mají klid, jak těžký pléd` | `kde mají klid jak těžký pléd` (comparison without a verb) | comma |
| v. 2, line 4 | `všechno co žije, hýbe se` | `všechno, co žije, hýbe se` | comma |
| B, footnote | `\footnote{pravoslavný klášter}` | `\footnote{Pravoslavný klášter.}` (capital and final period, as other footnotes, e.g. `ischias` in hadejkdomipise) | comma |

Footnote candidates:
- "lazaret" (v. 2): Lazaret je vojenská nemocnice, zvláště polní.
- "pléd" (v. 2): Pléd je teplá vlněná přikrývka nebo přehoz, často kostkovaný.
- "létavic" (v. 2): Létavice je meteor, lidově padající hvězda.
- "ve věži ze slonoviny" (R): Věž ze slonoviny je ustálený obraz pro uzavření se do vlastního světa, stranou od starostí a skutečnosti okolního života.

### hlavnezejsmenavzduchu — Hlavně, že jsme na vzduchu

| Where | Now | Should be | Kind |
|---|---|---|---|
| title, v. 2 line 6 | `Hlavně, že jsme na vzduchu`, `hlavně, že jsi na vzduchu` | probably `Hlavně že ...` (the set phrase "hlavně že" = "jen když" is written without a comma, like "ještě že"); verify in IJP before changing | check |
| v. 1, line 5 | `Zpívati si pod vodou, nejde ani náhodou.` | `Zpívati si pod vodou nejde ani náhodou.` (no comma between the subject and the predicate) | comma |

### hledamdevcenanedeli — Hledám děvče na neděli

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 4 | `den ke dne počítám` | `den ke dni` (standard dative) or `den ode dne`; compare with a recording | check |
| v. 2, line 2 | `v jejích oších jsem se utopil` | `v jejích očích jsem se utopil` | typo |

Footnote candidates:
- "squaw" (v. 2): Squaw je slovo z jazyka severoamerických indiánů pro ženu; v knihách a filmech o Divokém západě označuje indiánku.

### hledasezena — Hledá se žena

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 3 and R2, line 3 | `volná, nežli vdaná, raději žádná, nežli vadná` | `volná nežli vdaná, raději žádná nežli vadná` (no comma before `nežli` in a comparison without a verb) | comma |
| R2, line 1–2 | `hledá se žena nebezpečná\\ ráno vlídná` | `nebezpečná,\\ ráno vlídná` (comma missing at line end) | comma |

Footnote candidates:
- "Billy the Kid" (v. 1): Billy the Kid (1859–1881) byl americký pistolník a zločinec z doby Divokého západu, jedna z jeho legend.

### hodiljsemflintudozita — Hodil jsem flintu do žita

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, lines 3–4 | `Mám pocit jménem \uv{deza ví}\\ jó, nad z chybí háček.` | `\uv{deza ví},\\ jó, ...` (comma before the interjection `jó`) | comma |

### holkyznasiskolky — Holky z naší školky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `s Monikou,no jasně` | `s Monikou, no jasně` (missing space) | typo |
| R3, R4, line 1 | `A kde maj zazděný`, `A kde maj cůpky svý` | `maj'` (R1 and R2 write `maj'` with the apostrophe) | consistency |
| R4, line 1 | `ty náše lásky tříletý?` | `ty naše lásky tříletý?` | typo |
| R4, line 2 | `Pá, pá, pá říkáme dál` | `Pá, pá, pá, říkáme dál` (as R1 `Pá, pá, pá, řekli jsme`) | comma |
| v. 4, line 3 | `z dálky, z blízka` | `z dálky, zblízka` (the adverb `zblízka` is one word) | typo |

### horelalipkahorela — Horela lipka, horela

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Horela lipka, horela. Horela lipka horela,` | `Horela lipka, horela, horela lipka, horela,` (the repeat lacks the comma; other verses join the two halves with a comma) | consistency |
| v. 8, line 1 | `Pročpak maměnko pláčete? Pročpak maměnko pláčete,` | `Pročpak, maměnko, pláčete?` (vocative, both times) | comma |

Footnote candidates:
- "sakrujú" (v. 7): Sakrovat znamená nadávat, klít (z výrazu „sakra“).

### hornicka — Hornická

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `a s horníkama chodila\\ říkávala mi máma` | `chodila,\\` (line 1, the same sentence, has the comma) | comma |

Footnote candidates:
- "Rodičko Páně" (v. 5): Rodička Páně je Panna Marie, matka Ježíše Krista.

### houseoftherisingsun — House of the Rising Sun

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `My mother was a tailor she sewed` | `My mother was a tailor, she sewed` (two clauses run together) | comma |
| v. 4, line 1 | `Oh mother tell your children` | `Oh, mother, tell your children` (vocative) | comma |

### housertetyrody — Houser tety Rody

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 / v. 6, line 4 | `chcíp'.` / `chcíp.` | unify (the same line, once with the apostrophe, once without) | consistency |
| v. 4, line 2 | `odkud vodu právě pil` | add final period (all other verses end with `.`) | comma |

Footnote candidates:
- "houser" (title, v. 1): Houser je samec husy, jinak též husák.
- "s h(H)usákem" (v. 5): Slovní hříčka: kromě husáka (samce husy) narážka na Gustáva Husáka, komunistického prezidenta Československa v letech 1975–1989.

### hvezdanavrbe — Hvězda na vrbě

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Kdo se večer hájem vrací ten ať klopí zraky` | `Kdo se večer hájem vrací, ten ať klopí zraky` | comma |
| v. 2, line 1 | `Kdo o hvězdy jeví zájem, zem, když večer chladne` | `zem` makes no sense here (probably `ten, když večer chladne`); compare with a recording | check |

### hvezdyjsoujaksedmikraskynadbrnem — Hvězdy jsou jak sedmikrásky nad Brnem

Footnote candidates:
- "Jakub odbíjí" (v. 3): Jakub je kostel svatého Jakuba v centru Brna; jeho věžní hodiny odbíjejí hodiny.

### icantstoplovingyou — I Can't Stop Loving You

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `Ican't stop wanting you` | `I can't stop wanting you` | typo |

### idzepostaridze — Idze poštár, idze

| Where | Now | Should be | Kind |
|---|---|---|---|
| part 1, v. 2, line 2 | `vlasy si trhala, trhala\\ nechoď mi do dvora` | `trhala, trhala,\\` (comma missing at the line end) | comma |
| part 3, v. 3, line 2 | `bo krava še zdula še zdula,` | `še zdula, še zdula,` (as `pomušce, pomušce`) | comma |
| part 3, v. 3, lines 2–3 | `Ój, ľudze pomušce`, `ój ľudze pomušce` | `Ój, ľudze, pomušce` both times (vocative; the two lines are punctuated differently) | comma |

Footnote candidates:
- "opušťák" (part 3, v. 2): Opušťák je ve vojenském slangu krátká dovolenka, při níž smí voják opustit kasárna.

### ififell — If I Fell

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, line 2 | `and found, that love is more, than just holding hands` | `and found that love is more than just holding hands` (Czech-style commas) | comma |
| v. 1, line 2 | `from the very start, that you would love me` | `from the very start that you would love me` | comma |
| v. 3, line 1 | `So I hope you'll se, that I would love` | `So I hope you'll see that I would love` (v. 4 has `see`) | typo |
| v. 3, v. 4, line 2 | `and that she will cry, when she learns` | `and that she will cry when she learns` | comma |

### illbethereforyou — I'll Be There For You

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `I'll Be There For You` | `I'll Be There for You` (official title) | title |
| v. 1, footnote | `Dead On Arrival, \uv{s křížkem po funuse}` | add final period; `Dead on arrival` (lowercase inside the phrase) | comma |
| v. 2, line 3 | `Your mother warned you, there'd be day like these` | `Your mother warned you there'd be days like these` | typo |
| v. 2, line 4 | `but she didn't tell you, when the world` | `but she didn't tell you when the world` (Czech-style comma) | comma |
| B, line 2 | `seems you're the only one, who knows, what it's like to be me` | `seems you're the only one who knows what it's like to be me` | comma |
| B, line 4 | `even under the worst I'm best with you` | the original is "even at my worst, I'm best with you"; compare with a recording | check |
| B, line 5 | `\chords{A D E, A D E, A D E}` | commas inside a chord run print as part of the chord names (`E,`); no other song does this | chord |

### illfollowthesun — I'll Follow the Sun

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `And through I lose` | `through` looks like a typo for `though`; compare with a recording | typo |
| v. 2, line 1; coda, line 1 | `you'll find, that I` | no comma before `that` in English (v. 1 has none) | comma |

### imagine — Imagine

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `greed od hunger` | `od` is a typo (`or`) | typo |
| R, line 1 | `You may say, that` | no comma before `that` in English | comma |
| v. 3, line 1 | `I wonder, if you can?` | no comma before `if` in English | comma |

### imgonnabeacountrygirlagain — I'm Gonna Be a Country Girl Again

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `looking for the sign,` | Czech-style comma before a `that` clause; English has none | comma |
| v. 3, line 4 | `I'm gonna be a country` | v. 1 and v. 2 start this line with `and`; compare with a recording | check |

### inthesummertime — In the Summertime

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 5, line 2 | `wear you bright clothes` | `your` | typo |
| v. 2, line 3 | `a ton and twenty five` | `twenty-five` (English hyphenates compound numbers) | typo |

### inzenyrska — Inženýrská

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `budoucnost si budoval` (line end) | `budoucnost si budoval,` (two clauses) | comma |
| v. 3, line 3 | `když růsujeme za prknem` | `rýsujeme` | typo |

Footnote candidates:
- "deskriptiva" (R): Deskriptiva je studentská zkratka pro deskriptivní geometrii, obor, který učí zobrazovat prostorová tělesa v rovině; patří k obávaným předmětům technických škol.
- "CSc." (v. 3): CSc. (kandidát věd) byl vědecký titul, který se u nás uděloval v letech 1953–1998; zhruba odpovídá dnešnímu Ph.D.
- "perpetuum mobile" (v. 2): Perpetuum mobile (latinsky „věčně se pohybující“) je vysněný stroj, který by pracoval donekonečna bez dodávání energie; podle fyzikálních zákonů ho nelze sestrojit.

### ionlywanttobewithyou — I Only Want To Be With You

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `what has happend` | `happened` | typo |
| v. 1, line 1 | `I don't know, what it is, that` | Czech-style commas before `what`/`that`; English has none | comma |
| v. 2, lines 3–4 | `look, what has`; `knew, that I` | no comma before `what`/`that` in English | comma |
| v. 3, line 5; coda | `No matter, what you do` | no comma before `what` in English | comma |

### islamarina — Išla Marina

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `budeš červená, jako malina` | `budeš červená jako malina` (comparison without a verb) | comma |
| v. 3, line 1 | `Nechcem já vína` | Slovak would be `ja`; `já` may be a Czech-Moravian folk form, compare with a recording | check |

### jachcipoezii — Já chci poezii

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Všichni po mě chtějí` | `po mně` (v. 1 and v. 3 have `po mně`) | typo |
| v. 3, line 6 | `na lidi co hladoví` | `na lidi, co hladoví` | comma |
| R, line 3 | `samé přízemnosti` (line end) | no punctuation between two clauses; probably `přízemnosti,` or a dash | comma |

Footnote candidates:
- "trochej" (v. 1): Trochej je veršová stopa, ve které po přízvučné slabice následuje nepřízvučná; je typický pro českou poezii.
- "don Quijota" (R): Don Quijote je hrdina románu Miguela de Cervantese, zasněný rytíř, který bojuje s větrnými mlýny v domnění, že jsou to obři.
- "maringotku" (v. 2): Maringotka je obytný vůz na kolech, v jakém kočovali cirkusáci a komedianti.
- "agent české kampeličky" (v. 3): Kampelička je lidový název spořitelního a úvěrního družstva, podle Františka Cyrila Kampelíka, který tato družstva v 19. století prosazoval.

### jaharfumam — Já harfu mám

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `pochod má harfa zahraje` (line end) | `zahraje,` (v. 3 and v. 4 have a comma here) | comma |
| v. 3, line 2 | `v tem velký den` | `v ten` | typo |

### jajedudal — Já jedu dál

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `jak jsem si přál a se` | `přál, a se` as in v. 2–6 | consistency |

Footnote candidates:
- "patníku" (v. 2): Patník je nízký kamenný nebo betonový sloupek u kraje silnice.

### jakejetohezke — Jaké je to hezké

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `ze dvorečka ze dvora` | `ze dvorečka, ze dvora` as in v. 2 | consistency |

Footnote candidates:
- "na rynku" (v. 1): Rynk (z německého Ring) je nářeční slovo pro náměstí.
- "šafářova dcera" (v. 2): Šafář byl správce panského statku (dvora), který dohlížel na čeleď a práci na poli.

### jaktosnamalaskobude — Jak to s náma lásko bude

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Jak to s náma lásko bude` | `Jak to s náma, lásko, bude` (vocative) | title |
| R, line 1 | `Jak to s náma lásko bude` | `s náma, lásko, bude` | comma |
| coda, line 2 | `tak si lásko pojďme` | `tak si, lásko, pojďme` | comma |
| v. 1, line 3 | `\chord{A+}` | `\chord{A\+}` (the `\+` macro is used for aug chords in 23 other places) | chord |
| v. 3, lines 3–4 | `rec. No tak to jsem` | the spoken lines are typed as `rec.` text; use `\rec{...}` | structure |

### japonecka — Japonečka

Footnote candidates:
- "sakur květ" (R): Sakura je japonská okrasná třešeň; její krátké kvetení je v Japonsku symbolem jara a pomíjivosti.

### japujdutamatytam — Já půjdu tam a ty tam

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `Radši ode mně vem` | `ode mě` | typo |
| R1, line 4 | `Buď si co se má stát` | `Buď si, co se má stát` | comma |
| v. 3, line 1 | `lehčí je než byl` | `lehčí je, než byl` (clause after `než`) | comma |

### jarmila — Jarmila

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `kdo jiný, než strejda` | `kdo jiný než strejda` | comma |
| v. 3, line 6 | `pak říkám \uv{Krucinál` | `pak říkám: \uv{Krucinál` | comma |

Footnote candidates:
- "nevymřem po přeslici" (v. 2): Rod „vymírá po přeslici“, když v něm nezůstane žádná žena (přeslice, nástroj na předení, byla symbolem žen); po meči znamená v mužské linii.
- "z dědiny" (v. 2): Dědina je slovenské a moravské slovo pro vesnici.

### jaro — Jaro

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 5 | `Půjčil jsem mu koně a když` | `koně, a když` (a vedlejší věta follows) | comma |
| v. 4 | `kdo spěchá se domů` | `kdo spěchá, se domů` | comma |

### jarodelapokusy — Jaro dělá pokusy

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1 | `zima už nemůže. (zima` | R1 ends lines 1 and 3 with a period, R2 has a comma after `nemůže` and a lowercase `stoupá`; unify | consistency |
| R2, line 13 | `kočky se radujou,\rec{Větší zvířata` | no space before `\rec`, and this spoken line has no final period while the next two end with `.`/`!` | consistency |

Footnote candidates:
- "periskopy" (v. 1): Periskop je optický přístroj, kterým se z ponorky nebo ze zákopu dá dívat nad hladinu či nad okraj krytu.

### jasetesimdonebe — Já se těším do nebe

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Stůjte při mě` | `při mně` | typo |
| v. 3, line 1 | `při mě všichni svatí` | vocative: `při mně, všichni svatí,` | comma |

### jastebouzitnebudu — Já s tebou žít nebudu

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 3 | `vždycky těžký kámen,` | no comma before `a my jsme` (R2 and coda have none) | comma |
| R1 and R2, line 2 | `kiš--kiš` | `kiš-kiš` (a reduplicated interjection takes a hyphen, not a dash) | comma |
| R1, line 5 / R2, line 5 | `nadživava` / `nádživava` | the same Romani word is spelled two ways; unify | consistency |

Footnote candidates:
- "s harlekýnem" (v. 2): Harlekýn je postava šaška v pestrobarevném kostýmu z italské komedie dell'arte.

### jedesohajzvidna — Jede šohaj z Vídňa

| Where | Now | Should be | Kind |
|---|---|---|---|
| `\subtitle` (and part 2, v. 1, line 1) | `Teče voda teče` | `\alttitle` has `Teče voda, teče`; unify | consistency |
| v. 2, line 2; v. 3, line 2 | `ej preskakuje`; `ej můj koníček` | `ej, …` as in v. 1 (`ej, ze samého`) | consistency |
| part 2, v. 1, line 2 | `pověz ně má milá, proč` | vocative: `pověz ně, má milá, proč` | comma |
| part 2, v. 2, line 1 | `Plačú ony plačú, pro` | comma looks misplaced; probably `Plačú ony, plačú pro` | comma |
| part 2, v. 1, line 2 / v. 2, line 1 | `pláčú` / `Plačú` | same word with and without the long vowel; unify | consistency |

Footnote candidates:
- "šimla" (v. 1): Šiml je bělouš, kůň bílé barvy.
- "oje" (v. 2): Oj (oje) je tyč vpředu vozu, po jejíchž stranách se zapřahají koně.

### jednohodnesevratis — Jednoho dne se vrátíš

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, lines 1–2 | `vůni bral,` / `Tím jsi` | comma followed by a capital: `tím jsi` | comma |
| B, line 1 | `krásnou lží, se loučit` | no comma between `lží` and `se loučit` | comma |

### jednoumifotrpovida — Jednou mi fotr povídá

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `snaž se mě hochu trochu` | vocative: `snaž se mě, hochu, trochu` | comma |
| v. 3, line 1 | `nemohu, chytit štěstí` | `nemohu chytit štěstí` | comma |
| R2, line 3 | `na policejní stanici,` | R1 has no comma here; unify | consistency |
| coda, lines 1–2 | `for you.` / `hrál jsem` | period followed by a lowercase letter | comma |

### jednourano — Jednou ráno

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `přišel vítr` (line end) | `přišel vítr,` (two clauses) | comma |

### jenamteplo — Je nám teplo!

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Spodená MHDčka` | `Spotená` (as `spotená SADčka`, `spotené sú`) | typo |
| R, line 3 | `Ak radost a náladu` | Slovak `radosť` | typo |
| v. 4, line 2 | `tak buď slečna trpezlivá` | vocative: `tak buď, slečna, trpezlivá` | comma |
| v. 5, line 4 | `zviesť. \cue{R} \ntimes{3}` | the cue is inside the verse block; elsewhere `\cue` follows the closing `}` | structure |

Footnote candidates:
- "MHDčka, SADčka" (v. 2): MHD je městská hromadná doprava, SAD (Slovenská autobusová doprava) slovenský dopravce, který jezdí meziměstskými autobusy; „SADčka“ je jeho autobus.

### jestemichvilkuzpivej — Ještě mi chvilku zpívej

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `jen o to jediný - že` | `--` instead of a hyphen used as a dash | comma |

Footnote candidates:
- "vyfotí i přes panel a zbudou jen dva stíny na zdi" (v. 2): Narážka na jaderný výbuch: po svržení atomové bomby na Hirošimu zůstaly na zdech jen tmavé obrysy lidí, které zasáhl záblesk.

### jezisek — Ježíšek

Footnote candidates:
- "evergreeny" (R): Evergreen (anglicky „stále zelený“) je píseň, která zůstává oblíbená po mnoho let.
- "za Dědu Mráze" (v. 2): Děda Mráz je ruská obdoba Santa Clause; za komunismu ho u nás oficiálně prosazovali místo Ježíška.

### jinetonebude — Jiné to nebude

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1; R2, line 1; final verse, line 1 | `děkuju ti osude` | vocative: `děkuju ti, osude,` (R1 also lacks a comma after `nebude`) | comma |
| v. 3, line 1 | `postavme se kamarádi do lajny` | vocative: `postavme se, kamarádi, do lajny` | comma |
| final verse, line 1 | `Jiný to, nebude` | the comma after `to` is not in R1/R2; maybe deliberate for the `finýto` pun, compare with a recording | check |

Footnote candidates:
- "finýto" (final verse): Finito je italsky „skončeno, konec“.

### johnnybgoode — Johnny B. Goode

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `whill hear you play` | `will` | typo |
| v. 3, line 6 | `Sayin' "Johnny B. Goode` | comma at the end of the previous line followed by a capital: `sayin'` | comma |
| v. 2, line 6; v. 3, line 6 | `"oh, my but`; `"Johnny B. Goode tonight"` | straight `"` quotes; other English songs use `\enquote{...}` | consistency |

Existing footnote with a language error:
- second footnote (v. 1, `country boy`): in „aby zajistil, že bude možné ji hrát v rádiu“ the pronoun `ji` has no antecedent (the sentence talks about `slova`); e.g. „…slova změnil, aby píseň mohla hrát rádia.“

### jsemvasniva — Jsem vášnivá

Footnote candidates:
- "žejdlík" (2nd verse): Žejdlík je stará česká míra objemu nápojů, také název pro sklenici nebo korbel této velikosti.
- "Karakum" (2nd verse): Karakum je velká písečná poušť ve Střední Asii, převážně v Turkmenistánu.
- "karfiol" (2nd verse): Karfiol je rakouské a slovenské slovo pro květák.

### katce — Katce

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 4 | `zda-li půjde to` | `zdali` (one word, no hyphen) | typo |
| v. 2, line 8 | `tak pro ho naddělávat?` | `naddělávat` has a doubled `d` and `pro ho` does not make sense; compare with a recording | check |
| v. 3, line 3 | `obrace, či hladce` | `obrace či hladce` | comma |

Footnote candidates:
- "u Svazarmu" (v. 1): Svazarm (Svaz pro spolupráci s armádou) byla za komunismu branná organizace, kde se dalo věnovat i parašutismu, létání nebo střelbě.
- "obrace, či hladce" (v. 3): Hladce a obrace jsou dva základní druhy ok při pletení.
- "kmán" (v. 1): Kmán je obyčejný, nevýznamný člověk, chudák.

### kayandra — Kayandra

Footnote candidates:
- "ambry" (R, line 3): Ambra je vzácná vonná látka z trávicího ústrojí vorvaňů, kterou moře vyplavuje na břeh; dříve se používala v parfumerii.

### kdejsou — Kde jsou?

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Sedíš tu tiše, jako pěna,` | `Sedíš tu tiše jako pěna,` (no comma before a comparison without a verb) | comma |

### kdonaplninebe — Kdo naplní nebe

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `na více méně truchlivou show` | `na víceméně truchlivou show` | typo |
| v. 1, line 3 | `Jó vobavy mívám` | `Jó, vobavy mívám` (as `Jó, v matraci…`, `Jó, hlavu…`) | comma |
| v. 2, line 3 | `Jó hlavu si lámu` | `Jó, hlavu si lámu` (as v. 2, line 2 and the coda) | consistency |
| R, line 1 | `\chord{F\kk\7m}` | `\chord{F\kk m\7}` (F♯m7; the same place in the coda has `F\kk m`) | chord |
| R, line 5 | `zpěvačka ber, kde ber` | ? — "zpěvačka" does not fit the sentence (the singer is "jako jsem já"); compare with the recording | check |

Footnote candidates:
- "kmán" (R, line 5): Kmán je hovorově obyčejný, prostý člověk, původně řadový voják.

### kdovicobudepak — Kdo ví, co bude pak

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, lines 1 and 4; v. 5, line 1 | `zda-li` (3×) | `zdali` | typo |

Footnote candidates:
- "vích" (v. 2, line 4): Vích je věchet, svazek slámy; hoří rychle a jasně.

### kdybybylamorava — Kdyby byla Morava

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Kdyby byla Morava jako je Slezsko,` | `Kdyby byla Morava, jako je Slezsko,` (as v. 2–4) | consistency |

### kdybytadybylatakovapanenka — Kdyby tady byla taková panenka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1–2 | `která by mě chtěla.}` / `\rep{Která by mě chtěla,` | `která by mě chtěla,}` / `\rep{která by mě chtěla,` (the sentence continues; v. 2–5 end line 1 with a comma) | comma |
| v. 4, line 2 / v. 5, line 1 | `žebřík udělati až k nebeské výši` / `žebřík udělati, až k nebeské výši,` | the same punctuation in both | consistency |

### kdyzjevprazehic — Když je v Praze hic

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `v Praze čtyři - Podolí` | `v Praze čtyři -- Podolí` (hyphen used as a dash) | comma |
| v. 2, line 7 | `má milá je v dobré míře` | ? — the phrase makes little sense; compare with the recording | check |

### kdyzjsembylchlapecmalej — Když jsem byl chlapec malej

Footnote candidates:
- "šest stop a palců pět" (v. 2, line 1): Stopa (asi 30,5 cm) a palec (2,54 cm) jsou anglosaské míry délky; šest stop a pět palců je asi 196 cm.

### kdyzmebralizavojaka — Když mě brali za vojáka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 7, line 2 | `nashledanou pane Fráňo Šrámku,` | `na shledanou, pane Fráňo Šrámku,` | typo |
| v. 7, lines 2–3 | `la, la, la,\\ Jakpak se vám líbila` | `la, la, la.\\ Jakpak se vám líbila` (comma followed by a capital) | comma |

Footnote candidates:
- "Fráňo Šrámku" (v. 7): Fráňa Šrámek (1877–1952) byl český básník a spisovatel, autor protiválečných a antimilitaristických veršů (sbírka Modrý a rudý).
- "kvartýr" (v. 6): Kvartýr je zastarale byt, ubytování (z němčiny).

### kdyznapavoukasedneblues — Když na pavouka sedne blues

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, lines 3–4 | `pokud jsme mu dali\\ a zase je to` | `pokud jsme mu dali,\\ a zase je to` (comma closing the subordinate clause) | comma |
| v. 4, line 5 | `aspoň jednu prosadit.` | ? — every other verse repeats its 4th line word for word (here `aspoň jednu prodat`); check whether the change is deliberate | check |

### kdyzprijdouchvile — Když přijdou chvíle

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Když přijdou chvíle jaký znáš,` | `Když přijdou chvíle, jaký znáš,` | comma |

### kdyzsemselzhradista — Když sem šel z Hradišťa

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Potkala mě neznala mě` | `Potkala mě, neznala mě,` | comma |

### kedsomisielzrana — Keď som išiel zrána

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `A né tací drevěnci, a ne tací drevěnci` | the same form both times (`né` or `ne`) | consistency |

Footnote candidates:
- "gazda" (v. 3): Gazda je na Valašsku a na Slovensku sedlák, hospodář.
- "kosírky" (v. 2): Kosírek je malý zahnutý nožík (žabikuch), který chlapci nosívali u sebe.

### killingmesoftlywithhissong — Killing Me Softly with His Song

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `sang a good song I heard he had a style` | `sang a good song, I heard he had a style` | comma |

### kluciklucisklukama — Kluci kluci s klukama

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 1 | `Děda s dědou v šenku hačaj'` | ? — "hačaj'" is not a known word; compare with the recording | check |
| v. 6, line 2 | `do kavárny Slávie` | `do kavárny Slavie`? — the café is called Slavia; check whether the long "á" is sung deliberately | check |

Footnote candidates:
- "šenku" (v. 6): Šenk je zastarale výčep, hospoda.
- "žejdlík" (v. 6): Žejdlík je stará míra objemu, asi půl litru; tak se říkalo i sklenici na pivo.

### koberecek — Kobereček

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `No, eště aby ne - dyť` | `No, eště aby ne -- dyť` (hyphen used as a dash) | comma |
| v. 2, line 3 | `jo je fakt, že na youtubu` | `jo, je fakt, že na YouTubu` | typo |
| B, line 1 | `Odbila hodina h` | `Odbila hodina H` | typo |
| R2, line 3 | `A to co sem tu před tím říkal beru zpět` | `A to, co sem tu předtím říkal, beru zpět` | comma |

### kockanaokne — Kočka na okně

| Where | Now | Should be | Kind |
|---|---|---|---|
| 2nd verse, line 4 | `na okně seděla kočka venku zpíval kos.` | `na okně seděla kočka, venku zpíval kos.` | comma |

### kocourseschoulilnatvujklin — Kocour se schoulil na tvůj klín

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `na tvůj klín u nohou spí ti dalmatin` | `na tvůj klín, u nohou spí ti dalmatin` | comma |
| v. 1, line 2 | `co zdobí banku i sama noc` | `co zdobí banku, i sama noc` | comma |
| v. 3, lines 2–3 | `by tvoje slova musel slyšet\\ vždyť voláš` | `…musel slyšet,\\ vždyť voláš` | comma |

Footnote candidates:
- "Jonáš ve velrybím břiše" (v. 3): Jonáš je biblický prorok, kterého spolkla velká ryba (v lidové tradici velryba); v jejím břiše strávil tři dny a tři noci.

### kolobezka — Koloběžka

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1 | `že nás pěší, pěší pěší` | `že nás pěší, pěší, pěší` (as `těší, těší, těší`) | comma |

Footnote candidates:
- "octan hlinitý" (v. 2): Octan hlinitý je roztok, který se používá na chladivé obklady při otocích a pohmožděninách.

### kovbojuvnarek — Kovbojův nářek

Footnote candidates:
- "Laredo" (v. 1): Laredo je město v Texasu na hranici s Mexikem.

### krajinaposedlatmou — Krajina posedlá tmou

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 2–3 | `navěky sám.\\ Kde místo úsměvů tvých, čeká` | `navěky sám,\\ kde místo úsměvů tvých čeká` (the "kde" clause continues the sentence; no comma between subject and verb) | comma |

### kratkypopisleta — Krátký popis léta

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1 / R2 | two chorus blocks with identical text (they differ only in chords on line 4) | ? — check whether one chorus (sung twice) was meant; `\cue{R2}` could then point to it | check |

### krutavalka — Krutá válka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 4 | `Pojď lásko má.` | `Pojď, lásko má.` | comma |

### kuptesihrebeny — Kupte si hřebeny

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, lines 3–4 | `jež pod ní stáli\\ a z dálky` | `jež pod ní stáli,\\ a z dálky` | comma |
| R, line 4 | `zpěv internacionály` | `zpěv Internacionály` (name of the anthem) | typo |
| v. 2, lines 3–4 | `zahlédneš červotoče\\ v krajině pavouků` | `zahlédneš červotoče,\\ v krajině pavouků` | comma |
| v. 3, lines 1–2 | `srdce od inkoustu\\ proroci mizerní,` | `srdce od inkoustu,\\ proroci mizerní,` (vocative) | comma |
| v. 3, line 3 | `jdem, jako stáda chroustů,` | `jdem jako stáda chroustů,` | comma |

Footnote candidates:
- "Internacionály" (R): Internacionála je píseň, která se stala hymnou mezinárodního dělnického, socialistického a komunistického hnutí.
- "hodokvasy" (v. 1): Hodokvas je bohatá slavnostní hostina.
- "žold" (v. 3): Žold je plat vojáka, zvláště žoldnéře.
- "džberu" (v. 2): Džber je dřevěná nádoba s uchy, podobná vědru.

### labamba — La Bamba

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `una poca e gracia` | `una poca de gracia` (as line 3) | typo |
| v. 1, line 3 | `arriba y arr\chord{D}riba` | `arriba y ar\chord{D}riba` (the split gives "arrriba") | typo |
| whole song | `sere`, `ire`, `capitan`, `ademas`, `tu no eres`, `ni tu ni el` | `seré`, `iré`, `capitán`, `además`, `tú no eres`, `ni tú ni él` (Spanish accents missing) | typo |

### lacinyvino — Laciný víno

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, v. 4, line 1; v. 2, line 1 | `Po noci krátké a po milování,` / `Po noci plné cigaret kouře,` | without the final comma (an adverbial phrase, not a clause) | comma |

### ladovskazima — Ladovská zima

| Where | Now | Should be | Kind |
|---|---|---|---|
| recitation, verse "Pendolino…", line 2 | `Ti to jisti z dalky - zalezli` | `Ti to jisti z dalky -- zalezli` (hyphen used as a dash) | comma |

Footnote candidates:
- "pan Lada" (v. 1): Josef Lada (1887–1957) byl český malíř a ilustrátor, proslulý obrázky zasněžené vesnice a ilustracemi ke Švejkovi.
- "Aralky" (recitation): Aralka je hovorově čerpací stanice firmy Aral.
- "cyp" (recitation): Cyp je ostravsky hlupák, pitomec.

### ladycarneval — Lady Carneval

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `teď sháním věno, vám, lady Carneval.` | `teď sháním věno vám, lady Carneval.` | comma |
| v. 2, line 3 | `Já kdysi kartám vášnivě podlíhal,` | `podléhal`? — the standard form is "podléhal"; check whether "podlíhal" is sung | check |

Footnote candidates:
- "kamaších" (R): Kamaše jsou látkové nebo kožené návleky přes svršek boty a kotník.

### laskajevytah — Láska je výtah

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `jindy zazs dělá skoky` | `jindy zas dělá skoky` | typo |
| C, lines 2–3 | `v duchu si říkám, že by?` (no `\\`) `Láska je výtah…` | `\\` missing at the end of line 2; the two lines run together | structure |
| C, line 2 | `láska je všude i zde,` | `láska je všude, i zde,` (as R2) | consistency |

### lasko — Lásko!

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `a potom po dekou sníme` | `a potom pod dekou sníme` | typo |

Footnote candidates:
- "matróny" (v. 3): Matróna je starší, vážená a důstojná žena.
- "kavalce" (v. 3): Kavalec je jednoduché tvrdé lůžko, pryčna (třeba v kasárnách).

### laskomajastunu — Lásko má, já stůňu

Footnote candidates:
- "stůňu" (title, R): Stůňu znamená „jsem nemocný“ (od slovesa stonat); tady trpím láskou.

### laughingontheoutside — Laughing on the Outside

| Where | Now | Should be | Kind |
|---|---|---|---|
| subtitle | `Ze seriálu The End of the F***ing World` | `ze seriálu …` (all other subtitles start lowercase: `z pohádky…`, `ze seriálu M*A*S*H`) | consistency |

### layla — Layla

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `running and hiding much to long` | `much too long` | typo |
| v. 3, line 3 | `Please, don't say, we'll never find a way` | `Please don't say we'll never find a way` | comma |

### leavingonajetplane — Leaving on a Jet Plane

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 6 | `already I'm so lonsome` | `lonesome` | typo |
| v. 3, lines 5–6 | `when I wont have to leave alone`, `I wont have to say` | `won't` (2×) | typo |

### letadozravani — Léta dozrávání

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `když nevěděl jsem kudy dál` | `když nevěděl jsem, kudy dál` | comma |
| v. 2, line 1 | `Dva roky na to --` | `Dva roky nato --` | typo |
| v. 3, line 5 | `Čekal jsem zdali přítel` | `Čekal jsem, zdali přítel` | comma |
| v. 4, line 3 | `A proto kdo si neví rady,ten` | `A proto, kdo si neví rady, ten` (missing space and comma) | typo |
| v. 4, lines 5–6 | `jak to račte znát.}\\ to říká` | `jak to račte znát,}\\ to říká` (as line 1: `stěžuju si,}`) | comma |
| v. 4, line 5 | `Život je pro mě obnošená vesta` | `pro mne` (as v. 1, line 1 and v. 4, line 1) | consistency |

Footnote candidates:
- "utrejchu" (v. 1): Utrejch je lidově jed, zvláště arzenik.
- "cukrkandle" (v. 2): Cukrkandl je kandovaný cukr ve velkých krystalech.

### letelybacily — Letěly bacily

Footnote candidates:
- "Das ganze tschechische Volk ist eine Simulantenbande" (v. 1–3): Německy „Celý český národ je banda simulantů“; výrok vojenského lékaře z Haškova Švejka.
- "s Livií" (v. 3): Livia Klausová, manželka tehdejšího prezidenta Václava Klause.
- "ve Špindlu" (v. 3): Špindl je hovorově Špindlerův Mlýn, horské středisko v Krkonoších.

### letitbe — Let It Be

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1; v. 3, line 3 | `mother Mary` | `Mother Mary` | typo |
| v. 2, line 1 | `the broken hearted people` | `the broken-hearted people` | typo |
| v. 2, line 3; v. 3, line 1 | `a chance, that they will see`; `a light, that shines on me` | no comma before "that" | comma |

### letniromance — Letní romance

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–4 | `lid za oknem volá sláva\\ A ona` | `…volá sláva.\\ A ona` (or lowercase `a ona`) | comma |

Footnote candidates:
- "kameje" (v. 2): Kamej je šperk s vyřezávaným reliéfem (často ženské hlavy) z polodrahokamu nebo mušle.

### letniukolebavka — Letní ukolébavka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–4 | `táta tě nedá\\ tak synáčku neplač` | `táta tě nedá,\\ tak, synáčku, neplač` | comma |

### letosmonikou — Léto s Monikou

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `kdy jsem nemohl spát\\` | `kdy jsem nemohl spát,\\` (as v. 6) | consistency |
| v. 3, line 2 | `řek' jsem jestli smím` | `řek' jsem, jestli smím` | comma |
| v. 8, line 1 | `Prostěž, a tak dál` | ? — "Prostěž" is not a word; compare with the recording | check |

### litaliano — L'Italiano

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `sempre ne la mano destra` | `sempre nella mano destra` | typo |
| v. 1, line 3 | `con I tuoi artisti` | `con i tuoi artisti` | typo |
| v. 1, line 4 | `Con la canzoni, … con piu done` | `Con le canzoni, … con più donne` | typo |
| v. 1, line 5; v. 2, line 5 | `con gli occhi pieni malicoMnia` (`malico\chord{…}nia`) | `con gli occhi pieni di malinconia` | typo |
| v. 2, line 5 | `Buongirno` | `Buongiorno` | typo |
| v. 2, lines 2–4 | `sul blue`, `col caffe ristretto`, `giu di carrozzeria` | `sul blu`, `caffè`, `giù` | typo |
| R, line 3 | `Lasciate mi cantare` | `Lasciatemi cantare` (as lines 1–2) | consistency |

### livingnextdoortoalice — Living Next Door To Alice

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `rushed to the window and look outside` | `and looked outside` | typo |

### lojzaaliza — Lojza a Líza

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, lines 1–2 | `\uv{Lojzo? Hej, Lojzo!}\uv{Ano, Lízinko.}` (also `\uv{Dojdeš pro vodu?}\uv{Už běžím.}`) | a space between the two quotations | typo |
| v. 11 | `A čím ji mám sbrousit` | `nabrousit`? (v. 10: `Tak ji nabrus`); "sbrousit" means to grind something away | check |

### lokomotiva — Lokomotiva

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Pokaždé když tě vidím` | `Pokaždé, když tě vidím` | comma |
| v. 3, line 4 | `já to každěj večer spláchnu` | `každej večer` | typo |

### lonelystranger — Lonely Stranger

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `'Cause I'm lonely stranger here` | `'Cause I'm a lonely stranger here`? — article missing; compare with the recording | check |

### macpherson — MacPherson

Footnote candidates:
- "MacPherson" (v. 2): James MacPherson byl skotský psanec a houslista, oběšený roku 1700; podle pověsti před popravou zahrál na housle a pak je rozlomil.

### magdalena — Magdaléna

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, lines 2–3 | `Magdaléno, tvoje vlasy,\\ leží pod mou postelí` | `Magdaléno, tvoje vlasy\\ leží…` (no comma between subject and verb) | comma |
| v. 1–3, last line | `nenech se, prosit se dál, nenech se` | ? — the comma splits "nenech se prosit"; check the wording/punctuation against the recording | check |

### majak — Maják

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `já tu jinem lodím světlo dávám` | `já tu jiným lodím` (or colloquial `jinejm`) | typo |

### maleceskeblues — Malé české blues

Footnote candidates:
- "Topolanek" (v. 6): Mirek Topolánek byl v letech 2006–2009 předsedou vlády ČR.

### malujzaseobrazky — Maluj zase obrázky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `dva hrníčky čtyři talíře` | `dva hrníčky, čtyři talíře` | comma |
| R3, line 1 | `Ať si auto s garáží kdo chce odnese.` | `Ať si auto s garáží, kdo chce, odnese.` | comma |
| R3, line 4 | `nepřemění v vzpomínky` | `nepřemění ve vzpomínky` | typo |

Footnote candidates:
- "Polárky" (R1, rec.): Polárka byla oblíbená zmrzlina v oplatkách z doby socialismu.
- "do Šárky" (R1, R3): Divoká Šárka je přírodní park na okraji Prahy.
- "empíru" (R2): Empír je umělecký sloh z doby Napoleona; tady nábytek v tomto stylu.
- "brokátu" (v. 3): Brokát je těžká drahá látka se vzorem, často protkaná zlatými nebo stříbrnými nitěmi.
- "diapozitivy" (rec.): Diapozitiv je fotografie na průhledném filmu, která se promítala na plátno.

### mamincinpernik — Maminčin perník

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `ještě, že tu není` | `ještě že tu není` | comma |

### mamjizvunartu — Mám jizvu na rtu

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `nosím Ventinol na potíže` | `Ventolin`? — the inhaler is called Ventolin; compare with the recording | check |
| R, line 2 | `když při mě stál` | `když při mně stál` | typo |
| v. 4, line 1 | `četl jsem si ruskou vezi L'Humanité` | `ruskou verzi` | typo |
| v. 5, line 1 | `ale já lásko má, stále stejně` | `ale já, lásko má, stále stejně` | comma |
| v. 5, line 2 | `když zvědáš prst` | `když zvedáš prst` | typo |

Footnote candidates:
- "talónu" (v. 4): Talón jsou v karetních hrách (třeba v mariáši) odložené karty, které se nehrají.

### mammamia — Mamma Mia

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–4 | `will I ever learn?` (no `\\`) `I don't know how` | `\\` missing at the end of line 3; the two lines run together (in v. 2 they are separate) | structure |
| after v. 2 | two more `\chorus[2]` blocks | the third chorus (`even if I say, bye bye`) should be `\chorus[3]`; the fourth repeats R1 word for word (could be `\cue{R1}`); with two R2 blocks the final `\cue{R2}` is ambiguous | structure |

### mamosvazmimujranec — Mámo, svaž mi můj ranec

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 1 | `ať vše, co potřebuje český lev má` | `ať vše, co potřebuje, český lev má` | comma |

Footnote candidates:
- "od Pinkasů" (R): U Pinkasů je známá stará pivnice v centru Prahy.
- "na galeje" (v. 3): Galeje byly trest veslování na válečných lodích (galérách); přeneseně těžká nucená práce.
- "Opodeldok" (v. 4): Opodeldok je mast z mýdla, kafru a lihu proti revmatu a bolestem kloubů.
- "v místním konzumu" (v. 4): Konzum byla družstevní prodejna potravin a smíšeného zboží.

### mamprimaden — Mám príma den

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Mám príma den, a oči pro dívky,` | `Mám príma den a oči pro dívky,` | comma |

### margot — Margot

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1–4, lines 3–4 | `tři chasníci v koši…` / `třetí zůstal, v koši…`; `košili\\` (v. 1) / `košili,\\` (v. 2–4); `pere plínky, jen tak` (v. 4) / `na zadnice jen tak` (v. 2) | the same punctuation of the refrain in all verses | consistency |

### marieklus — Marie

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `tak Marie, co ti je?` | `tak, Marie, co ti je?` | comma |
| v. 5, line 1 | `Copak nemůže být … kde není nikdo nic dlužen.` | `…nic dlužen?` (a question) | comma |

### marienavarova — Marie

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `ta co tu bydlí` | `ta, co tu bydlí` (as v. 4 and v. 5) | comma |

Footnote candidates:
- "herbatka" (v. 4): Herbatka je polsky čaj (Opole je město v Polsku).
- "moudivláček" (v. 2): Moudivláček lužní je drobný pěvec, který staví zavěšená vakovitá hnízda z rostlinného chmýří.

### marjankomarjanko — Marjánko, Marjánko

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Marjánko, marjánko, Marjánko` | `Marjánko, Marjánko, Marjánko` | typo |

### maschutmajoranky — Máš chuť majoránky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `A tak aniž vím, zda` | `A tak, aniž vím, zda` | comma |
| v. 2, lines 2–3 | `vstříc.\\ něčeho mám víc` | `vstříc.\\ Něčeho mám víc` (period followed by lowercase) | comma |

### masirujunafrancuza — Mašírujú na Francúza

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1–2 | `aby poznal co je hrůza`; `aby poznal co je to` | `aby poznal, co je…` | comma |
| v. 3, lines 1 and 3 | `Až mi spadne bude důle` | `Až mi spadne, bude důle` | comma |

### mecvrucemam — Meč v ruce mám

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 vs R and v. 2–3 | `Zpívám a meč svůj` vs `Zpívám, a meč svůj` | the same punctuation everywhere | consistency |

### medicinman — Medicinman

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `tak dej tu ruku s kvéru` | `z kvéru`? — "s" + genitive is archaic; check | check |
| v. 2, line 2 | `medicinman a mé distinct show` | ? — "distinct show" does not make sense here; compare with the recording | check |
| R2, line 5 | `Děláme co umíme` | `Děláme, co umíme` | comma |

Footnote candidates:
- "kvéru" (v. 1): Kvér je hovorově puška (z němčiny).
- "prospektor" (v. 2): Prospektor je hledač nalezišť zlata a jiných nerostů.
- "dryáků" (R2): Dryák je zázračný lék podomních prodavačů, ve skutečnosti bezcenný přípravek.

### melanaocichbryle — Měla na očích brýle

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `Říkala jeď dál a přidej plyn,` | `Říkala: jeď dál a přidej plyn,` | comma |
| v. 2, line 1 | `Dneska, den, co den, jezdím` | `Dneska den co den jezdím` (fixed phrase like "večer co večer") | comma |

### mezihorami — Mezi horami

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `miesto \chord{Dm}jele \chord{Gm}ňa` | `jele\chord{Gm}ňa` (the space splits "jeleňa") | typo |
| v. 4, line 2 | `\rep{hned na hrob padla` | `\rep{Hned na hrob padla` (line 1 ends with a period) | comma |

### mezinarodni — Mezinárodní

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `když v tom najednou` | `když vtom najednou` | typo |

### mikymauz — Mikymauz

Footnote candidates:
- "Don Quijote … Rosinantu" (v. 2): Don Quijote je „rytíř smutné postavy“ z románu Miguela de Cervantese; Rosinanta je jeho vyzáblá kobyla.
- "širočinou" (v. 4): Širočina je tesařská sekera se širokým ostřím.

### minulost — Minulost

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `kteří tě vozili před léty dávno už nežijí` | `…před léty, dávno už nežijí` | comma |
| v. 4, line 2 | `včera a předvčírem musíš dojíst dnes` | `včera a předvčírem, musíš dojíst dnes` | comma |
| v. 5, line 2 | `ti, kteří byli a ti, kteří už minuli` | `ti, kteří byli, a ti, kteří už minuli` | comma |

Footnote candidates:
- "jak pionýr" (v. 3): Pionýr byl člen socialistické dětské organizace Pionýr; pionýři nosili červené šátky, odtud přirovnání k červeným tramvajím.

### mlecnybar — Mléčný bar

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `to je nezdravý \rec{přátelé,}` | `to je nezdravý, \rec{přátelé,}` (vocative) | comma |

### mobilizace — Mobilizace

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `už to pozoruji ve obálce` | `už to pozoruji v obálce` | typo |

### montgomery — Montgomery

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Déšť ti holka smáčel vlasy` | `Déšť ti, holka, smáčel vlasy` | comma |

Footnote candidates:
- "Montgomery" (R): Montgomery je město v Alabamě; v roce 1861 bylo prvním hlavním městem jižních států (Konfederace) za americké občanské války.
- "eskadrony" (R): Eskadrona je jezdecká vojenská jednotka.
- "růž" (R): Růž je líčidlo na tváře nebo rty.

### moskevskavirtualka — Moskevská virtuálka

Footnote candidates:
- "dasvidaňa" (v. 3): Rusky „na shledanou“.

### mosty — Mosty

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, lines 2–3 | `jsem na tom líp,\\ než ten, kdo` | `jsem na tom líp\\ než ten, kdo` | comma |

### mravencivkredenci — Mravenci v kredenci

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. a, line 3 | `Lezou mi sem z venku` | `Lezou mi sem zvenku` | typo |
| v. b, lines 3–4 | `vše, co k žití mám\\ já s mravenci` | `vše, co k žití mám,\\ já s mravenci` | comma |

Footnote candidates:
- "lkát" (v. a): Lkát znamená naříkat, bědovat.

### muzikanticodelate — Muzikanti, co děláte?

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `aj máte husle a nehráte, aj, máte husle` | the same punctuation in both halves | consistency |

Footnote candidates:
- "dróžičky" (v. 2): Dróžičky jsou družičky, dívky doprovázející nevěstu na svatbě.
- "cimbále" (v. 3): Cimbál je strunný nástroj, na který se hraje paličkami; je typický pro moravskou lidovou muziku.

### muzinejvicslusisolo — Muži nejvíc sluší sólo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, lines 1–2 | `připomíná requiem\\ za takových okolností` | `připomíná requiem,\\ za takových okolností` | comma |
| R, line 1 | `sólo, v bitvě, jako u plotny,` | `sólo, v bitvě jako u plotny,` | comma |

Footnote candidates:
- "fábor" (v. 1): Fábor je barevná ozdobná stuha.
- "requiem" (v. 2): Requiem je zádušní mše za zemřelé nebo hudební skladba k ní.
- "Kain a nebo Ábel" (v. 6): Kain a Ábel jsou bibličtí bratři, synové Adama a Evy; Kain ze závisti Ábela zabil.

### nacekane — Na čekané

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `jakoby drápky na dveře škrábaly` | `jako by drápky na dveře škrábaly` (srovnávací spojka „jako by“ se píše zvlášť) | typo |
| v. 4, line 4 | `a láska nekvete, jó nekvete.` | `a láska nekvete, jó, nekvete.` | comma |

### nacopojdemdomov — Na čo pôjdem domov

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Něchala ma žena, s tromi malými děťmi doma.` | `Něchala ma žena s tromi malými děťmi doma.` (stejně jako ř. 2 téže sloky) | consistency |

### nadejilaskouavirou — Nadějí, láskou a vírou

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1–2 | `nadějí láskou a vírou` (2×) | `nadějí, láskou a vírou` (jako na začátku ř. 1 a v názvu) | consistency |
| v. 3, line 2 | `jenom gen, kdo v pravdu věří` | `jenom ten, kdo v pravdu věří` | typo |

### nahorachstudenky — Na horách studénky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Na horách studénky.` | `Na horách studénky,` (věta pokračuje dalším řádkem) | comma |
| v. 2, line 1–2 | `Ony mně nalejú, a platby neberú.` | `Ony mně nalejú a platby neberú.` | comma |

### nahoteluvolomouci — Na hotelu v Olomouci

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 3 | `To se může - líbám přece` | `To se může -- líbám přece` | comma |

### namornik — Námořník

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `a na tvou lásku sotva vzpomíná.` | `a na tvou lásku sotva vzpomíná?` (sloka je otázka: „A co když…, co když…“) | comma |

### namsestalonecoprekrasneho — Nám se stalo něco překrásného

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `nešťastného\chord{Am}\chord{F}zamilovala` | `nešťastného, \chord{Am}\chord{F}zamilovala` (chybí čárka i mezera, slova se slijí; srov. v. 2) | typo |

### nancymulligan — Nancy Mulligan

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `twenty-two grand kids` | `twenty-two grandkids` | typo |
| v. 1, line 3 | `in that house, that your brother bought ya` | `in that house that your brother bought ya` | comma |
| v. 3, line 3 | `before the moment, that I saw her` | `before the moment that I saw her` | comma |
| v. 5, line 3 | `now we're sat by fire` | `now we're sat by the fire`? (chybí člen; ověřit s nahrávkou) | check |
| solo, line 2 | `di da-da-da-da-da di-da\chord{F}di` | `di-da-\chord{F}di` (jako v ř. 1; teď se vysází „di-dadi“) | consistency |

Footnote candidates:
- "Guy's" (v. 3): Guy's Hospital je velká nemocnice v Londýně; za druhé světové války tam ošetřovali i vojáky.

### napradedusnezi — Na Pradědu sněží

Footnote candidates:
- "Dalajlámou" (v. 3): Dalajlama je duchovní vůdce tibetských buddhistů; současný, čtrnáctý dalajlama žije od roku 1959 v exilu v Indii.

### narozloucenimypoteseni — Na rozloučení, mý potěšení

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `pujč mi pistolku` | `půjč mi pistolku`? (nejspíš chybí kroužek; pokud jde o záměrný nářeční zápis, ponechat) | check |

### nashledanoukrokodyle — Nashledanou, krokodýle

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1–2 | `Když po trafu vidím děvče svoje` | ? „po trafu“ nedává smysl, ověřit s nahrávkou | check |
| v. 3, line 2 | `byla to má první láska s kterou` | `byla to má první láska, s kterou` (jako v ř. 1) | consistency |

### nashville — Nashville

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 2 | `říká \uv{Já jsem fotr bluegrassu` | `říká: \uv{Já jsem fotr bluegrassu` | comma |

Footnote candidates:
- "v Opeře grand show" (v. 2): Narážka na Grand Ole Opry, slavný koncertní sál a rozhlasový pořad country hudby v Nashvillu.
- "Monroe Billy" / "Monroe Bill" (v. 6, 8): Bill Monroe byl americký mandolinista a zpěvák, zakladatel hudebního stylu bluegrass, proto se mu říká „otec bluegrassu“.

### natechpanskychlukach — Na těch panských lukách

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Na těch panských lukách, našel jsem já dukát.` | `Na těch panských lukách našel jsem já dukát.` | comma |

Footnote candidates:
- "denice" (v. 4): Denice (jitřenka) je planeta Venuše, když jasně svítí ráno na východě před východem Slunce.

### nausniceztresni — Náušnice z třešní

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `češu třešně ve stoje` | `češu třešně vestoje` (jako v. 1 a v. 3) | consistency |

### navode — Na vodě

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `je častějc na dně nežli za vodou` | `… nežli za vodou,` (řádek končí bez interpunkce, další začíná „nejspíš“) | comma |
| v. 2, line 1 | `Nežít snadně podle cizích návodů` | `snadno`? („snadně“ je neobvyklý tvar; ověřit s nahrávkou) | check |
| v. 3, line 1 | `po boku vaší jachtě` | `po boku vaší jachty`? (gramaticky genitiv; možná kvůli rýmu s „chtěl“, ověřit) | check |
| v. 4, line 3 | `rychlostí těch uzlů, se teď vzdaluju zlu` | `rychlostí těch uzlů se teď vzdaluju zlu` | comma |

### nebenazemi — Nebe na zemi

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Pro toho, kdo chce žít je na světě plno krás` | `Pro toho, kdo chce žít, je na světě plno krás` | comma |
| v. 3, line 1 | `záleží kdy přijde čas` | `záleží, kdy přijde čas` | comma |

Footnote candidates:
- "Nirvanu" (v. 1): Nirvána je v buddhismu a hinduismu stav dokonalého klidu a vysvobození z koloběhu znovuzrozování, tedy jakési „nebe“ těchto náboženství.

### necoolasce — Něco o lásce

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. a (1.), line 3 | `Bydlí v něm nechci říkat víla, ale co na tom` | `Bydlí v něm, nechci říkat víla, ale co na tom` | comma |
| v. b (2. výskyt), line 4 | `budou stejně špatně, jako my.` | `budou stejně špatně jako my.` | comma |

### nemusibejt — Nemusí bejt

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Cheesburgery` | `Cheeseburgery` | typo |
| v. 3, line 1 | `\chord{Am}kama\chord{\dots}rád` | ? `\chord{\dots}` není akord (stejný zápis je i ve wewillrockyou.tex, takže možná záměr; ověřit) | chord |
| v. 3, line 4 | `že i kdy si stěžuju` | `že i když si stěžuju` | typo |

### nenivsechnoparada — Není všechno paráda

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. b (2. výskyt), line 1–2 | `svítil jsem si sirkou, na zvonkový štítek` | `svítil jsem si sirkou na zvonkový štítek` | comma |
| poslední sloka | `\vers[b]{Není všechno paráda, co dělám,` | `\vers[a]`? (text má stavbu sloky a: „Není všechno paráda, co …“) | structure |

### nepijjanonepijvodu — Nepij, Jano, nepij vodu

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `\chord{F}ví\chord{Dm} na` | `\chord{F}ví\chord{Dm}na` (mezera rozdělí slovo „vína“) | typo |
| v. 3, line 1 | `Keď nepiješ hlava bolí, jak vypiješ hlava horí` | `Keď nepiješ, hlava bolí, jak vypiješ, hlava horí` | comma |
| v. 4, line 1 | `Naša maja bledé léce` | ? „maja“ nedává smysl (snad „mamka“ nebo „žena“); ověřit | check |
| v. 9, line 1–2 | `ťažké žíti\\` … `prázdné truhly, žigle}` | `ťažké žíti,\\` … `prázdné truhly, žigle.}` (chybí čárka na konci ř. 1 a tečka na konci sloky, ostatní sloky je mají) | comma |
| v. 18, line 1 | `kúpím zvonček zavesím ti` | `kúpím zvonček, zavesím ti` | comma |

Footnote candidates:
- "Lopenické vršky" (v. 15): Lopeník je hora v Bílých Karpatech na moravsko-slovenské hranici.

### netusim — Netuším

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `já vás kdyžtak doplním` | `já Vás kdyžtak doplním` (jinde v písni vždy „Vám/Vámi“ s velkým V) | consistency |
| R, line 3 a 4 | `Ne, ne já netuším` / `Ne, ne já nemám šajn` | `Ne, ne, já netuším` / `Ne, ne, já nemám šajn` | comma |

### nictolikneboli — Nic tolik nebolí

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3–4 | `se snáší,` / `Nic tolik nebolí` | `se snáší.` (nebo malé „nic“; čárka následovaná velkým písmenem) | comma |

### noaco — No a čo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1–2 | `zostať doma!` / `myslí si` | `Myslí si` (po vykřičníku velké písmeno) | comma |
| R, line 1 | `každý si nájde voľa čo` | `každý si nájde voľačo` (slovensky jedno slovo) | typo |
| v. 2, line 1 | `to si nějaký Číňan` | `to si nejaký Číňan` (ve slovenštině není ě) | typo |
| v. 2, line 3 | `a píšu snad všetci` | `snáď`? (český tvar ve slovenském textu; ověřit, zda je záměrný) | check |
| B, line 2 | `no po pritom všetkom im uteká vlak` | `no pri tom všetkom`? („po pritom“ vypadá zkomoleně) | check |

### nobodyknowsyouwhenyouredownandout — Nobody Knows You When You're Down and Out

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `took all my friens out` | `took all my friends out` | typo |
| v. 1, line 7 | `I get my hands on a dollar again` | `If I get my hands on a dollar again`? (bez „If“ věta nedává smysl s „I'll hang on to it“) | check |
| R, line 4 | `nobody know you, when you're down and out` | `nobody knows you when you're down and out` | typo |
| coda, line 2 | `knows you, when you're down and out` | `knows you when you're down and out` (v angličtině bez čárky; stejně R ř. 4) | comma |

### noe — Noe

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 7, line 2–3 | `prej zklidni se ma\\ gore` | `prej zklidni se, ma\\ gore` (oslovení „magore“) | comma |

### nomoreauctionblockforme — No More Auction Block For Me

Footnote candidates:
- "auction block" (v. 1): Píseň amerických otroků. Auction block bylo pódium, na kterém se otroci draželi; „pint of salt“ a „peck of corn“ byly jejich skromné příděly jídla a „driver's lash“ bič dozorce.

### norwegianwood — Norwegian Wood

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2; v. 3, line 2 | `norwegian wood` | `Norwegian wood` (přídavné jméno od národa se v angličtině píše velkým) | typo |
| v. 2, line 1 | `binding my time` | `biding my time` | typo |
| R2, line 1 | `She told me, she worked in the morning` | `She told me she worked in the morning` | comma |
| v. 3, line 2 | `isn't it good norwegian wood?` | `isn't it good, Norwegian wood?` (jako ve v. 1) | consistency |

### nowhereman — Nowhere Man

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `isn't he a bit like you and me.` | `isn't he a bit like you and me?` (jako ve v. 3) | consistency |
| v. 1, line 4; v. 3, line 4 | `Nowhere man please listen` | `Nowhere man, please listen` | comma |
| v. 2, line 4 | `Nowhere man don't worry` | `Nowhere man, don't worry` | comma |
| v. 1, line 5; v. 3, line 5 | `you don't know, what you're missing` | `you don't know what you're missing` | comma |
| v. 2, line 6 | `leave it all, till somebody else` | `leave it all till somebody else` | comma |

### obladioblada — Ob-la-di Ob-la-da

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Desmond has a borrow in the market place` | `Desmond has a barrow in the market place` | typo |

Existing footnote with a language error:
- R, footnote at "brah": `it’s african for \uv{bro} - vysvětluje Paul` → `African` (velké A) a pomlčka `--` místo spojovníku `-`.

### ohsusanna — Oh, Susanna

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `a comming down the hill` | `a-coming down the hill` | typo |
| v. 2, line 4 | `I'm comming from the south` | `I'm coming from the south` | typo |

### olomouc — Olomouc

Footnote candidates:
- "u Trojice" (R): Sloup Nejsvětější Trojice na Horním náměstí v Olomouci, barokní památka zapsaná na seznamu UNESCO a oblíbené místo schůzek.

### oneofus — One Of Us

| Where | Now | Should be | Kind |
|---|---|---|---|
| subtitle | `ze seriálu Joan Of Arcadia` | `ze seriálu Joan of Arcadia` (název seriálu má malé „of“; podobně i název písně „One of Us“) | title |
| v. 1, line 1 | `what it would be?` | `what would it be?` | typo |
| v. 2, line 2 | `you waht to see` | `you want to see` | typo |
| B, line 1 | `like up to heaven all alone` | `back up to heaven all alone`? (tak je to v codě; ověřit) | consistency |
| B, line 2; coda, line 3 | `except for the pope maybe in Rome` | `except for the Pope maybe in Rome` | typo |

### orlice — Orlice

Existing footnote with a language error:
- R1, footnote at "pěvuší": `je na tomto mísně použit` → `je na tomto místě použit`.

### osmichu — O smíchu

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `a ten se smál \emph{a ten se smál, chich ouvej}` | `a ten se smál, \emph{a ten se smál, achich ouvej}` (všude jinde „achich“ a čárka před \emph) | consistency |
| v. 2, line 4 | `a už to má \emph{a už to má` | `a už to má, \emph{a už to má` (jako v R2, R3, v. 3) | consistency |
| v. 4, line 1 | `a už to maj' \emph{a už to maj'` | `a už to maj', \emph{a už to maj'` | consistency |

Footnote candidates:
- "dratví" (v. 3): Dratev je silná, smolou napuštěná nit, kterou ševci šili boty.
- "pop" (v. 3): Pop je lidové označení pravoslavného kněze.
- "šatlavě" (v. 4): Šatlava bylo městské nebo obecní vězení.

### ostravo — Ostravo

Footnote candidates:
- "atlasu" (v. 1): Atlas je lesklá hladká látka (hedvábná nebo z umělých vláken), ze které se šily slavnostní šaty.

### ourlastsummer — Our Last Summer

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `by the Eiffel tower.` | `by the Eiffel Tower.` | typo |

Footnote candidates:
- "Elysee" (v. 1): Champs-Élysées (Elysejská pole) je nejslavnější třída v Paříži, vedoucí k Vítěznému oblouku.

### outsiderwaltz — Outsider waltz

Footnote candidates:
- "třetí stání" (v. 3): Stání je jednání u soudu; „třetí stání“ je tedy už třetí soudní jednání v téže věci.

### pandoktorjanousek — Pan doktor Janoušek

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `sotva dech, a volá, marode, kde jsi?` | `sotva dech a volá: marode, kde jsi?` (případně v \uv{}) | comma |

### paneprezidente — Pane prezidente

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Pane prezidente a ještě stěžuju si` | `Pane prezidente, a ještě stěžuju si` | comma |
| v. 3, line 2 | `na hodinu s mý fabriky` | `na hodinu z mý fabriky` | typo |

Footnote candidates:
- "Klondiku" (v. 3): Klondike je oblast na Yukonu v Kanadě, kde koncem 19. století propukla zlatá horečka; „jak na Klondiku“ znamená bezohledně, bez pravidel.
- "zvonili klíčema na náměstí" (R): Narážka na sametovou revoluci v listopadu 1989, kdy lidé na demonstracích zvonili klíči na znamení, že komunistický režim končí.

### panubohudooken — Pánu Bohu do oken

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 6 | `a kdo má peníze vystaví svou mordu` | `a kdo má peníze, vystaví svou mordu` | comma |
| v. 2, line 5 | `v zemi co vyměnila hrubost za slušnost` | `v zemi, co vyměnila` | comma |
| v. 2, line 7 | `lekce planého žvanění lekce arogance` | `lekce planého žvanění, lekce arogance` | comma |
| v. 3, line 2 | `vzpomeňme jaká je po třešních stolice` | `vzpomeňme, jaká je` | comma |
| v. 3, line 6 | `než přijdou zvolil národ` | `než přijdou, zvolil národ` | comma |

Footnote candidates:
- "Poupata" (v. 1): Poupata je známý popový hit Michala Davida z 80. let 20. století.

### paradaI — Paráda I.

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Hraj si prostě na co chceš` | `Hraj si prostě, na co chceš` | comma |
| R (2. blok), line 3 | `Je to paráda s nikým se nehádat` | `Je to paráda, s nikým se nehádat` (jako v 1. bloku) | consistency |

### paradaII — Paráda II.

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 4 | `Hi-Fi už mě\chord{E}unavuje cédéčka vracím` | `Hi-Fi už mě \chord{E}unavuje, cédéčka vracím` (chybí mezera, slova se slijí, a čárka) | typo |

### parhavranichcopanku — Pár havraních copánků

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Krajinou, kde nemrazí zvoní tulipán` | `Krajinou, kde nemrazí, zvoní tulipán` | comma |
| v. 1, line 3 vs. v. 2, line 4 | `starý, hodný pán` / `starý hodný pán` | sjednotit | consistency |

### pata — Pátá

| Where | Now | Should be | Kind |
|---|---|---|---|
| R (2. blok, F♯ dur), lines 5–6 | `\chord{B\kk}právě teď` (3×) | `\chord{H}právě teď` (transpozice B→H; „B♯“ v české notaci nedává smysl, v. 3 správně má H) | chord |

### pennylane — Penny Lane

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, 3, 5, line 1 | `In Penny Lane: there is a barber` (a obdobně) | `In Penny Lane there is a barber` (dvojtečka tam nepatří) | comma |
| v. 3, line 1 | `with an hour glass` | `with an hourglass` | typo |
| R3, line 1 | `Penny lane is in my ears` | `Penny Lane is in my ears` | typo |

Footnote candidates:
- "mac" (v. 2): Mac (zkratka z mackintosh) je britské označení nepromokavého pláště do deště.

### penzioncesko — Penzion Česko

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `pekně to vyzerá` | `pěkně`/`pekne`? (smíšený česko-slovenský tvar; ověřit, jak zpívá Nohavica) | check |

Footnote candidates:
- "Avaři" (v. 1): Avaři byli kočovný národ, který v 6.–8. století ovládal velkou část střední Evropy a utlačoval i Slovany.

### pepita — Pepita

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 2 | `Povídá k mne tichounce, \uv{Co jsi` | `Povídá k mne tichounce: \uv{Co jsi` | comma |

### perinamastyryrozky — Perina má štyry rožky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2 vs. v. 3 | `ještě radšej` / `eště radšej` | sjednotit (pokud nejde o záměr) | consistency |
| v. 6 | `Cukor káva nepomáhá` | `Cukor, káva nepomáhá` | comma |

### pianoman — Piano man

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Piano man` | `Piano Man` | title |
| v. 2, v. 4, v. 8 | `"Son, …"`, `"Bill, …"`, `"Man, …"` | `\enquote{…}` (rovné uvozovky `"`; ostatní anglické písně používají \enquote) | consistency |
| v. 4, line 2 | `out of this place".` | `out of this place."` (v americké angličtině tečka uvnitř uvozovek, jako ve ř. 1 „killing me,“) | comma |

### pisenokoni — Píseň o koni

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Vždyť když tě opouštím na spěchat, co nás honí?` | `Vždyť když tě opouštím, nač spěchat, co nás honí?` („na spěchat“ nedává smysl; ověřit) | check |

### pisenorose — Píseň o rose

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2–3 | `že chytí.` / `co už se stalo` | `Co už se stalo` (po tečce velké písmeno), nebo čárka na konci ř. 2 | comma |
| v. 2, line 4 | `rosa se přesto den, co den` | `rosa se přesto den co den` | comma |

### pocestny — Pocestný

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 2 | `pán nepán se sejdem}` | `pán nepán se sejdem.}` (ostatní sloky končí tečkou) | comma |

Footnote candidates:
- "psoty a sloty" (v. 4): Staročeské výrazy pro nepohodu: psota je bída a nečas, slota sychravé počasí s deštěm a plískanicemi.

### pochodamerickychnamorniku — Pochod amerických námořníků

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `americký námořník}` | `americký námořník.}` (ostatní sloky končí tečkou) | comma |

### podnasimokynkem — Pod naším okýnkem

Footnote candidates:
- "štěp" (v. 1): Štěp je roubovaný (zušlechtěný) ovocný strom.

### podzim — Podzim

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 3 | `jak půlí dlaní hlavní přívod plynu` | ? „půlí dlaní“ nedává smysl; ověřit s nahrávkou | check |

### podzimniplihal — Podzimní (Karel Plíhal)

Footnote candidates:
- "rogala" (v. a): Rogalo je jednoduchý závěsný kluzák s trojúhelníkovým křídlem z látky, předchůdce dnešního deltaplánu.
- "splíny" (v. b): Splín je trudnomyslnost, melancholická nálada.
- "fáče" (v. b, 2.): Fáč je hovorově obvaz (obinadlo).

### pohadka — Pohádka

Footnote candidates:
- "Wartburgu" (2. sloka recitativu): Wartburg bylo východoněmecké osobní auto, běžné u nás za socialismu.
- "pět bonů" (recitativ): Bony (tuzexové poukázky) se za socialismu kupovaly za valuty a dalo se za ně nakoupit v obchodech Tuzex zboží ze Západu.
- "metají kozelce" (recitativ): Metat kozelce znamená dělat kotrmelce.

### pohoda — Pohoda

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `v pět vstával do práce` (před \groupbreak) | `v pět vstával do práce,` | comma |
| v. 1, line 6 | `nádáváme` | `nadáváme` | typo |
| v. 2, line 2 | `a ty úřade, a ty počti si` | `a ty, úřade, a ty počti si` | comma |
| v. 3, line 2–3 | `trochu se bojím.` / `Že brzo budeme` | `trochu se bojím,` / `že brzo budeme` (vedlejší věta) | comma |

### pojdmespat — Pojďme spát

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 8; R (2.), line 1 | `ať sněží nebo nesněží` | `ať sněží, nebo nesněží` | comma |

### potopa — Potopa

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, line 4 | `Děj nám déšť` | `Dej nám déšť` | typo |
| v. 2, line 1 | `a čeho bylo málo je najednou moc` | `a čeho bylo málo, je najednou moc` | comma |

### poutnikadivka — Poutník a dívka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `tak přistup blíže, nehodná, a dej mi pít` | ? oslovení „nehodná“ se k prosbě nehodí; ověřit s nahrávkou | check |

### prahaprcice — Praha–Prčice

Footnote candidates:
- "pochod Praha–Prčice" (R): Praha–Prčice je tradiční hromadný dálkový pochod z Prahy do Prčice, konaný každoročně od roku 1966.

### prazce — Pražce

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `z železníční průmky` | `z železniční průmky` | typo |
| R2 | `pozdravuj vlaštovky a muziko, ty hraj` | `pozdravuj vlaštovky a, muziko, ty hraj` (jako v R1) | consistency |
| v. 4, line 1 | `Provedl mě domem, nikdy kousek zdiva` | `nikde kousek zdiva`? (ověřit) | check |
| v. 5, line 1 | `Plakáty nás informují, \uv{Přijď` | `Plakáty nás informují: \uv{Přijď` | comma |

Footnote candidates:
- "tornu", "feldtašku a sumky" (v. 1): Vojenská výstroj: torna je vojenský batoh, feldtaška polní brašna a sumky malé brašny na opasku (původně na náboje).

### predsusedovym — Před sušedovym

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Vytača se … ej vytáča se` | sjednotit (`vytača`/`vytáča`) | consistency |
| v. 3, line 2 | `hej nám hej, švarna Anička` | `hej nám hej, švarna Anička.` (ostatní sloky končí tečkou) | comma |
| v. 4, line 1 | `Přiněs František … ej přines František` | sjednotit (`přiněs`/`přines`) | consistency |

### prehlidkaztracenyhocasu — Přehlídka ztracenýho času

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `chvíli ven nebo tě přemalujou` | `chvíli ven, nebo tě přemalujou,` (jako ve v. 2) | consistency |
| R, line 2 | `ceny nafty stoupají` | `ceny nafty stoupají,` (ostatní řádky refrénu končí čárkou) | comma |
| v. 2, line 1 | `Do uší do očí postavy nakukujou` | `Do uší, do očí postavy nakukujou` (jako „Do oken, do dveří“) | comma |
| v. 2, line 2 | `říkají podívej, tady nás máš.` | `říkají, podívej, tady nás máš,` (jako ve v. 1) | consistency |

### prejelijsmeslepici — Přejeli jsme slepici

| Where | Now | Should be | Kind |
|---|---|---|---|
| 1. sloka, line 3 | `Já zato nemohl` | `Já za to nemohl` | typo |
| 5. sloka, line 2 | `ešče v srdci schrastím` | ? „schrastím“ nedává smysl (rým na „chrastím“); ověřit | check |
| 7. sloka, line 2 | `A ta slepička kropenatá, leží tam bez hlavy` | `A ta slepička kropenatá leží tam bez hlavy` | comma |

Footnote candidates:
- "chrastím" (5. sloka): Chrastí je suché roští a klestí, sbírané na otop.

### pridijanoknam — Prídi, Jano, k nám

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `Tam ťa, Jano premilený, tam ťa zabijú.` | `Tam ťa, Jano, premilený, tam ťa zabijú.` | comma |

### privozskaput — Přivozska puť

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `\uv{Tuž, jake to bylo?,} ptaju se` | `\uv{Tuž, jake to bylo?} ptaju se` (za otazníkem nemá být čárka) | comma |

Footnote candidates:
- "Přivozska puť" (název): Přivoz je čtvrť Ostravy; puť je v ostravském nářečí pouť.
- "šapita" (v. 1): Šapito je cirkusový stan.
- "Natoč to!" (v. 4): Natoč to! byl televizní pořad 90. let, do kterého diváci posílali vtipná amatérská videa.

### priznavam — Přiznávám

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 3 | `kde stále máň to znám?` | ? „máň“ není slovo (snad „míň“); ověřit | check |

### prodavac — Prodavač

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Vím že se život rozletí` | `Vím, že se život rozletí` | comma |

Footnote candidates:
- "Fešáků" (v. 2): Fešáci jsou česká country skupina, se kterou Michal Tučný v 70. letech zpíval.
- "elpíčka" (v. 3): Elpíčko je hovorově dlouhohrající gramofonová deska (LP).

### prodavacslonu — Prodavač slonů

Footnote candidates:
- "muchovým plakátě" (v. 1): Alfons Mucha byl český secesní malíř, světově proslulý svými plakáty.
- "Zverexu" (v. 1): Zverex byl za socialismu státní podnik s prodejnami zvířat a chovatelských potřeb.

### prosimteholka — Prosím tě, holka

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro | `\chords{\bas{G A H} C ...}` | ? (a bass run G–A–H written as one `\bas{}`; check that it renders as intended) | chord |

### psicenazrzla — Psice nazrzlá

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `u schod kamennej a v týhle studni led` | ? (all other verses have `u srubu schod kamennej`; a word seems to be missing) | check |
| v. 5, line 2 | `že chci si k ježíšku` | `že chci si k Ježíšku` | typo |

### pterodaktylus — Pterodaktylus

| Where | Now | Should be | Kind |
|---|---|---|---|
| R4, line 1 | `Tlachání lvů lišek, žáby a klokanů, netopýrů, tapírů i klokanů.` | ? (`klokanů` twice, the other choruses end the list with `potkanů`; also missing comma `lvů, lišek` and `žáby` vs `žab`) | check |

### puffthemagicdragon — Puff, the Magic Dragon

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, lines 1 and 3 | `Puff, the magic \chord{H}dragon` | `\chord{Hm}` as in v. 1 (same line, same melody) | chord |
| v. 1, line 2 | `mist in land called Honah Lee` | `mist in a land called Honah Lee` (as in R) | consistency |
| v. 1, line 4 | `fancy stuff` | `fancy stuff.` (the other verses end with a period) | comma |

### pulnocni — Půlnoční

| Where | Now | Should be | Kind |
|---|---|---|---|
| verses | two `\vers[2]` (`Ježíš na kříži…` and `Stojím v prázdném kostele…`) | the second one `\vers[3]` | structure |
| v. 1, line 3 | `Chmury, trable, starosti, nechal jsem ve městě` | `Chmury, trable, starosti nechal jsem ve městě` | comma |
| v. 1 line 5, R1 line 2 | `hale\chord{Hm}lu - \chord{G}ja` | `hale\chord{Hm}lu\chord{G}ja` (hyphen with spaces inside the word; elsewhere `haleluja`) | consistency |

### radasemiluje — Ráda se miluje

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2 | `sedí šnek ve snacku pro šneky` | ? (odd phrase; possibly `ve snack baru pro šneky`, compare with recording) | check |

### radchodimnapostu — Rád chodím na poštu

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1 | `Rád chodím na poštu nejsem tam jen do počtu` | `Rád chodím na poštu, nejsem tam jen do počtu` (as in R2) | comma |
| v. 2, lines 1–2 | `přepážek otevřená\\ je záhada` | `přepážek otevřená,\\ je záhada` | comma |

### radsebrouzdamrosou — Rád se brouzdám rosou

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `A potkat sám sebe, tak zavolám` | ? (`potkat` does not fit the sentence; maybe `A potkám-li sebe` / `potkám sám sebe`) | check |
| v. 2, line 1 | `toulavý kotě, zvědavý, jak já` | `toulavý kotě, zvědavý jak já` | comma |

### raketounamars — Raketou na Mars

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `a to touhle tou jen pro nás` | ? (garbled; v. 2 has `všechny hvězdy jsou jen pro nás`) | check |
| v. 1, line 4 | `pěkný počasí, to se ví, chtěj mít. Doufej,` | ? (`chtěj mít` does not make sense here) | check |
| v. 2, line 5 | `letíme přátelé ke hvězdám` | `letíme, přátelé, ke hvězdám` | comma |

### rande — Rande

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `tequilly` | `tequily` | typo |

### reddwarftheme — Red Dwarf Theme

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `It' cold outside` | `It's cold outside` | typo |
| v. 2, line 1 | `shipwrecked and comatosed` | ? (published lyrics have `comatose`) | check |
| v. 2, line 3 | `Goldfish scholes` | `Goldfish shoals` | typo |

### redrivervalley — Red River Valley

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `For they say, you are taking the sunshine` | `For they say you are taking the sunshine` (cf. v. 2: `for they say you are going`) | comma |
| v. 2, line 4 | `\chord{F\kk}go \chord{H\7}ing a\chord{E}way` | `\chord{F\kk}go\chord{H\7}ing` (space splits the word) | typo |
| v. 3, line 4 | `and the pain, you are causing to me?` | `and the pain you are causing to me?` | comma |

### reklamanaticho — Reklama na ticho

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `krásným tichom` | `krásnym tichom` (Slovak) | typo |
| R, line 2 | `získa ho, kdo príde skôr` | `získa ho, kto príde skôr` (Slovak) | typo |
| v. 3, line 1 | `zo všetkých stran znie` | `zo všetkých strán znie` (Slovak) | typo |
| v. 3, line 2 | `niesú zásoby` | `nie sú zásoby` (Slovak) | typo |

Footnote candidates:
- "Tuzák" (v. 2): Tuzex (hovorově Tuzák) byla za socialismu síť obchodů, kde se za zvláštní poukázky (bony) dalo koupit zahraniční zboží, které v běžných obchodech nebylo.

### rezrezrez — Rež, rež, rež

| Where | Now | Should be | Kind |
|---|---|---|---|
| part 2, v. 3, line 2 | `keď ma dívča, keď má dívča robotu` | `keď má dívča, keď má dívča robotu` | typo |
| part 1, v. 1, line 2 | `Rež, rež, rež drobňučká` | `Rež, rež, rež, drobňučká` (as line 1: `rež, drobná rež`) | comma |
| part 2, v. 5 | one `\rep{}` around both lines | `\rep{}` around each line, as in v. 1–4 | consistency |

### ridictentvrdejchlebama — Řidič, ten tvrdej chleba má

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, line 3 | `A slyšel jsem jak říká` | `A slyšel jsem, jak říká` | comma |
| v. 1 last line / v. 2 last line | `to dobrej řidič zná, já vím` / `to dobrej řidič zná. Já vím` | same punctuation in both | consistency |
| v. 2, line 1 | `Musí mít pohotovost` | ? (v. 1 and the rest of v. 2 address the listener: `Musíš znát`, `musíš platit`; probably `Musíš mít`) | check |

### ringoffire — Ring Of Fire

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Ring Of Fire` | `Ring of Fire` | title |
| v. 1, line 2 | `firery ring` | `fiery ring` | typo |
| v. 2, line 2 | `hearts like our's meet` | `hearts like ours meet` | typo |

### rocknrollprobeethovena — Rock'n'roll pro Beethovena

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `abych prej si sním šel` | `abych prej si s ním šel` (as in v. 1) | typo |

### rockyraccoon — Rocky Raccoon

| Where | Now | Should be | Kind |
|---|---|---|---|
| intro, line 3 | `his woman ran of with another guy` | `ran off` | typo |
| v. 2, line 1 | `she and the man, who called himself Dan were in the next room in the hoedown` | `she and the man who called himself Dan were…` (published lyrics: `her man … at the hoedown`) | comma |
| v. 2, line 3 | `Bud Daniel was hot` | ? (very likely `But Daniel was hot`; compare with recording) | check |
| v. 3, line 2 | `\enquote*{Rocky, you met your match.}, but` | `\enquote*{Rocky, you met your match,} but` | comma |

Existing footnote with a language error:
- v. 1, footnote: `za Česku republiku` → `za Českou republiku`; also `Gedeonské Bible` → `gedeonské bible` / `Gedeonovy bible` (adjective lowercase).

### romance16leta — Romance 16. léta

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `tváře zářicí` | `tváře zářící` | typo |
| choruses | `\chorus{` and `\chorus[2]{` | `\chorus[1]{` and `\chorus[2]{` | structure |

### samuraj — Samuraj

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Samuraj na břehu Tichého oceánu, myje si` | `Samuraj na břehu Tichého oceánu myje si` (comma between subject and verb) | comma |
| v. 3 | no `\cue{R}` after the last verse | ? (v. 1 is followed by R, v. 2 by `\cue{R}`; the recording probably ends with the chorus) | structure |

Footnote candidates:
- "Fudžijama" (v. 2): Fudžijama (Fudži) je nejvyšší hora Japonska, sopka považovaná za symbol země.

### sanfranciscobayblues — San Francisco Bay Blues

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `\chord{C\bas{C}}best girl` | `\chord{C}` (C/C is the same chord; elsewhere the walk is `C`, `\bas{H}`, `\bas{B}`) | chord |
| v. 2, line 3 | `cause I'm feelin' blue` | `'cause I'm feelin' blue` | typo |

### santalucia — Santa Lucia

Footnote candidates:
- "Santa Lucia" (R): Santa Lucia je přímořská čtvrť Neapole pojmenovaná po svaté Lucii; píseň je původně neapolská barkarola (píseň gondoliérů a rybářů).

### sarajevo — Sarajevo

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1 line 3 / R2 line 3 | `Támhle za kopcem` / `Tamhle za kopcem` | same spelling in both (`Tamhle`) | consistency |

Footnote candidates:
- "haličské pláně" (v. 1): Halič (Galicie) je historické území na pomezí dnešního Polska a Ukrajiny; za první světové války se tam vedly těžké boje.
- "tamaryšku" (v. 2): Tamaryšek (tamaryšek, tamarišek) je keř nebo nízký strom s drobnými šupinovitými lístky a růžovými květy, rostoucí hlavně u řek a moří na jihu Evropy a v Asii.

### saraperchetiamo — Sarà perché ti amo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `è un emozione` | `è un'emozione` | typo |
| v. 3, line 2 | `se cade il modno` | `se cade il mondo` | typo |
| v. 3, line 2 | `allora co spostiamo` | `allora ci spostiamo` | typo |
| v. 4, line 1 | `e cosi bello` | `è così bello` | typo |
| v. 4, line 2 | `se il mondo èmatto` | `se il mondo è matto` | typo |

### satydelajcloveka — Šaty dělaj člověka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `Je \chord{E\dm}to\chord{A\dm}tak` | `Je \chord{E\dm}to \chord{A\dm}tak` (renders as `totak`) | typo |
| v. 3, line 3 | `každý věří, protože\\ Je to pravda` | `protože\\ je to pravda` | typo |

### saveyourkissesforme — Save Your Kisses For Me

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Save Your Kisses For Me` | `Save Your Kisses for Me` | title |
| R1, line 3 | `bye bye baby, bye bye.\\ don't cry` | `bye bye.\\ Don't cry` (or a comma after `bye`) | comma |

### scarboroughfair — Scarborough Fair

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1 line 3, v. 5 line 3 | `Remember me to one, who lives there` | `Remember me to one who lives there` | comma |
| v. 3, line 1 | `a acre of land` | `an acre of land` | typo |
| v. 3, line 4 | `a true love on mine` | `a true love of mine` | typo |
| v. 4, line 1 | `reap it in a sickle of leather` | ? (usual text and the Carthy version: `with a sickle of leather`) | check |

Footnote candidates:
- "cambric" (v. 2): Cambric (batist) je jemná, hustě tkaná lněná nebo bavlněná látka.

### scarboroughfaircarthy — Scarborough Fair (Martin Carthy)

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Without no seam noe needlework` | `Without no seam nor needlework` | typo |
| v. 5, line 3 | `And to trash it all out` | `And to thrash it all out` | typo |

Footnote candidates:
- "cambric" (v. 2): Cambric (batist) je jemná, hustě tkaná lněná nebo bavlněná látka.

### seditopicupiana — Sedí topič u piána

Footnote candidates:
- "preluduje" (v. 1): Preludovat znamená volně improvizovat na nástroj, zkoušet si jen tak pro sebe (od slova preludium, hudební předehra).
- "kysličník uhelnatý" (v. 4): Starší název pro oxid uhelnatý, jedovatý plyn, který vzniká při nedokonalém hoření (např. v kotelně).

### seeyoulateralligator — See You Later Alligator

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `See You Later Alligator` | `See You Later, Alligator` | title |
| R1 lines 1–2, R2 lines 1–3 | `See you later alligator, after while crocodile` | `See you later, alligator, after while, crocodile` | comma |
| v. 3, lines 1–2 | `I'm sorry pretty baby` | `I'm sorry, pretty baby` | comma |
| v. 2 line 3, v. 3 line 3 | `the next time, that I saw her` / `Won't you say, that you'll forgive me` | without the comma before `that` | comma |
| v. 3 | no `\cue{R1}` after v. 3 | ? (v. 2 has one; v. 3 is followed directly by v. 4) | structure |

### senzaunperche — Senza un perché

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1 line 3, v. 2 line 3 | `niente di megli` | `niente di meglio` | typo |
| R, line 1 | `senza un pechè` | `senza un perché` | typo |
| v. 2, line 2 | `Non è poi cosi strano` | `Non è poi così strano` | typo |
| v. 2, line 4 | `che qui ancora ancora non c'è` | ? (published lyrics: `che qui ancora non c'è`) | check |

### skodalasky — Škoda lásky

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `Moje mládí uprchlo tak, jako sen` | `Moje mládí uprchlo tak jako sen` | comma |

### skrhola — Škrhola

| Where | Now | Should be | Kind |
|---|---|---|---|
| group 3 | `Zbývá jen abychom k tomu dodali` | `Zbývá jen, abychom k tomu dodali` | comma |
| group 4, line 3 | `Nedopadnete tak, jako Škrhola` | `Nedopadnete tak jako Škrhola` | comma |

Footnote candidates:
- "pimprlové komedii" (line 1): Pimprle je staré slovo pro loutku; pimprlová komedie je loutkové divadlo.
- "sukovicú" (group 2): Sukovice je hrubá suková hůl, obušek.

### skupinovefoto — Skupinové foto

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `vymstilo, \chord{Am}` (line ends without `\\`) | add `\\` before `ale na take vtipy…` | structure |

Footnote candidates:
- "odpichy" (v. 4): Odpich je vypuštění roztaveného železa nebo strusky z vysoké pece.
- "pakárně" (v. 2): Pakárna je hovorově blázinec.

### slapejdalspiritual — Šlapej dál (Spirituál kvintet)

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 3 | `\chord{E\add{7}}` (twice) | ? (probably `\chord{E\7}`, used in v. 1; `add7` is unusual) | chord |

### slapejdaltucny — Šlapej dál (Michal Tučný)

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `tak vstávej, z tý udusaný hlíny` | `tak vstávej z tý udusaný hlíny` | comma |
| v. 3, line 1 | `Hej nandej na sebe` | `Hej, nandej na sebe` (as in v. 1) | consistency |

Footnote candidates:
- "šíny" (v. 3): Šíny jsou hovorově koleje, kolejnice (z němčiny).

### slunecnyhrob — Slunečný hrob

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `mám teď, ale zprávu zlou` | `mám teď ale zprávu zlou` | comma |
| v. 3, line 2 | `z těch našich dnů\\ já teď vím` | `z těch našich dnů,\\ já teď vím` | comma |
| R, line 3 | `vzpomínkou pocta se vzdává` | ? (unusual; maybe `vzpomínce pocta se vzdává`) | check |

### slunicko — Sluníčko

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `s nataženou dlaní.\chord{(D\7)}.` | `s nataženou dlaní.\chord{(D\7)}` (double period) | typo |

Footnote candidates:
- "Stromovky" (v. 2): Stromovka je velký park v Praze-Bubenči, bývalá královská obora.

### snebyvalouochotou — S nebývalou ochotou

| Where | Now | Should be | Kind |
|---|---|---|---|
| unnumbered v., line 1 | `těžké, jak velký prám` | `těžké jak velký prám` | comma |
| v. 2, line 3 | `vopáouo jéé.\\ trvá to půl života` | `Trvá to půl života` (v. 1 and v. 3 have a capital there) | comma |
| v. 2, line 4 | `Proč nás týden rozdělí to nám nesedí.` | `Proč nás týden rozdělí, to nám nesedí.` | comma |
| R, line 3 | `myslí se, že umírá` | ? (`myslí si, že umírá`?) | check |

### soske — Soske

Existing footnote with a language error:
- R, footnote: `Překlad refrainu` → `Překlad refrénu`.

### soudnyden — Soudný den

| Where | Now | Should be | Kind |
|---|---|---|---|
| verses | `\vers[1]`…`\vers[4]`, then `\vers[6]`, `\vers[7]` | `\vers[5]`, `\vers[6]` (5 is skipped) | structure |
| B, lines 4–6 | `V tom se probudíš` (3×) | `Vtom se probudíš` | typo |
| B, line 6 | `to byl jen sen,\chord{Am}jen` | `to byl jen sen, \chord{Am}jen` (no space after comma) | typo |

### sousedovictonicek — Sousedovic Toníček

Footnote candidates:
- "nimrodím" (v. b2): Nimrod je biblický lovec; nimrodit žertovně znamená věnovat se myslivosti, lovit.

### spanembohemidemodvas — S Pánem Bohem, idem od vás

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `Neublížil sem neublížil sem` | `Neublížil sem, neublížil sem` (as in v. 2) | comma |

### spimvobili — Spím v obilí

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–4 | `zdá se mi právě,\\ sen, jak přímo z lahve` | `zdá se mi právě\\ sen, jak přímo z lahve` | comma |

### sprostyadmindusan — Sprostý admin Dušan

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `South park` | `South Park` | typo |
| v. 4, line 1 | `Jen díky adminovi Dušanovi,\\ je atmosféra` | `Jen díky adminovi Dušanovi\\ je atmosféra` | comma |

### sroubyamatice — Šrouby a matice

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `kdy můžu jen sám` | `kdy můžu jen sám.` (v. 1 ends with a period) | comma |

### sss — Š-Š-Š

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 1 | `Ten, kdo v noci vtéká, jako každej den` | ? (does not make sense; compare with recording) | check |

### stinkatedral — Stín katedrál

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, v. 4, line 1 | `Můj ideál, víš, to co já mám rád` | `to, co já mám rád` | comma |
| v. 4 | the full text of v. 3 written again | `= \cue{3}` | structure |

### stinstarereky — Stín staré řeky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `a pak k spánku milá řeko píseň hraj` | `a pak k spánku, milá řeko, píseň hraj` | comma |

### studentskahalenka — Studentská halenka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Studentská halenka ta je tuze tenká` | `Studentská halenka, ta je tuze tenká` | comma |
| v. 1, line 2 | `Pod ní se vyspala poctivost ztratila` | `Pod ní se vyspala, poctivost ztratila` | comma |
| v. 3, line 1 | `Nežel holka, nežel` | `Nežel, holka, nežel` | comma |
| v. 3, line 2 | `ožralej, jak štěně` | `ožralej jak štěně` | comma |

### summernights — Summer Nights

| Where | Now | Should be | Kind |
|---|---|---|---|
| choruses | `\chorus[1]`, `\chorus[2]`, `\chorus[2]` (`but you don't gotta brag`), `\chorus[3]` | the second `[2]` → `[3]`, the last → `[4]` | structure |
| R (brag), line 2 | `cause he sounds like a drag` | `'cause he sounds like a drag` | typo |

### summertime — Summertime

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, lines 3–4 | `can harm you.\\ With daddy an' mammy standin' by.` | `can harm you,\\ with daddy…` (one sentence) | comma |

### svagrmabagr — Švagr má bagr

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `zábavy si užije,\\ Jeho duše` | `zábavy si užije,\\ jeho duše` | comma |

### svatebnikosile — Svatební košile

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–4 | `prsten navlíkat\\ je zbytečný se kamarádi bát` | `prsten navlíkat,\\ je zbytečný se, kamarádi, bát` | comma |
| v. 2, line 3 | `že jsem věčně mlád\\ co zpívat budu` | `že jsem věčně mlád,\\ co zpívat budu` | comma |
| R, line 2 | `kterou nesmím zítra znát\\ tu dnešní noc` | `kterou nesmím zítra znát,\\ tu dnešní noc` | comma |
| v. 3, line 1 | `že se bude divný zdát\\ až od rána` | `že se bude divný zdát,\\ až od rána` | comma |

### svatekmazofie — Svátek má Žofie

Footnote candidates:
- "fuchsie" (v. 1): Fuchsie (čti fuksie) je okrasná pokojová a balkonová rostlina s převislými, většinou dvoubarevnými květy.

### svatoborskesirepole — Svatoborské širé pole

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 2–3 | `zasela sem rozmarýnu a vzešlo mně žitečko` written twice | `\rep{}` as in v. 2 (only the final chords differ) | structure |

### svazceskychbohemu — Svaz českých bohémů

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `s kumpány který mám, patříme` | `s kumpány, který mám, patříme` | comma |
| v. 2, line 2 | `Blekota, Jekota Mekota` | `Blekota, Jekota, Mekota` | comma |
| v. 2, line 3 | `mám tisíc otázek, na žádnou vzpomínku, si skládám obrázek` | ? (v. 1: `Mám tisíc otázek a žádnou vzpomínku, skládám si obrázek`; the comma before `si` is wrong in any case) | check |
| v. 2, line 4 | `včera jsme slavili, svatýho Vyšuse` | `včera jsme slavili svatýho Vyšuse` | comma |

### svetsnamahoupa — Svět s náma houpá

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 5, line 1 | `Ten kdo vede nás touhletou cestou` | `Ten, kdo vede nás touhletou cestou,` | comma |

### swingmodrezdi — Swing modré zdi

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Čeká až jí napíšu` | `Čeká, až jí napíšu` | comma |

### takbytjednoubouri — Tak být jednou bouří

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Svě churé srdce bych naučil bít` | ? (`Svě` is a typo for `Své`; `churé` is not a word, maybe `chudé`) | check |
| v. 2, line 1 | `bych rozmetal v ráz` | `bych rozmetal vráz` | typo |
| v. 3, line 2 | `já vím, jak bych sílu svou napřít měl` | ? (everywhere else `kam bych sílu svou napřít měl`) | consistency |

### takdavnojiz — Tak dávno již

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `na ten čas snad že tak dávno již?` | `na ten čas, snad že tak dávno již?` | comma |
| R, line 1 | `Tak dávno, dávno brachu můj, tak dávno` | `Tak dávno, dávno, brachu můj, tak dávno` | comma |

Footnote candidates:
- "dol" (v. 2): Dol je zastaralé slovo pro údolí.

### takjenpojd — Tak jen pojď

Footnote candidates:
- "bontónů" (v. 1): Bonton (z francouzštiny) jsou pravidla slušného, společenského chování.

### takjsmevandrovali — Tak jsme vandrovali

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Tak jsme vadrovali` | `Tak jsme vandrovali` | typo |
| v. 3, line 1 | `zpívali jsme zpívali` | `zpívali jsme, zpívali` (as `viděli jsme, viděli` and `slyšeli jsme, slyšeli`) | comma |

### tamokololevoci — Tam okolo Levoči

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `Pre jedneho beťára, pre jedného beťára` | `Pre jedného beťára, pre jedného beťára` | typo |

Footnote candidates:
- "beťára" (v. 2): Beťár je slovensky nezbeda, darebák, lump.

### tancujtancujvykrucaj — Tancuj, tancuj, vykrúcaj

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 5, line 1 | `musíš mi ty niečo dať něčo dať` | `musíš mi ty niečo dať, niečo dať` (missing comma; second word in Czech spelling) | typo |

Footnote candidates:
- "na varte" (v. 2): Varta je stráž, hlídka (z němčiny); stát na vartě = stát na stráži.

### tasidele — Taši delé

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 2, v. 5 line 2 | `and a sun of chisels through the clouds` | ? (does not make sense in English; compare with recording) | check |

Existing footnote with a language error:
- title footnote: the same title is spelled `pančhenlamovi` and later `pančenlámy`; use one spelling (`pančhenlama`, as `dalajlama`).

Footnote candidates (to add to the existing footnote):
- "Sanghy a Dharmy" (R1): Dharma je buddhistické učení, Sangha je společenství buddhistických mnichů a věřících.

### tata — Tata

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `na ping pong` | `na pingpong` | typo |

### tearsinheaven — Tears In Heaven

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Tears In Heaven` | `Tears in Heaven` | title |

### tecevodatece — Teče voda, teče

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Nehal som ťa nehal` | `Nehal som ťa, nehal` | comma |
| v. 4, line 2 | `odniesol's mi klúčik` | `odniesol's mi kľúčik` (Slovak) | typo |

Footnote candidates:
- "frajír" (v. 1): Frajír je nářečně milý, nápadník (z němčiny).

### tenkdoneduma — Ten, kdo nedumá

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `ten kdo nedumá, ten, kdo podumá!` | `ten, kdo nedumá, ten, kdo podumá!` | comma |
| v. 3, line 2 | `ať dumáš, čo nedumáš` | ? (probably `či nedumáš`) | check |

Footnote candidates:
- "pán či kmán" (v. 2): Kmán je zastaralé slovo pro sluhu či poddaného; „pán či kmán“ znamená kdokoli, vznešený i prostý.

### tesar — Tesař

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, 11, 12, 16 vs. v. 4, 17 | `ach lásko má` / `ach, lásko má` | one form throughout (`ach, lásko má`) | consistency |
| v. 8, line 2 | `Bůh tě opatruj, já vícekrát už nespatřím vás` | ? (`tě` / `vás` in one sentence; compare with recording) | check |
| v. 17, line 1 | `co tak temné, a tak hrozné může být?` | `co tak temné a tak hrozné může být?` | comma |

### thepassenger — The Passenger

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `through the city backsides` | ? (elsewhere `the city's ripped backsides`) | check |
| v. 2, line 3 | `over the city's ripping sky` | ? (published lyrics: `over the city's ripped backsides`) | check |
| v. 3, line 2 | `the city's ripped backsides\\` | `the city's ripped backsides,\\` | comma |
| v. 4, line 2 | `oh the passenger` | `oh, the passenger` (as line 1) | consistency |

Existing footnote with a language error:
- title footnote: `Jima Morissona` → `Jima Morrisona`; `"The Lords"` → `\uv{The Lords}`; `po severní Americe` → `po Severní Americe`.

### thesoundofsilence — The Sound Of Silence

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `The Sound Of Silence` | `The Sound of Silence` | title |
| v. 1, line 2 | `becaouse` | `because` | typo |
| v. 1 l. 3, v. 2 l. 3, v. 3 l. 3, v. 5 l. 1–2 | `the vision, that was planted` / `a neon light, that split` / `songs, that voices` / `the neon god, they made` / `the words, that it was forming` | no comma before a restrictive clause | comma |
| v. 4, line 1 | `\enquote{Fools!,} said I` | `\enquote{Fools!} said I` | comma |
| v. 5, line 3 | `And the signs said` | ? (published lyrics: `And the sign said`) | check |

### thetimestheyareachangin — The Times They Are A-Changin'

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 3–5 | `drenched to the bone,\\ if your time to you is worth savin'.\\ Then you better` | `drenched to the bone.\\ If your time … savin',\\ then you better` (the `if` clause belongs to `then`) | comma |
| v. 4, line 2 | `critisize` | `criticize` | typo |
| v. 4, line 3 | `beyond your command\\` | `beyond your command,\\` | comma |
| v. 4, last line | `a-changin',` | `a-changin'.` | comma |
| v. 5, line 1 | `The line it is drawn the curse it is cast` | `The line it is drawn, the curse it is cast` | comma |
| v. 5, line 4 | `the order is rapidly fadin'.` (no `\\`) | add `\\` (the next line is joined to it) | structure |
| v. 5, last line | `for the times they are a-changin'` | `… a-changin'.` | comma |

### thewateriswide — The Water Is Wide

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1 line 1, v. 4 line 1 | `The water is wide I can't cross over` | `The water is wide, I can't cross over` | comma |
| v. 1 line 3, v. 4 line 3 | `give me a boat, that can carry two` | `give me a boat that can carry two` | comma |
| v. 4 | the full text of v. 1 written again | `= \cue{1}` (as in the Czech version Širý proud) | structure |

### tiamo — Ti amo

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `Primo maggi, sù, coraggio` | `Primo maggio, su coraggio` | typo |
| R2, line 1 | `che hai fatto quanto non c'ero` | `che hai fatto quando non c'ero` | typo |
| R2, line 2 | `dammi il sonno, di un bambino` | `dammi il sonno di un bambino` | comma |
| v. 5, line 1 | `ta, sogna, cavalli e si gira` | ? (garbled; published lyrics: `che sogna i cavalli e si gira`) | check |

### tickettoride — Ticket to ride

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Ticket to ride` | `Ticket to Ride` | title |
| v. 1 line 1, v. 3 line 1 | `be sad   I think it's today` (several spaces) | `be sad, I think it's today` | comma |
| R, line 1 | `ticket to ride she's got a ticket` | `ticket to ride, she's got a ticket` | comma |
| B, lines 2 and 4 | `think twice she ought to do right` | `think twice, she ought to do right` | comma |

### tikoberstisynci — Ti koberští synci

Footnote candidates:
- "anzug, šnuptychelka, zygarka" (v. 1–4): Nářeční slova z němčiny a polštiny: anzug = oblek, šos = cíp kabátu, šnuptychelka = kapesník, zygarka = hodinky, šenkyřenka = hostinská.

### timeinabottle — Time In a Bottle

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Time In a Bottle` | `Time in a Bottle` | title |
| v. 1 line 2, v. 3 line 2 | `the first thing, that I'd like to do` / `dreams, that had never come true` | no comma before `that` | comma |
| R, line 3 | `I've looked around enought to know,` | `I've looked around enough to know` | typo |

### tocozbyvalasko — To, co zbývá, lásko

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `mí píseň je víc` | `má píseň je víc` (as in R2) | typo |
| R1, line 3 | `zpí\chord{A}vej,\chord{A}\chord{G}\chord{G}den už` | `zpívej, den už` (no space after the comma) | typo |

### tophatbarandgrill — Top Hat Bar And Grill

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Top Hat Bar And Grill` | `Top Hat Bar and Grille` (the lyrics write "Grille" everywhere; "and" lowercase as in other English titles) | title |
| v. 1, line 7 | `she knows, how to nasty, too` | `she knows how to nasty, too` | comma |
| v. 2, line 2 | `Well he a honky tonky` | probably `Well, he's a honky tonky` (v. 1 has "she's") | check |

### totenkratvctyricatompatom — To tenkrát v čtyřicátom pátom

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `tu si tutam dej na tuten gauč` | `tu si tutam dej, na tuten gauč` (as in the 1968 song) | comma |
| v. 2, line 2 | `však jen do tý doby než mu přišla holka ze školy` | `do tý doby, než mu přišla` | comma |
| v. 2, line 6 | `o Coca-cole snili` | `o Coca-Cole snili` | typo |
| last R, line 2 | `Roll out the battels` | `Roll out the barrel` (English title of Škoda lásky) | typo |

Footnote candidates:
- "Patton" (R): George S. Patton byl americký generál, velitel 3. armády USA, jejíž vojska v květnu 1945 osvobodila Plzeň a západní Čechy.
- "Chattanooga" (v. 1): Chattanooga Choo Choo je swingová píseň orchestru Glenna Millera z roku 1941, kterou si američtí vojáci přinesli i do Plzně.
- "otoman" (v. 2): Otoman je nízká čalouněná pohovka bez opěradla.

### totenkratvsedesatomosmom — To tenkrát v šedesátom osmom

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 6 | `průvode, jenž by ji vedl` | `průvodce, jenž by ji vedl` | typo |

Footnote candidates:
- "ataman" (v. 1): Ataman byl náčelník kozáků; tady posměšně o sovětském vojákovi.
- "rusy" (v. 1): Rus domácí je hmyz podobný švábu; slovní hříčka s „Rusy“.
- "odznak Fučíka" (v. 2): Fučíkův odznak bylo socialistické ocenění pro mládež za znalost ideologicky doporučené literatury, pojmenované po komunistickém novináři Juliu Fučíkovi.

### touha — Touha

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1 | `Touha je zazrak, takže` | `Touha je zázrak, takže` | typo |
| R1, line 1 | `takže přej si co chceš` | `takže přej si, co chceš` | comma |
| v. 5, line 1 | `jako sluneční svit\\` | `jako sluneční svit,\\` | comma |
| R2, line 2 | `ke všemu o čem jsi snil` | `ke všemu, o čem jsi snil` | comma |

### tramvajacka — Tramvajácká

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `nestůjte mi na plošině postupujte dále!` | `nestůjte mi na plošině, postupujte dále!` | comma |
| v. 2, line 5 | `naše tramvaj pádí na Pelc-Tyrolku` | `Naše tramvaj pádí` (the previous line ends with a period) | comma |
| v. 2, line 2 | `Harfa Bubny, Klárov` | probably `Harfa, Bubny, Klárov` (two separate places in a list) | check |

### tresnicky — Třešničky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 6, line 1 | `ale, to ti povídám` | `ale to ti povídám` | comma |
| v. 10, line 1 | `v době vánoc` | `v době Vánoc` | typo |

### trhvescarborough — Trh ve Scarborough

Footnote candidates:
- "sáhy" (v. 5): Sáh je stará délková míra, asi 1,8 metru (rozpětí rozpažených paží).
- "vrkočů" (v. 4): Vrkoč je spletený cop vlasů.

### triandele — Tři andělé

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `skončili u cifer, sčítajíc všechny mé hříchy` | plural subject (andělé) needs `sčítajíce`; may be the author's form, compare with recording | check |

### tribratri — Tři bratři

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Henry už opouští dám` | "dám" makes no sense here; probably `dům` | check |
| v. 2, line 1 | `ač je nejmladší, z nich vybrán byl` | `ač je nejmladší z nich, vybrán byl` | comma |
| v. 2, line 2 | `by koráby přepadal na moři žil` | `by koráby přepadal, na moři žil` | comma |
| v. 4, line 2 | `když boháče oloupil loď potopil` | `když boháče oloupil, loď potopil` | comma |

### trpaslicisvatba — Trpasličí svatba

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Mají tam lásku, jako trámek` | `Mají tam lásku jako trámek` | comma |
| v. 2, line 2 | `v papinově hrníčku` | `v Papinově hrníčku` | typo |
| v. 2, line 4 | `Kejchal kejchá na Profouse` | the dwarf is "Prófa" in Czech; "Profouse" may be a deliberate rhyme, compare with recording | check |
| v. 3 | `V lese, jó v lese...` | `V lese, jó v lese\dots` | consistency |

Footnote candidates:
- "Mendelssohna" (v. 1): Felix Mendelssohn-Bartholdy byl německý skladatel; jeho Svatební pochod se dodnes hraje na svatbách.
- "papinově hrníčku" (v. 2): Papinův hrnec je tlakový hrnec, ve kterém se jídlo uvaří rychleji; jmenuje se po francouzském fyzikovi Denisi Papinovi.

### tvojesnidane — Tvoje snídaně

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Jen chléb, máslo džem` | `Jen chléb, máslo, džem` | comma |
| v. 2, line 3 | `Jak vích, v hlavě ráj` | "vích" is not a word; compare with recording | check |
| v. 1, line 2 | `z něj tvá vůně málem šla pít` | odd sense; compare with recording | check |

### twistandshout — Twist And Shout

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Twist And Shout` | `Twist and Shout` | title |
| v. 1, line 1 | `shake it up baby now, (shake it up baby)` | `shake it up, baby, now (shake it up, baby)` (v. 5 has "shake it up, baby") | consistency |
| v. 2, line 1 | `Well work it on out, (work it on out),` | `Well, work it on out (work it on out),` (other lines have no comma before the parenthesis) | consistency |
| v. 4, line 1 | `You know you twist it little girl, (twist it little girl)` | `twist it, little girl` | comma |

### tyjamo — Ty jámo

Footnote candidates:
- "avanti" (R): Italsky „vpřed!“.

### unasnaseveru — U nás na severu

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 3 | `Malí velcí tlustí tencí různé rasy` | `Malí, velcí, tlustí, tencí, různé rasy` | comma |
| v. 4, line 4 | `Praha daleko a Pánbůh vysoko` | `Praha daleko a Pánbůh vysoko.` (other verses end with a period) | comma |

Footnote candidates:
- "Heru" (R): Hera je značka margarínu (rostlinného tuku na mazání), levnější náhrada másla.
- "Karolíny" (v. 4): Karolina je bývalý areál koksovny v centru Ostravy, dnes nová čtvrť s nákupním centrem.

### utekljsemodmanzelkykmamince — Utekl jsem od manželky k mamince

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `chlápkem z Tchai-wanu` | `chlápkem z Tchaj-wanu` | typo |
| v. 1, line 3 | `byla nejdal na Slapech` | probably `nejdál` | check |
| v. 1, line 4 | `tak si snaží vynahradit` | probably `tak se snaží vynahradit` | check |

Footnote candidates:
- "na Slapech" (v. 1): Slapy jsou přehradní nádrž na Vltavě nedaleko Prahy, oblíbené místo víkendové rekreace.

### uznechcisevdat — Už nechci se vdát

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 2 | `\chord{F C G C G}` | `\chords{F C G C G}` (several chords in one `\chord`) | chord |
| R2, line 2 | `\chord{Fm G\7 C\maj}` | `\chords{Fm G\7 C\maj}` | chord |
| v. 4, line 1 | `Když zahouká vlak půlnoční je marný zkoušet spát` | `vlak půlnoční, je marný` | comma |

### uzsenamcaskrati — Už se nám čas krátí

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Kde je, kde je sláva Říma, kde je, kde je sláva Říma?` | the line is written twice; the other verses and R use `\rep{}` | structure |
| v. 5, line 2 | `Půvabné jak semikrásky` | `Půvabné jak sedmikrásky` | typo |

### uztonenapravim — Už to nenapravím

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `ten vlak, co jsem jím měl jet na koleji dávno nestál` | `co jsem jím měl jet, na koleji dávno nestál` | comma |
| v. 2, line 1 | `Já čekala jsem, hlavu jako střep a zdálo se` | `hlavu jako střep, a zdálo se` | comma |

### vandrovani — Vandrování

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Jsem student v Praze rád jsem studoval` | `Jsem student, v Praze rád jsem studoval,` | comma |
| R, line 1–2 | `ať dojdu sebedál než slunce zajde` | `ať dojdu sebedál, než slunce zajde` | comma |

Footnote candidates:
- "štaci" (v. 4): Štace je zastávka, místo, kde se pocestný nebo kočovný umělec na čas zastaví.

### vandrovni — Vandrovní

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `daleko dřív než přišel den` | `daleko dřív, než přišel den` | comma |

Footnote candidates:
- "Petr nás máchal" (v. 2): Podle lidové tradice dělá počasí svatý Petr; „Petr nás máchal“ tedy znamená, že celou noc pršelo.

### variacenarenesancnitema — Variace na renesanční téma

Footnote candidates:
- "večernice" (v. 1): Večernice je planeta Venuše, když po západu slunce září jako první „hvězda“ na večerní obloze.

### vcera — Včera

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `řek víc než měl` | `řek' víc, než měl` | comma |

### vcerazvecera — Včera z večera

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `mor a cholera napadli mě páni` | `napadly` (mor and cholera are not masculine animate) | typo |
| v. 1, line 1 | `napadli mě páni` | `napadly mě, páni` (vocative) | comma |
| v. 1, line 2 | `zkazili mu spaní` | `zkazily mu spaní` | typo |
| v. 2, line 1 | `Dna a oubytě v šedým hábitě přišli` | `přišly` (both nouns are feminine) | typo |

Footnote candidates:
- "dna" (v. 2): Dna je bolestivá nemoc kloubů, kterou trpívali hlavně bohatí a dobře živení lidé.
- "oubytě" (v. 2): Úbytě (lidově oubytě) je starý název pro tuberkulózu, nemoc, při které člověk „ubývá“, tedy hubne a chřadne.

### vdobrymizlym — V dobrým i zlým

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `my věřili že osud vítr otočí` | `my věřili, že osud vítr otočí` | comma |

Footnote candidates:
- "šmíru" (R): Šmíra je hanlivé označení pro kočovné divadlo nebo herce, kteří hrají po vesnicích.
- "koridou" (intro): Korida je španělský býčí zápas v aréně.

### vecernicek — Večerníček

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `malí dopředu` | `Malí dopředu` | typo |
| v. 2, line 3 | `letos, jako předloni,` | `letos jako předloni,` | comma |
| v. 2, line 4 | `pohádku vám poví novou, a po ní se ukloní` | `pohádku vám poví novou a po ní se ukloní` | comma |

### velkyvuz — Velký vůz

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2 | `jak hejna nočních ptáků tmou svítí Velký vůz` | `jak hejna nočních ptáků, tmou svítí Velký vůz` | comma |
| v. 1, line 1 | `běž dál a svý štěstí zkus` | `běž dál, svý štěstí zkus` (as in R and v. 2–4) | consistency |
| v. 1, line 2 | `tmou svítí Velký vůz` | `tmou svítí Velký vůz.` (other verses end with a period) | comma |
| v. 2, line 2 | `tmou svítí velký vůz.` | `tmou svítí Velký vůz.` | consistency |
| v. 4, line 2 | `Levá, prává` | `Levá, pravá` | typo |

Footnote candidates:
- "Velký vůz" (R): Velký vůz je nejnápadnější část souhvězdí Velké medvědice; podle něj se najde Polárka, tedy sever. Píseň vychází ze spirituálu Follow the Drinking Gourd, podle kterého prchali černí otroci z amerického Jihu na svobodný Sever.

### venkovanka — Venkovanka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `řekneš: \uv{půjdu za tebou.}` | `řekneš: \uv{Půjdu za tebou.}` | typo |

### veronika — Veronika

| Where | Now | Should be | Kind |
|---|---|---|---|
| alttitle | `Ó, Vero Veroniko` | `Ó Vero, Veroniko` (as in the lyrics) | title |

### veruncinapisen — Verunčina píseň

| Where | Now | Should be | Kind |
|---|---|---|---|
| R1, line 1 | `nevím kudy nevím kam` | `nevím kudy, nevím kam` | comma |

### veskrini — Ve skříni

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `v babiččině skříni, bydlí beduíni` | `v babiččině skříni bydlí beduíni` | comma |
| v. 2, line 2 | `kdy je Šrámkův Písek vyzvídají` | `kdy je Šrámkův Písek, vyzvídají` (comma after the footnote mark) | comma |

### vesnickaromance — Vesnická romance

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 5, line 2 | `je tepleji, než ve švestkové aleji` | `je tepleji než ve švestkové aleji` | comma |

### vienna — Vienna

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1; R3, line 1 | `Slow down you crazy child` | `Slow down, you crazy child` | comma |
| v. 2, line 1 | `everythin you want to be` | `everything you want to be` | typo |
| R3, line 3 | `It's allright` | `It's all right` | typo |
| coda | `Vienna waits for you.` | `Vienna waits for you?` (as in every chorus) | consistency |

### vimvim — Vím, vím

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `opus\chord{c}til` | `\chord{C}` (lowercase chord) | chord |

### vinnetou — Vinnetou

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1; v. 3, line 1 | `Tam sídlí indián` / `Kde sídlí indián` | `Indián` (member of a people: capital letter) | typo |

Footnote candidates:
- "Manitou" (v. 3): Manitou je v náboženství severoamerických Indiánů nejvyšší duch, který prostupuje celý svět.
- "pan May" (B): Karel May byl německý spisovatel, autor dobrodružných románů o Vinnetouovi a Old Shatterhandovi.

### vjednymdumku — V jednym dumku

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `měł raz chlopek` | `měł raz chłopek` (everywhere else "chłopek") | consistency |

Footnote candidates:
- "robka", "bravkum" (v. 1): Nářečně robka = žena, manželka; bravek = prase, takže „bravkum davał žrať“ znamená „dával žrát prasatům“.

### vlak — Vlak

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Pán Bůj ví` | "Bůj" is not a usual colloquial form; probably `Pánbůh ví`; compare with recording | check |

### vlakvnulapet — Vlak v 05

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `Jednou když jsme jeli z Frisca` | `Jednou, když jsme jeli z Frisca` | comma |
| v. 3, line 1; v. 5, line 4 | `v 05` | the same phrase is `v nula pět` in v. 4; write it one way | consistency |

Footnote candidates:
- "Frisca" (v. 3): Frisco je hovorový název amerického města San Francisco.

### vlastovky — Vlaštovky

| Where | Now | Should be | Kind |
|---|---|---|---|
| a (1), line 1 | `z velké dali` | `z velké dáli` | typo |
| a (4), line 1 | `jsme z lidí i z všech bytostí` | standard `i ze všech bytostí`; maybe kept for rhythm, compare with recording | check |

### vodacomadrzinadvodou — Voda, čo ma drží nad vodou

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `Ak ťa eště trápi` | `Ak ťa ešte trápi` (Slovak) | typo |
| B, line 2 | `nemus\chord{H}síš` | `nemu\chord{H}síš` (the text reads "nemussíš") | typo |

### vodauzjesvarena — Voda už je svařená

| Where | Now | Should be | Kind |
|---|---|---|---|
| note | `oroginál v D moll` | `originál v d moll` | typo |
| v. 1, line 4 | `jako, že jsem Mařena` | `jako že jsem Mařena` | comma |
| v. 3, line 4 | `a vodu na čaj postavila` | `a vodu na čaj postavila.` | comma |

Footnote candidates:
- "taháš kačera" (v. 1): „Ještě taháš kačera“ znamená „jsi ještě malé dítě“ (jako batole, které tahá na provázku dřevěnou kachničku).
- "Morgana" (v. 2): Captain Morgan je značka rumu.

### vodavodenka — Voda, voděnka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1; 2nd part v. 2, line 1 | `Větře větříčku` | `Větře, větříčku` | comma |
| 2nd part v. 3, line 1 | `Voda voděnka, hladí oblázky` | `Voda, voděnka, hladí oblázky` (as in v. 1) | consistency |
| v. 4, line 1 | `Když se dvě srdce, šťastně potkají` | `Když se dvě srdce šťastně potkají` | comma |

### vor — Vor

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2–3 | `u tří pramenů.\\ když v noci` | `u tří pramenů,\\ když v noci` | comma |
| v. 2, line 2 | `záchannou plavbou` | `záchrannou plavbou` | typo |
| v. 2, line 3 | `za vobzorem,\\ sirény ozvou` | `za vobzorem\\ sirény ozvou` | comma |

Footnote candidates:
- "meluzína" (v. 1): Meluzína je kvílivý, skučivý vítr, hlavně v komíně; podle pověsti v něm naříká nešťastná víla Meluzína.

### vranaplihal — Vrána

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Jen, co vránu uslyšeli` | `Jen co vránu uslyšeli` | comma |

### vreledikyzpupku — Vřelé díky z pupku

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `kdo tu není klezmer nehraje` | `kdo tu není, klezmer nehraje` | comma |

Existing footnote with a language error:
- v. 1, footnote of "šajnym dank": `schönen dank` → `schönen Dank` (German noun with a capital letter).

### vsinidolinecka — V síni dolinečka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `Nepúšťaj si milá, hojaja` | `Nepúšťaj si, milá, hojaja` | comma |

### vzpominky — Vzpomínky

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2 | `za ta léta \chord{c}měl` | `\chord{C}` (lowercase chord) | chord |
| R, line 3 | `kdy jsem pomáhal, a kdy jsem zase škodil` | `kdy jsem pomáhal a kdy jsem zase škodil` | comma |

### wadeinthewater — Wade In the Water

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Wade In the Water` | `Wade in the Water` | title |
| v. 1, line 3 | `must be the children, that Moses left` | `must be the children that Moses left` | comma |
| v. 1, line 4 | `God's gonna trouble the water,` | `God's gonna trouble the water.` (end of verse, as in v. 2–3) | comma |
| v. 2, line 3 | `Must be the children of Israel` | `must be the children of Israel` (after a comma) | comma |
| v. 3, line 3 | `must be the children coming true` | the traditional text has "coming through"; compare with recording | check |

### walkingbacktohappiness — Walking Back to Happiness

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1 and 4 | `Walkin' back to happiness` | `Walking` (as in v. 2–3 and R) | consistency |
| v. 1, line 4; v. 2, line 4; v. 3, line 4 | `happiness, I shared with you` / `happiness, I threw away` | `happiness I shared with you` (defining clause, no comma) | comma |

### waterlooabba — Waterloo

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `And how coul I ever refuse` | `And how could I ever refuse` | typo |

### waterlootucny — Waterloo

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2–3 | `ty najdeš jednou sám,\\ v životě svým` | `ty najdeš jednou sám\\ v životě svým` | comma |

Footnote candidates:
- "Waterloo" (R): U belgického Waterloo prohrál Napoleon v roce 1815 svou poslední bitvu; „najít své Waterloo“ znamená utrpět konečnou porážku.

### wearethechampions — We Are the Champions

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 2 | `everything, that goes with it` | `everything that goes with it` | comma |

### wewillrockyou — We Will Rock You

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 4 | `wawing your banner` | `waving your banner` | typo |

### whenthesaintsgomarchingin — When the Saints Go Marching In

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `oh Lord I want to be` | `oh Lord, I want to be` | comma |
| v. 8 | `Oh, brother Charles you are my friend` | `Oh, brother Charles, you are my friend` | comma |

### workinatthecarwashblues — Workin' At the Car Wash Blues

| Where | Now | Should be | Kind |
|---|---|---|---|
| title | `Workin' At the Car Wash Blues` | `Workin' at the Car Wash Blues` | title |
| v. 1, line 2–3 | `how smooth I talked.\\ They wouldn't listen` | `how smooth I talked,\\ they wouldn't listen` (one sentence) | comma |
| v. 1, lines 3–4; v. 3, line 1 | `the fact, that I was` / `got all, that we can use` / `believe, that it's true` | no comma before "that" | comma |
| v. 3, line 5 | `'Cause I got them` | `'cause I got them` (after a comma) | comma |

Footnote candidates:
- "Howard Hughes" (v. 3): Howard Hughes byl americký miliardář, letec a filmový producent.

### www.idnes — www.idnes

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `čelí za své řádění třem obviněním\\` | `třem obviněním,\\` (other lines of the song end with a comma) | comma |
| v. 3, line 5 | `týrat děti v Kuřimi je ve vězení` | `týrat děti v Kuřimi, je ve vězení` | comma |
| v. 4, line 7 | `meningokové infekce` | `meningokokové infekce` | typo |

### yellowsubmarine — Yellow Submarine

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, lines 1–2 | `In the town, where I was born` / `lived a man, who sailed to sea` | `In the town where I was born` / `lived a man who sailed to sea` | comma |
| v. 4, line 2 | `everyone of us has all we need` | `every one of us has all we need` | typo |

### yesterday — Yesterday

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `oh yesterday came suddenly` | `oh yesterday came suddenly.` (other verses end with a period) | comma |
| R, line 1–2 | `she wouldn't say\\ I said something wrong` | `she wouldn't say.\\ I said something wrong` | comma |

### zabilizabili — Zabili, zabili

Footnote candidates:
- "Koločavy" (v. 1): Koločava je vesnice na Podkarpatské Rusi (dnes Ukrajina), domov zbojníka Nikoly Šuhaje, o kterém je muzikál Balada pro banditu.

### zadnyjnevicosoudomazlice — Žádnyj neví, co sou Domažlice

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `žádný neví,co je kroužek` | `žádnyj neví, co je kroužek` (missing space; "žádnyj" as elsewhere) | typo |
| v. 4, line 1 | `Měj se dobře stará košatino` | `Měj se dobře, stará košatino` (as in the second half: "Měj se dobře, stará nůše") | comma |

Footnote candidates:
- "košatino" (v. 4): Košatina je velký proutěný koš.

### zapomenutytrumf — Zapomenutý trumf

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 4, line 1 | `už jsem ho něprovokoval` | `už sem ho něprovokoval` (dialect form "sem" is used everywhere else) | consistency |

Footnote candidates:
- "farať" (v. 1): Fárat znamená sjíždět do dolu, pracovat pod zemí.
- "štajger" (v. 2): Štajger je důlní dozorce, předák horníků.

### zapomnetliva — Zapomnětlivá

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `Bohužel, švagře nerozumím` | `Bohužel, švagře, nerozumím` | comma |
| v. 4, line 1 | `tam jsou jsou jen pavouci` | `tam jsou jen pavouci` | typo |
| v. 2, line 3 | `Na ze mi ne` | if not a deliberate pun, `Na zemi ne` | check |

### zatimcosekoupes — Zatímco se koupeš

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 3 | `Tak, jako se dáváš vodě` | `Tak jako se dáváš vodě` | comma |

Footnote candidates:
- "umakartu" (v. 2): Umakart je laminátová deska, ze které se za socialismu stavěla koupelnová jádra v panelácích; stěny byly tenké a bylo přes ně všechno slyšet.
- "spartu" (v. 2): Sparta byla značka levných cigaret.

### zdaloseti — Zdálo se ti

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3 | `Zdálo se ti, zdálo, že ta voda živá, …` | v. 3 is identical to v. 2; write `= \cue{2}` | structure |

### zejtramamzkousku — Zejtra mám zkoušku

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 3, line 1 | `říkám to to` | `říkám ti to` | typo |

### zelenefrancouzskeplane — Zelené francouzské pláně

Footnote candidates:
- "vlčí máky" (v. 3): Vlčí mák je symbolem památky vojáků padlých v první světové válce, protože hojně kvetl na bojištích ve Flandrech a v severní Francii.

### zeleneudoli — Zelené údolí

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 3 | `v Zeleném údolí\\` | `v Zeleném údolí,\\` | comma |

### zelviblues — Želví blues

| Where | Now | Should be | Kind |
|---|---|---|---|
| B (first), line 1 | `stejně, jak na želvu` | `stejně jak na želvu` (as in the second B) | comma |

### zivotjejennahoda — Život je jen náhoda

| Where | Now | Should be | Kind |
|---|---|---|---|
| 1st block, line 3 | `\chord{Am}hvě \chord{D\7}zda` | `\chord{Am}hvě\chord{D\7}zda` (stray space splits the word) | typo |
| 3rd block, line 1 | `jednou jsi dole jednou nahoře` | `jednou jsi dole, jednou nahoře` | comma |

### zizen — Žízeň

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 2 | `kde najdu vláhu a zchladím žáhu` | `kde najdu vláhu, a zchladím žáhu` (as in line 4) | comma |

### zizniva — Žíznivá

| Where | Now | Should be | Kind |
|---|---|---|---|
| R, line 1 | `budou tlouci jen, když se napijem` | `budou tlouci, jen když se napijem` | comma |
| R, line 2 | `mějte soucit slečno, jen` | `mějte soucit, slečno, jen` | comma |
| v. 3, line 1 | `Na co vy Vám, slečno, od teď byla šála?` | `Na co by Vám, slečno, odteď byla šála?` | typo |

### zklamanalaska — Zklamaná láska

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 5 | `mám svůj živit trávit jen` | `mám svůj život trávit jen` | typo |
| v. 1, lines 4–5 | `v žalosti mám svůj život trávit jen` written twice | the other verses use `\rep{}` for the last line | structure |
| v. 2, lines 1–4 | `S tebou je v nic … mi ji na místě, kde mi štěstí přálo, pykaje, slasti an ztraceny jsou` | archaic text, partly garbled ("mi ji na místě"); compare with a printed source | check |
| v. 3, line 1 | `Nemožno bylo-li mně libo zdáti` | does not make sense as it stands; compare with a printed source | check |
| v. 4, line 1 | `Na srdci mě nevyjde nikdy více` | does not make sense as it stands (maybe "Ze srdce mi nevyjdeš…"); compare with a printed source | check |

### zkratky — Zkratky

| Where | Now | Should be | Kind |
|---|---|---|---|
| legend | `ČSSR - Československá lidová republika` | `Československá socialistická republika` | typo |
| legend | `candidatus scienciarum` | `candidatus scientiarum` | typo |
| legend | `Bayerische Motorwerke` | `Bayerische Motoren Werke` | typo |
| legend | `OǓNZ` | `OÚNZ` (wrong character Ǔ) | typo |
| legend | `ČSAD - československá autobusová přeprava` | `Československá automobilová doprava` | typo |
| legend | `DKW - deutsche Kraftwagen` | DKW is usually explained as "Dampf-Kraft-Wagen"; at least `Deutsche` with a capital letter | check |
| legend, all lines | `PLR - Polská lidová republika` | `PLR -- Polská …` (hyphen used as a dash) | comma |
| a (2nd), line 1 | `Kelblová z OPBH ministrovi ČSAO` | probably `mistrovi ČSAO` (b (2nd) has "Mistr od ČSAO") | check |
| a (1st), line 2; b (3rd), line 1 | `T 25-50` / `T25-50` | write the number plate one way | consistency |

### zlatestrevicky — Zlaté střevíčky

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 2 | `Ty si vezmu jen v onen slavný den,` | missing `\\` at the end of the line (it runs into "až si sednem…") | structure |
| v. 2, lines 6–7 | `v těch černých šatech\\ v onen den.` + `Ale nejvíce zlaté střevíce,` | missing `\\` after "v onen den."; the break before "v onen den" looks accidental | structure |

### zpatkydotrenek — Zpátky do trenek

| Where | Now | Should be | Kind |
|---|---|---|---|
| R3, line 2 | `Lomikar, Kozina, i Vlasta Redl` | `Lomikar, Kozina i Vlasta Redl` | comma |

Existing footnotes with language errors:
- Chamberlain, Hillary, Amundsen: `Austen Chamberlain, (1863--1937) britský…` → `Austen Chamberlain (1863--1937), britský…` (the same for the other two).
- seržant Pepper: `z Eduardovského období (… přišlo po Viktoriánském období)` → `z eduardovského období (… přišlo po viktoriánském období)` (adjectives are lowercase in Czech).
- Timur: `Tamerlán, též Timur nebo Tímur Lenk byl turkitský vojevůdce` → `Tamerlán, též Timur nebo Tímur Lenk, byl turkický vojevůdce`.

Footnote candidates:
- "Lomikar, Kozina" (R3): Jan Sladký Kozina vedl v 17. století vzpouru Chodů; jeho protivníkem byl pán Lamminger, kterému lidé říkali Lomikar.
- Note on "Timur" (R3): the line probably alludes to the Soviet children's book „Timur a jeho parta“ (Arkadij Gajdar), not to Tamerlane; worth a look when the footnotes are checked.

### zpivatatajan — Zpívá táta Jan

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Jan, (zpívá táta Jan) … zván, (tak je dávno zván)` | no comma before the parenthesis, as in line 2 and the other verses | consistency |
| R3, line 1 | `Kráčíme po ulicích nesem do všech stran` | `Kráčíme po ulicích, nesem do všech stran` | comma |

### ztracenabackorka — Ztracená bačkorka

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 3 | `Našla ji určitě za krátko` | `Našla ji určitě zakrátko` | typo |

Footnote candidates:
- "jářku" (v. 2): Jářku je zastaralé citoslovce, znamená „říkám“, „povídám“.

### zumzumI — Zum zum I

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 1 | `Chemie se stala mám hobby` | `Chemie se stala mým hobby` | typo |

Footnote candidates:
- "JZD" (v. 2): JZD (jednotné zemědělské družstvo) byl za socialismu státem řízený zemědělský podnik vytvořený ze sloučených soukromých hospodářství.

### zumzumII — Zum zum II

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 2, line 1 | `Bylo to jak výbuj` | not a word; probably `výboj` (electric discharge, fits Edison) | check |
| v. 2, line 1 | `přišel Thoma Alva` | Thomas Alva Edison; "Thoma" may be shortened on purpose, compare with recording | check |
| v. 4*, v. 8* | `\vers[4*]`, `\vers[8*]` | the only starred verse numbers in the book; check that this is intended | structure |
| v. 4*, line 2 | `Lumiere by zčervenal` | `Lumière by zčervenal` | typo |
| v. 4*, line 3 | `vesla, ještě ňákou dobu moh' by sedět Tesla` | `vesla ještě ňákou dobu moh' by sedět Tesla` | comma |
| v. 6, line 1 | `kreslit si to phísku` | `kreslit si to v písku` | typo |
| v. 7, line 3 | `neměli bychom šajn o opeře` | `Neměli bychom šajn` (the previous line ends with a period) | comma |
| v. 8*, line 1 | `nebyla by kulatá, jak dneska` | `nebyla by kulatá jak dneska` | comma |
| v. 9, line 2 | `jen balvany a lide mají` | `jen balvany a lidé mají` | typo |

Footnote candidates:
- "Brano" (v. 5): Brano je značka samozavíračů dveří.
- "sunarku" (v. 5): Sunar byla značka sušené kojenecké výživy.
- "u Sudoměře" (v. 7): U Sudoměře zvítězili v roce 1420 husité pod vedením Jana Žižky nad mnohem silnějším vojskem katolické šlechty.
- "rány z Aurory" (v. 8*): Výstřel z křižníku Aurora byl podle sovětské legendy signálem k útoku na Zimní palác v Petrohradu, tedy k začátku Říjnové revoluce v roce 1917.

### zuzana — Zuzana

| Where | Now | Should be | Kind |
|---|---|---|---|
| v. 1, line 4 | `Zuzano neplakej` | `Zuzano, neplakej` | comma |
