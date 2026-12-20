# Linux-alkalmazásnaplók: hiba, vizsgálat, javítás

Author / Szerző: Dr. Alwahab Dhulfiqar Zoltan

Ubuntu 24.04 vagy Ubuntu WSL2; Python 3, curl, GNU grep, sed és tail szükséges. Ez helyi oktatószerver, nem éles kiszolgáló. Nem kell felhőfiók vagy fizetős szolgáltatás.

Csomagold ki a ZIP-et, és nyiss terminált a `linux-app-logs` mappában! Hiányzó eszközökhöz: `sudo apt update`, majd `sudo apt install python3 curl grep coreutils sed procps`. A telepítés rendszergazdai jogosultságot igényel, maga a labor nem. Friss példányban dolgozz, mert az app.log felülíródik. Foglalt 8080-as portnál: `LAB_PORT=8081 python3 -u app.py > app.log 2>&1 &`, a kérésekben is 8081-et használj. Ismeretlen folyamatot ne állíts le!

## Fut az app. Miért hibázik mégis?

Egy alkalmazás futhat úgy is, hogy az egyik funkciója hibázik. Most ezt a helyzetet idézzük elő a saját gépünkön. Megkeressük a valódi naplóbejegyzést, kijavítunk egy fájlútvonalat, majd ellenőrizzük a működést. Figyeld a terminált, aztán állítsd meg a videót, és próbáld ki te is!

## Először töltsd le a laborfájlokat!

A leírás első linkjein megtalálod a teljes letölthető csomagot és az írott útmutatót. Ubuntu virtuális gépen, Linux laptopon vagy WSL kettő alatt is dolgozhatsz. Python három, curl, grep és tail szükséges. A bemutatóhoz nem kell fizetős szolgáltatás, felhőfiók, rendszergazdai parancs vagy külön Python-csomag.

## Ellenőrizd az aktuális könyvtárat!

Csomagold ki a letöltést, és nyiss terminált a linux app logs mappában! Ellenőrizd, hol állsz. Látnod kell az alkalmazást, az útvonalat tároló beállítófájlt és a data mappát. A felvétel tiszta Ubuntu-konténerben készült, külső hálózat nélkül. Csak a belső helyi kapcsolatot használjuk, semmit nem teszünk közzé az interneten.

```bash
pwd; ls
```

## Nézd meg az eszközöket!

Ellenőrizd, hogy elérhető a Python és a curl! A verziószámok nálad eltérhetnek. Ez egy kicsi, helyi oktatószerver, amely a Python alapkönyvtárát használja. Így a Linux-hibakeresésre figyelhetünk. Ha hiányzik egy eszköz, előbb telepítsd az Ubuntu szokásos csomagkezelőjével az útmutató alapján, majd folytasd a gyakorlatot!

```bash
python3 --version; curl --version | head -n 1
```

## Indítás és mindkét kimenet naplózása

Indítsd el az alkalmazást a háttérben! A nagyobb jel az alapértelmezett kimenetet az app log fájlba irányítja. A kettő nagyobb és egy jelölés a hibakimenetet is ugyanoda küldi. A végső és jel után visszakapod a parancssort. Azonnal mentsd el az új folyamat azonosítóját! A Python u kapcsolója csökkenti a kimenet pufferelését.

```bash
python3 -u app.py > app.log 2>&1 & app_pid=$!; sleep 1
```

## Ellenőrizd a saját folyamatodat!

Nézd meg az imént indított folyamatot! A szám mellett a felhasználót és a parancsot is ellenőrizd. Az azonosító futásonként változik, ezért a videóból ne másolj konkrét számot! Ha nem látszik a folyamat, olvasd el a naplót. Foglalt port miatt az indítás is meghiúsulhat; ezt a korábbi folyamatkezelési laborban vizsgáltuk.

```bash
ps -p "$app_pid" -o pid,user,args
```

## Teszteld az alapműködést!

