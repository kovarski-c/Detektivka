# -*- coding: utf-8 -*-
"""PŘÍPAD Č. 13 — ZLATÁ HUSA

Jediný zdroj pravdy pro celou detektivku: příběh, podezřelí, data i ŘEŠENÍ.
Generátor (build_html.py) z těchto dat sestaví pracovní listy i řešení,
proto si zadání a řešení nemohou navzájem odporovat.

LOGIKA PŘÍPADU (prověratelná):
  Klíč 4 visel v dílně na háčku -> během přípitku 19:45-20:05 se k němu mohl dostat
  kdokoliv z personálu (tomuto důkazu nikdo neprokáže nic).
  Kamera 1 byla 20:06-20:38 zakryta -> to je jediné okno krádeže.
  Sál 3 má jedny dveře do chodby (kamera 2) + okno (bláto nastražené rukou)
  + zadní dveře do šatny, které jsou ve slepém koutu kamery 1.
  Kamery zachytily všechny, kdo opustili budovu; nikdo nic těžkého nenesl
  -> husa je pořád uvnitř.
  Zelený batoh visí v šatně i v 20:44 -> Tereza nikdy neodešla, i když tvrdí opak.
"""

CASE_NO = 13
TITLE = "ZLATÁ HUSA"
SUBTITLE = "Detektivní pracovní listy · 10 stran · věk 9–11"
MUSEUM = "Muzeum Stříbrný Důl, Stříbrné Hamry"

# ----------------------------------------------------------------------------- příběh
STORY = [
    "Každý pátek večer se ve Stříbrných Hamrech chodilo do muzea. Muzejní noc byla svátek: "
    "svítilo se do půlnoci, v kavárně voněly bramboráky a v sále číslo 3 seděla na rudném "
    "polštáři <b>Zlatá husa</b> — dva a půl století stará mosazná socha potažená tenoučkou "
    "vrstvou pravého zlata. Pes se jí smál, kočky před ní utíkaly a celé město věřilo, že "
    "kdo se husy dotkne celou dlaní třikrát, ten najde zaběhnutou kočku, ztracenou peněženku "
    "nebo aspoň ztracenou cestu domů.",

    "V pátek 18. září v 21:00 ale husa v sále nebyla.",

    "Vitrína stála prázdná. Sklo bylo celé, nic nebylo rozbité ani vypáčené. Zámek byl "
    "<b>zamčený a otevřený klíčem</b> — což umí jen ten, kdo má klíč nebo si ho opatřil. "
    "Okno do zahrady stálo dokořán, na parapetu ležely šlépeje od bláta a venku od půl osmé "
    "lilo. Jenže to bláto v šlépejích bylo <b>tak akorát suché</b>, všechny stopy byly "
    "stejně hluboké a vždycky stejně daleko od sebe. Tak přece nikdo nechodí.",

    "Na koberci zůstalo jedno šedé péro, dva pruhy malých kulatých skvrn a kousek od nich "
    "malý stříbrný klíč bez štítku. A na pokladně visel vzkaz psaný kolečky, háčky a "
    "závorkama, kterému nerozuměl nikdo — ani starosta, ani paní pokladní, ani policejní pes.",

    "Byly jasné dvě věci: husa budovu neopustila (všechny dveře hlídaly kamery) a zloděj "
    "nechal vzkaz <b>schválně</b>. Byla to hra. A vy jste detektiv, který ji má vyhrát.",
]

# Co víme — tvrdá fakta, se kterými se pracuje na všech stranách
FACTS = [
    ("17:00", "Muzeum otevírá. Hosté jsou ve všech sálech."),
    ("18:30", "Tučný otevírá stánek s bramboráky v kavárně."),
    ("19:30", "ZAČALO PRŠET. Déšť vydržel celou noc — kdo vyšel ven, má mokré boty a bláto."),
    ("19:41", "Zahradní branka: ven vybíhá pes bez vodítka. Nikdo za ním nejde."),
    ("19:45–20:05", "PŘÍPITEK. Starosta podává přípitek v kavárně, celý personál je u toho — kromě Terezy."),
    ("19:55", "Zahradník zamýká zahradní branku visacím zámkem. Klíč má jen on."),
    ("20:03", "Kamera 1: husa je ještě v zamčené vitríně."),
    ("20:06", "KAMERA 1 SE ZATMÍ. Někdo ji zakryl pláštěnkou — od té chvíle do sálu 3 nikdo nevidí."),
    ("20:38", "Kamera 1: pláštěnka spadla. Vitrína dokořán, polštář prázdný, husa fuks."),
    ("20:41", "Uklízeč zhasíná v sále 3 a zamýká hlavní vchod. Poslední hosté jdou ven."),
    ("20:44", "Kamera 2 do šaten: zelený batoh s nálepkou pořád visí na háčku číslo 12."),
    ("21:00", "Husa není. Volá se policie — a vy."),
]

