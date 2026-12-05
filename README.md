# Detektivka — Případ č. 13: Zlatá husa

Detektivní pracovní listy pro děti 9–11 let. Deset stran A4, jedna historie,
jedno řešení: na konci dítě pojmenuje zloděje a řekne kde, kdy, kudy, jak
a proč to udělal.

Veškeré obrázky i texty vznikají z Pythonu. V repozitáři nejsou žádné
grafické soubory ani knihovny — jen standardní knihovna a jeden HTML soubor,
který se otevře v prohlížeči a vytiskne.

## Tisk

```sh
python3 build/build_all.py
```

Příkaz nejdřív napíše kontrolu případu (46 testů, viz níže) a do `dist/`
zapíše dva soubory:

| soubor | co to je |
|---|---|
| `dist/Pracovni_listy_Zlata_husa.html` | 10 listů pro dítě, k vytištění |
| `dist/Reseni_a_rudova_prirucka.html` | řešení pro dospělého, k nahlédnutí |

Oba dva soubory jsou v repozitáři také uložené, takže když chcete jen tisknout,
stačí je stáhnout a otevřít lokálně — Python na to nepotřebujete. Na GitHubu si je
stáhněte přes `Raw` (nebo celý repozitář `git clone`), protože otevření souboru přímo na
github.com vám ukáže jen zdrojový kód, ne listy. Spouštět generátor se vyplatí
ve chvíli, kdy si případ upravujete po svém.

Otevřít HTML v prohlížeči → `Ctrl+P` → formát A4, okraje „Žádné“, měřítko
100 %, vypnuté hlavičky a patičky prohlížeče. Na jedné stránce je jeden list,
barvy jsou jen černá a bílá (stačí kazeta s černou). Kdyby se přece jen něco
nevešlo, list se zmenší sám — skript `fit()` po otevření změří každou stránku
a přesah zmenší, nejméně však na 70 %.

## Struktura

```
build/case_data.py   příběh, podezřelí, kamery, otisky, šifry i ŘEŠENÍ
build/svg_parts.py   kreslí obrázky: mapa, bludiště, včelín, draťák, kamery,
                     otisky, zámky, klíče, skvrny, postavy
build/build_all.py   skládá z toho obě HTML a kontroluje případ
build/preview.py     pomůcka: vykreslí obrázky do PNG (ImageMagick),
                     aby se na ně dalo podívat bez tiskárny
```

`case_data.py` je jediný zdroj pravdy. Zadání i řešení se generují z něj,
takže si nemůžou navzájem odporovat: změní-li se výpověď nebo čas u kamery,
změní se to na obou místech samo.

## Listy

| list | název | co dítě dělá | stopa |
|---|---|---|---|
| 1 | Místo činu | čte příběh, zakreslí do mapy plakát, slepý kout a okno | CO NESEDÍ = 3 |
| 2 | Výslechy | pět karet podezřelých, boty, otisky, klíče | ČAS, KTERÝ LŽE = 19:41 |
| 3 | Co říkají kamery | seřadí 8 snímků podle času (jeden je zrcadlový) | OKNO KRÁDEŽE = 20:06–20:38 |
| 4 | Otisky prstů | přiřadí 3 otisky k 5 lidem, u každého ANO/NE | OTISK = VÍŘ |
| 5 | Klíče a zámky | zuby klíčů jsou binární kód, přiřadí 7 klíčů | SKŘÍŇKA = 47 |
| 6 | Šifra č. 1 — včelín | grafická šifra včelínem, vzkaz pod pryskyřicí | MÍSTNOST = ŠATNA |
| 7 | Bludiště | jediná průchodná cesta nese čtyři písmena | SMĚR = ZPĚT |
| 8 | Stopy na zemi | přesmyčky, eliminace, měření kulatých skvrn | VĚC = BRUSLE |
| 9 | Šifra č. 2 — dráty | logická tabulka 5 × 4 a draťový panel | KD · KDE = SOBOTA · BRÁNA |
| 10 | Rozsudek | napíše konečné oznámení: kdo, kde, kdy, kudy, proč | JMÉNO = KLUKOVÁ |

Devět stop se skládá v jeden celek, ta desátá je podpis dítěte.

## Kontroly

`build_all.py` skončí textem `PŘÍPAD JE KONZISTENTNÍ` a nulovým návratovým
kódem jen tehdy, když projde všech 46 testů. Mimo jiné kontroluje, že:

* přesmyčky jsou skutečné přesmyčky (stejná písmena, ne jen podobná slova),
* draťový panel se luští na `SOBOTA K BRÁNA` i s přepálenými svorkami,
* včelín pokrývá celou abecedu zprávy a každý symbol je jiný,
* bludiště má jedinou průchodnou cestu a ta píše `ZPĚT`,
* logická tabulka nechává právě jednoho viníka a každý ostatní má aspoň
  jedno „ne“,
* binární kód sedmého klíče je 47 a ten klíč nepasuje na žádný ze šesti zámků,
* slepý kout na mapě nevidí žádná kamera, zatímco vitrínu kamera 1 vidí;
  dvířka mezipatří leží uvnitř slepého koutu a neotvírají se do chodby,
  kterou hlídá kamera 2,
* půdorys má dveře v každé místnosti a každé z nich sedí na zdi, za níž je
  další místnost nebo volné nebe; sály i kancelář mají jedny jediné dveře,
  a to do chodby, u zahradní branky stojí kamera 4 a do slepého koutu
  nevedou žádné dveře kromě těch skrytých,
* pravítko u skvrn i skvrny samotné vzešly z jednoho měřítka, takže se dají
  změřit pravítkem přímo na papíře,
* zrcadlový snímek má v datech skutečný čas, ale na papíře se tiskne jinde,
  než do časové posloupnosti patří,
* stop je přesně tolik co listů a každá sedí na svém listu.

Nesedí-li něco, generátor skončí s nenulovým návratovým kódem a vypíše, co
konkrétně — takže se nemůže stát, že by se vytiskl list, jehož řešení
nedává smysl.

## Nový případ

1. V `case_data.py` přepsat příběh, podezřelé, kamery, šifry a `VERDICT`.
2. Spustit `python3 build/build_all.py` a řídit se hláškami kontrol.
3. `python3 build/preview.py` zapíše PNG všech obrázků do `/tmp/preview`
   a složí z nich `/tmp/preview/_kontakt.png` — kontrola vzhledu bez tiskárny.