A health végpont sikeres HTTP-kódot és OK választ ad. Ez azt bizonyítja, hogy a kérés eljutott a helyi szerverhez, és választ kapott. Ettől még nem működik feltétlenül minden funkció. Ez a végpont csak az alapvető válaszkészséget ellenőrzi. Egy összetettebb alkalmazásnál a fontos függőségeket is külön vizsgálni kellene.

```bash
curl -sS -i --max-time 3 http://127.0.0.1:8080/health
```

## Idézd elő a jelentés hibáját!

Most kérd le a jelentést! A szerver ötszázas HTTP-kóddal válaszol, és a napló megvizsgálását javasolja. Ez a szándékos hiba. A curl alapból akkor is sikeresen léphet ki, ha hibás HTTP-választ kapott. A hálózati kérés teljesítése és az alkalmazás sikeres működése két külön kérdés. Mindjárt megkülönböztetjük őket.

```bash
curl -sS -i --max-time 3 http://127.0.0.1:8080/report
```

## Jelezd a HTTP-hibát a parancsértelmezőnek!

A fail kapcsolóval a hibás HTTP-válasz nem nulla kilépési kódot ad. A silent eltünteti a folyamatjelzőt, a show error viszont megtartja a hibaüzenetet. Az időkorlát megakadályozza a végtelen várakozást. Most már a curl is jelzi az ötszázas választ. Szkriptekben így különböztetheted meg a sikert a hibától.

```bash
curl -fsS --max-time 3 http://127.0.0.1:8080/report
```

## Olvasd el a napló végét!

A tail az utolsó nyolc sort mutatja. Figyeld az időbélyeget, a súlyosságot és az üzenetet! A report failed bejegyzés egy hiányzó fájlt nevez meg a data mappában. Az utána következő kérés ötszázas állapotot rögzít. Így kapcsoljuk össze a látható tünetet az alkalmazás hibájával. A környező sorokat is olvasd el!

```bash
tail -n 8 app.log
```

## Szűrd ki a hibákat sorszámmal!

A grep kiválasztja a nagybetűs ERROR címkét tartalmazó sorokat. Az n kapcsoló megmutatja a sorszámot az adott fájlban. Ettől könnyebb keresni egy hosszú naplóban, de a szűrés elrejtheti a környezetet. A címke az alkalmazás megállapodása, nem általános szabály: más program más szöveggel is jelezhet hibát.

```bash
grep -n "ERROR" app.log
```

## A találat hiánya nem parancshiba

Keress WARNING bejegyzést! Ebben az ellenőrzött példában nincs találat, ezért a grep egyes kóddal tér vissza. Ez nem feltétlenül olvashatatlan fájlt vagy hibás programot jelent. A nulla találatot jelez, az egy a találat hiányát, a kettő általában hibát. Ha szükséged van rá, azonnal olvasd ki a kilépési kódot!

```bash
grep -n "WARNING" app.log
```

## Nézd meg a hibás beállítást!

A beállítás a data per missing txt fájlra mutat, a könyvtárban viszont report txt található. Megvan a konkrét ok: a beállított név nem egyezik a létező fájléval. Jogosultságmódosítás vagy a laptop újraindítása nem javítaná ki ezt. A változtatás legyen kicsi, és a megfigyelt bizonyítékból következzen!

```bash
cat report-path.txt; ls data
```

## Javíts ki egyetlen beállítást!

Csak a hibás relatív útvonalat cseréld ki a mellékelt beállítófájlban! A GNU sed itt helyben módosítja ezt az egy fájlt. Az alkalmazás minden jelentéskéréskor újraolvassa a beállítást, ezért most nem kell újraindítás. Más program gyorsítótárazhatja a beállításokat, ott dokumentált újratöltésre vagy újraindításra lehet szükség.

```bash
sed -i 's|data/missing.txt|data/report.txt|' report-path.txt
```

## Ellenőrizd a valódi funkciót!