CRIME_WINDOW = ("20:06", "20:38")   # zakrytá kamera = okno krádeže

# ----------------------------------------------------------------------------- podezřelí
SUSPECTS = [
    dict(
        id="PÁKA", name="Rudolf Páka", age=54, role="zámečník a údržbář",
        look="knír, brýle na šňůrce, mastná bunda, na kroužku šest klíčů",
        shoes=42, print="VLNA",
        keys="Klíče 1–6 všechny. Klíč 4 od vitríny ale nechal viset na háčku v dílně.",
        says=[
            "Klíče nosím na kroužku, kromě čtyřky. Čtyřka visela v dílně na háčku, "
            "aby si ji mohl vzít kdokoliv, kdyby něco teklo nebo neteklo.",
            "Od šesti do půl deváté jsem topil v kotelně a spravoval radiátor v sále 1. "
            "Kamera 3 mě viděla ve 20:12 i ve 20:34.",
            "Vitrínu jsem naposledy čistil v 18:00, hadrem z vnitřní strany. "
            "Není divu, že mám otisk na kliku.",
        ],
        guilt=False,
    ),
    dict(
        id="PEPRNÁ", name="Blanka Peprná", age=38, role="pokladní",
        look="culík, gumové rukavice i uvnitř, u pultu kelímek slunečicových semínek",
        shoes=39, print="VLNA",
        keys="Klíč 1 (vchod) a 6 (sklad).",
        says=[
            "Od 17:00 do 20:20 jsem neopustila pult. Prodala jsem 214 vstupenek "
            "a dvakrát jsem je spočítala — sedí to.",
            "V 20:20 jsem šla s panem Tučným do skladu pro ubrousky. Trvalo to dvanáct "
            "minut, viděla nás kamera 2, když jsme šli tam i zpátky.",
            "Rukavice nesundávám, ani když loupnu semínko. Nikde nemám svůj otisk.",
        ],
        guilt=False,
    ),
    dict(
        id="HRACHOVEC", name="doc. Otakar Hrachovec", age=61, role="kurátor výstavy",
        look="plešinka, lupa na šňůrce, hůl, v náručí svazek katalogů",
        shoes=44, print="VÍŘ",
        keys="Klíč 3 (dílna) a 5 (šatna). Kancelář má jedny dveře a ty hlídá kamera 2.",
        says=[
            "Od 19:15 jsem balil katalogy ve své kanceláři. Nikdo ke mně nepřišel, "
            "nikoho jsem neviděl.",
            "Ve 20:33 jsem vyšel se svazkem katalogů do chodby a šel do kavárny. "
            "Obě ruce jsem měl plné — na husu bych si musel lehnout.",
            "Oknem z kanceláře se nikdo nedostane. Jsou to čtyři metry a záhon přede "
            "mnou je od deště jako zrcadlo — bez jediné stopy.",
        ],
        guilt=False,
    ),
    dict(
        id="KLUKOVÁ", name="Tereza Kluková", age=16, role="studentka-průvodkyně",
        look="krátký účes, zelený batoh s nálepkou, kolečkové brusle, žvýkačka",
        shoes=38, print="VÍŘ",
        keys="Klíč 2 (zahradní branka) — chodí jím ven na pauze se psem.",
        says=[
            "V 19:41 jsem odešla domů zahradní brankou. Šli jsme se psem na pole "
            "a to je celý, co vím.",
            "Kdybych něco udělala, neuteklu bych brankou, kterou mám v kapsce. "
            "To by byla hloupost, ne?",
            "Batoh i pláštěnku mám ve skříňce ve šatně. Nikdo se k nim nedostane.",
        ],
        guilt=True,
    ),
    dict(
        id="TUČNÝ", name="Mojmír Tučný", age=45, role="kavárník",
        look="zástěra v mouce, kulaté bříško, vařečka za lémem, u dveří kavárny gumáky",
        shoes=46, print="SMYČKA",
        keys="Klíč 6 (sklad).",
        says=[
            "Od 18:30 jsem z kavárny ani nevyšel. Od 20:15 do 20:35 jsem volal "
            "dodavateli oleje — videohovor, máme to uložené v telefonu.",
            "V 20:20 jsem skočil s paní pokladnou pro ubrousky. Pořád jsem u toho, "
            "kamera 2 nás dvakrát chytila v chodbě.",
            "Ty gumáky u okna nejsou moje. Nechal jsem je přede dveřmi kavárny "
            "a v 20:30 v nich stál zahrádkář, když mi nesl brambory.",
        ],
        guilt=False,
    ),
]

# Logická tabulka (str. 9): True = bod MÍŘÍ PROTI podezřelému
GRID_COLS = [
    ("klíč 4", "Dostal/a by se ke klíči 4 v dílně (19:45–20:05, všichni u přípitku)?"),
    ("bez alibia", "Nechytila ho/ji žádná kamera v okně 20:06–20:38?"),
    ("otisk VÍŘ", "Sedí otisk VÍŘ z vnitřku vitríny na jeho/její ukazovák?"),
    ("kolečka 48 mm", "Sedí kulaté skvrny Ø 48 mm na jeho/její obuv?"),
]

GRID = {  # True = kritérium splněno (míří proti)
    "PÁKA":      [True,  False, False, False],
    "PEPRNÁ":    [True,  False, False, False],
    "HRACHOVEC": [True,  False, True,  False],
    "KLUKOVÁ":   [True,  True,  True,  True],
    "TUČNÝ":     [True,  False, False, False],
}

# ----------------------------------------------------------------------------- kamery
MIRROR_CAM = 4   # tato kamera má vadný zrcadlový filtr

CAMERAS = [
    dict(n=1, room="Sál 3", time="20:03", scene="vitrina_plna",
         note="Vitrína zamčená, husa uvnitř. Vlevo u zdi visí plakát MUZEJNÍ NOC — "
              "za ním je kout, do kterého kamera nevidí."),
    dict(n=3, room="Pokladna", time="20:12", scene="paka",
         note="Páka jde s hořákem kolem pultu do sálu 1. Za pultem sedí Peprná, "
              "vlevo je vidět dveře od kotelny."),
    dict(n=2, room="Chodba", time="20:20", scene="peprna_tucny",
         note="Peprná a Tučný spěchají do skladu. Dveřmi je vidět do šaten."),
    dict(n=2, room="Chodba", time="20:33", scene="hrachovec",
         note="Hrachovec vychází z kanceláře, obě ruce plné katalogů, hůl v podpaží."),
    dict(n=3, room="Pokladna", time="20:34", scene="paka",
         note="Páka se vrací z sálu 1. Stále s hořákem, stále bez náruče. "
              "Peprná pořád za pultem."),
    dict(n=1, room="Sál 3", time="20:38", scene="vitrina_prazdna",
         note="Pláštěnka spadla z kamery. Vitrína dokořán, polštář prázdný."),
    dict(n=2, room="Chodba → šatna", time="20:44", scene="satna",
         note="Poslední hosté odešli. Na háčku 12 pořád visí zelený batoh s nálepkou."),
    dict(n=4, room="Zahradní branka", time="19:41", scene="pes", mirror=True,
         note="Kamera 4 má vadný filtr — obraz je obráceně jako v zrcadle. "
              "Je tu jen pes, bez vodítka, bez člověka."),
]

HAS_ALIBI = ["PÁKA", "PEPRNÁ", "HRACHOVEC", "TUČNÝ"]
NO_ALIBI = ["KLUKOVÁ"]

# ----------------------------------------------------------------------------- otisky
PRINT_TYPES = {
    "VLNA": "Vlna — rovné proužky jako hladina",
    "SMYČKA": "Smyčka — čáry se stáčí do háčku jako ucho",
    "VÍŘ": "Víř — čáry točí do spirály",
}