Kérd le újra a jelentést ugyanazzal a hibát jelző curl paranccsal! Most megjelenik a jelentés tartalma, és a parancs sikeres. Azt a funkciót ellenőriztük, amely eredetileg hibázott. A fájl átírása önmagában még nem ellenőrzés: ismételd meg a korábbi sikertelen műveletet! A health teszt ezt a különbséget nem mutatta volna meg.

```bash
curl -fsS --max-time 3 http://127.0.0.1:8080/report
```

## A régi hibák megmaradnak a naplóban

A korábbi hiba továbbra is szerepel a naplóban, utána viszont újabb, sikeres kérés látható. Egy régi hiba nem bizonyítja, hogy az alkalmazás most is rossz. Hasonlítsd össze az időbélyegeket és a kérés állapotát! Éles rendszerben kérésazonosító és példányazonosító is segíthet. Ebben a kis laborban egy szerverrel dolgozunk.

```bash
tail -n 5 app.log
```

## Figyeld az új sorokat élőben!

Ez a rövid bemutató csak az új sorok követését indítja el, küld egy kérést, majd leállítja a saját tail folyamatát. A laptopodon áttekinthetőbb, ha második terminálban futtatod a tailt, és Control C-vel állítod meg. Az alkalmazás ettől tovább fut. A naplókövetés megfigyelés, önmagában nem javítja meg a programot.

```bash
tail -n 0 -f app.log & tail_pid=$!; curl -fsS --max-time 3 http://127.0.0.1:8080/report; sleep 2; kill "$tail_pid"; wait "$tail_pid" 2>/dev/null || true
```

## Számold meg a sikeres kéréseket!

Számold meg a status egyenlő kétszáz szöveget tartalmazó sorokat! Ez ebben a fájlban a megfelelő bejegyzéseket számolja, nem egyedi látogatókat vagy teljes felhasználói munkafolyamatokat. A szám csak akkor hasznos, ha érted, mit jelent egy sor. Ne naplózz jelszót vagy személyes adatot! Itt rögzített, ártalmatlan példautakat használunk.

```bash
grep -c "status=200" app.log
```

## Csak a saját alkalmazásodat állítsd le!

Ellenőrizd újra a mentett folyamatot, majd csak ezt az alkalmazást állítsd le! A wait összegyűjti a befejezés állapotát. Ezért mentettük el az azonosítót, és ezért maradtunk ugyanabban a terminálban. Ne használj olyan általános leállítást, amely más munkát is megszakíthat! Ha elveszett a változó, előbb azonosítsd újra a folyamatot!

```bash
ps -p "$app_pid" -o pid,user,args; kill "$app_pid"; wait "$app_pid" 2>/dev/null || true
```

## Önálló feladat

Most dolgozz önállóan, a megoldás másolása nélkül! Készíts friss laborpéldányt. Állíts be másik, nem létező fájlt a data mappán belül. Indítsd el a szervert, jósolj választ a health és report végpontra, majd keresd ki a hibát grep segítségével. Javítsd az útvonalat, ellenőrizd újra, és magyarázd meg a régi naplóbejegyzés megmaradását!

## Ismételhető hibakeresési módszer

Összekapcsoltál egy hibás kérést a konkrét naplóüzenettel, kijavítottad az okot, és újratesztelted ugyanazt a funkciót. Ezt a módszert konténeres és felhős laborban is használhatod: idézd elő a hibát, gyűjts bizonyítékot, javíts célzottan, majd tesztelj! A teljes labor, a letölthető anyagok és a hivatalos dokumentáció linkjei a leírásban vannak.

## Official documentation / Hivatalos dokumentáció

- https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html
- https://www.gnu.org/software/grep/manual/grep.html
- https://curl.se/docs/manpage.html
- https://docs.python.org/3/library/http.server.html

Keep app.log after stopping the server. No host files need deleting. / Leállítás után őrizd meg az app.log fájlt; más fájlt nem kell törölni.