PRINTS_SCENE = [
    dict(id="A", where="klika vitríny zvenku", type="SMYČKA",
         verdict="Hodí se na třídu lidí a kliku denně sáhne dvě stě rukou. "
                 "Tenhle otisk neříká NIC.",
         value=None),
    dict(id="B", where="uvnitř vitríny, na rubu skla", type="VÍŘ",
         verdict="Dovnitř se dostane jen ten, kdo vitrínu otevřel. "
                 "Víř má právě dva lidé z personálu.",
         value="VÍŘ"),
    dict(id="C", where="tělo zámku, vnitřní strana", type="VLNA",
         verdict="Vlnu má Páka i Peprná — jenže Páka vitrínu čistěl v 18:00 "
                 "hadrem z vnitřní strany. To je vysvětlení, ne obvinění.",
         value=None),
]

# ----------------------------------------------------------------------------- klíče
LOCKS = [
    dict(n=1, name="Hlavní vchod", who="Peprná"),
    dict(n=2, name="Zahradní branka", who="Kluková"),
    dict(n=3, name="Dílna", who="Páka, Hrachovec"),
    dict(n=4, name="Vitrína č. 3", who="Páka — nechal ho na háčku v dílně"),
    dict(n=5, name="Šatna", who="Hrachovec"),
    dict(n=6, name="Sklad", who="Peprná, Tučný"),
]

# Binární kód na nalezeném klíči — zuby zleva doprava, vysoký = 1, nízký = 0
MYSTERY_KEY_BITS = [1, 0, 1, 1, 1, 1]     # 101111 = 47
MYSTERY_KEY_VALUE = 47
LOCKER_TOKEN = "47"

# ----------------------------------------------------------------------------- šifra 1: včelín
PIGPEN_MESSAGE = "HUSA JE STALE UVNITR U VCHODU KDE SE VESEJI PLASTENKY"
PIGPEN_TOKEN = "ŠATNA"   # podle mapy: místnost u vchodu, kde se věší pláštěnky

# ----------------------------------------------------------------------------- šifra 2: dráty (nejtěžší)
WIRE_MESSAGE = "SOBOTAKBRANA"      # v sobotu k bráně
WIRE_BROKEN = [3, 9]               # přepálené dráty → záložní tabulka
WIRE_TOKEN = "SOBOTA · BRÁNA"

# ----------------------------------------------------------------------------- přesmyčky
ANAGRAMS = [
    ("ROPE", "PERO"),
    ("ČÍLK", "KLÍČ"),
    ("APLU", "LUPA"),
    ("HOBAT", "BATOH"),
    ("SLUBER", "BRUSLE"),
    ("KLEPTANAS", "PLASTENKA"),
]
ANAGRAM_TOKEN = "BRUSLE"
ANAGRAM_FOUND = ["PERO", "KLÍČ", "BRUSLE"]   # skutečně nalezené u vitríny

# Eliminace prvků — vyhoď, co nepatří
ODD_OUT = [
    dict(items=["pero", "klíč", "stopy koleček", "paruka", "semínka"],
         odd="paruka",
         why="Peruka u vitríny nalezena nebyla — zbylé čtyři věci ano."),
    dict(items=["Páka", "Peprná", "Hrachovec", "Ambrožová", "Tučný"],
         odd="Ambrožová",
         why="Paní Ambrožová v muzeu nepracuje, není mezi podezřelými."),
    dict(items=["šatna", "chodba", "kavárna", "slepý kout", "kotelna"],
         odd="slepý kout",
         why="Jediné místo, které NEVIDÍ žádná kamera. Zloděj ho musel znát."),
    dict(items=["vchod", "zahradní branka", "okno sálu 3", "schod", "sklad"],
         odd="sklad",
         why="Sklad není východ z budovy. Kudy šlo husu vynést?"),
]

# Měření — kolečka bruslí
MEASURE_MM = 48
WHEEL_OPTIONS = [("podpatek", 12), ("špička hole", 18), ("kolečko brusle", 48), ("kolo", 200)]

# ----------------------------------------------------------------------------- závěr
# Stopy (T1–T10) — jedna na každý list, na listu 10 se spojí do rozsudku.
# p = číslo listu, na kterém stopa vzniká. POZOR: pořadí musí sedět s tokboxy
# na stránkách, hlídá to kontrola v build_all.py.
TOKENS = [
    dict(p=1, key="CO NESEDÍ", value="3",
         long="tři nesmysly: suché bláto v dešti, klíč v zamčeném zámku, nastrčené stopy"),
    dict(p=2, key="ČAS, KTERÝ LŽE", value="19:41",
         long="hodina, kdy prý Kluková odešla se psem zahradní brankou"),
    dict(p=3, key="OKNO KRÁDEŽE", value="20:06–20:38",
         long="doba, kdy byla kamera 1 zakrytá pláštěnkou"),
    dict(p=4, key="OTISK", value="VÍŘ",
         long="typ otisku na rubu skla uvnitř vitríny"),
    dict(p=5, key="SKŘÍŇKA", value="47",
         long="binární kód ze zubů sedmého klíče: 101111"),
    dict(p=6, key="MÍSTNOST", value="ŠATNA",
         long="místnost u vchodu, kde se věší pláštěnky (vzkaz včelínem)"),
    dict(p=7, key="SMĚR", value="ZPĚT",
         long="čtyři písmena na jediné průchodné cestě bludištěm"),
    dict(p=8, key="VĚC", value="BRUSLE",
         long="patřily kulaté skvrny Ø 48 mm na koberci"),
    dict(p=9, key="KD · KDE", value="SOBOTA · BRÁNA",
         long="vzkaz z drátěné desky: v sobotu k bráně"),
    dict(p=10, key="JMÉNO", value="KLUKOVÁ",
         long="jediná, kdo plní všechna čtyři kritéria"),
]

VERDICT = dict(
    kdo="Tereza Kluková, studentka-průvodkyně (16)",
    kde="skříňka číslo 47 ve šatně, za pláštěnkami",
    kdy="v sobotu během svatby na zámku",
    kudy="zahradní brankou — klíč 2 má, v sobotu bývá odemčeno",
    dusledek="Husa nikdy neopustila budovu. Ležela v šatně, dva kroky od místa činu.",
    proc="Vsadila se s kamarádem o pět set korun, že unese Zlatou husu a nechá vzkaz, "
         "který nikdo neluští. Chtěla ji vrátit sama, až bude jistá, že ji nikdo nečeká.",
    jak="Vzala z dílny klíč 4, dokud byl celý personál u přípitku. Zakryla kameru 1 "
        "pláštěnkou a za plakátem je slepý kout — o tom věděla jako průvodkyně. "
        "Po koberci dojela k vitríně na bruslích (kolečka jsou tichá a nezanechají "
        "šlépeje, jen kroužky), husu schowała za plakát a zadními dveřmi, které "
        "kamera nevidí, ji přesunula do své skříňky 47. Okno a bláto nastražila "
        "gumáky pana Tučného, aby to vypadalo na vetřelce z venku.",
   chyba="Její jediná chyba: neodešla. Zelený batoh s nálepkou jí zůstal viset na "
         "háčku 12 — a kamera ho tam zachytila i ve 20:44, tedy poté, co prý odešla.",
)

EPILOGUE = [
    "V sobotu ve 14:20 se u zámecké brány zastavilo kolo s batohem. Tereza přišla "
    "na pozvání, které samo bylo napsané šifrou — aby si prý mohla prohlédnout husu "
    "ještě naposledy, než ji dají do trezoru.",
    "Nikdo na ni nemluvil. Jen ji požádali, ať otevře skříňku číslo 47, že si tam "
    "paní kurátorka chce vzít zapomenutou šálu.",
    "Ve skříňce ležela Zlatá husa zabalená v šedé pláštěnce, vedle ní brusle "
    "s otěrem koleček přesně 48 mm a rozepsaný vzkaz: „Vydržela jsem týden. Vy "
    "ne, že ne?“",
    "Husa se vrátila do vitríny v pondělí. Zámečník Páka jí vyměnil zámek na kód "
    "a přibyla pátá kamera — přímo na slepý kout za plakátem. Tereza dostala trest, "
    "jaký si skoro sama vybrala: měsíc nesmí vést prohlídky a místo toho musí každé "
    "úterý vodit mateřskou školu a vysvětlovat pětiletým dětem, proč se nekrade. "
    "Kamarád jí prohraných pět set korun nikdy nevrátil.",
]
