"""Decembrový plán 2026 (8.–31.12.) – Ambi Design (FB + IG).
16 reels (v novembri 12), 3 karusely, 1 post, 4 stories. Témy sa neopakujú s októbrom ani novembrom.
Formát „X alebo Y?“ mal v novembri najväčší dosah, preto ho je viac."""

HT = "#malefirmy #podnikanie #slovensko"


def L(a, b): return [[a, "w"], [b, "o"]]


def R(day, slug, cover, scenes, texts, caption):
    return dict(id=f"2026-12-{day:02d}_18-00_reel-{slug}", at=f"2026-12-{day:02d}T18:00:00+01:00", type="reel",
                cover=cover, scenes=scenes, texts=texts, caption=caption)


def S(day, slug, cover, label="Test webu → ambidesign.eu/test-webu"):
    return dict(id=f"2026-12-{day:02d}_11-00_story-{slug}", at=f"2026-12-{day:02d}T11:00:00+01:00", type="story",
                cover=cover, label=label, caption="")


def C(day, slug, caption):
    return dict(id=f"2026-12-{day:02d}_12-00_karusel-{slug}", at=f"2026-12-{day:02d}T12:00:00+01:00", type="carousel",
                caption=caption)


PLAN = [
 # ---------------- TÝŽDEŇ 1 (8.–14.12.): reklama – rozhodnutia
 R(8, "smart-vs-manual", ("Smart", "alebo", "manuálna?", "Ktorú kampaň v Google Ads\nzvoliť pre malú firmu"),
   ["gear", "target", "checklist"],
   [L("Smart kampaň:", "rýchly štart, málo kontroly."), L("Manuálna kampaň:", "viac práce, presné cielenie."), L("Pre malú firmu", "často vyhrá manuálna.")],
   """Smart alebo manuálna kampaň v Google Ads? ⚙️

Smart kampaň nastavíte za 10 minút, ale o tom, kde sa reklama zobrazí a na aké slová, rozhoduje Google. Manuálna dá viac práce, no vy určujete kľúčové slová, rozpočet aj cielenie.

📌 Porovnanie a kedy ktorú zvoliť: ambidesign.eu/blog/smart-kampane-vs-manualne-kampane-google-ads

Akú kampaň máte vy? 👇

#googleads #ppc #reklama """ + HT),
 R(9, "youtube-cena", ("Reklama", "YouTube:", "koľko stojí?", "Platíte len vtedy,\nkeď ju niekto pozrie"),
   ["chart_up", "clock", "audience"],
   [L("Platíte za zhliadnutie,", "nie za zobrazenie."), L("Preskočia ju do 5 sekúnd?", "Neplatíte nič."), L("Stačí video", "aj z mobilu.")],
   """Reklama na YouTube nie je len pre veľké značky. 🎬

Pri preskočiteľnej reklame platíte až vtedy, keď ju človek pozrie aspoň 30 sekúnd alebo na ňu klikne. Kto ju preskočí, vás nestojí nič.

📌 Koľko reálne stojí a ako začať: ambidesign.eu/blog/reklama-na-youtube-cena

Skúšali ste už reklamu na YouTube? 👇

#youtube #googleads #videoreklama """ + HT),
 R(10, "zablokovany-ucet", ("Meta", "zablokovala", "reklamy?", "Čo robiť, keď Meta\nzastaví vaše reklamy"),
   ["gauges", "documents", "checklist"],
   [L("Nepanikárte", "a nezakladajte nový účet."), L("Prečítajte si dôvod", "v Kvalite účtu."), L("Požiadajte o kontrolu", "a doplňte doklady.")],
   """Facebook vám zablokoval reklamný účet? 🚫

Prvá chyba je založiť si hneď nový. Meta to vyhodnotí ako obchádzanie pravidiel a zablokuje aj ten. Správny postup je cez Kvalitu účtu a žiadosť o kontrolu.

📌 Postup krok za krokom: ambidesign.eu/blog/zablokovany-reklamny-ucet-facebook

Stalo sa vám to už? 👇

#metaads #facebookreklama #reklama """ + HT),
 C(11, "kalendar-2027", """Marketingový kalendár na rok 2027 📅

Najlepšie kampane sa nepripravujú týždeň pred sezónou. Toto sú obdobia, na ktoré sa oplatí myslieť vopred:

1️⃣ Január: výpredaje a nové predsavzatia
2️⃣ Február: Valentín
3️⃣ Jar: Veľká noc a jarné upratovanie
4️⃣ Leto: dovolenky a sezónne služby
5️⃣ Jeseň: Black Friday a Vianoce

Potiahnite doprava 👉 pri každom období je, kedy začať.

📌 Uložte si to na rok 2027.

Ktoré obdobie je pre vašu firmu najsilnejšie? 👇

👉 Kampaň na rok 2027 vám pripravíme: https://ambidesign.eu

#marketing #planovanie #reklama """ + HT),
 R(12, "seo-alebo-reklama", ("SEO", "alebo", "reklama?", "Kam dať peniaze,\nkeď chcete zákazníkov z Google"),
   ["magnifier", "chart_up", "target"],
   [L("Reklama:", "výsledky hneď, kým platíte."), L("SEO:", "pomalší štart, dlhší efekt."), L("Najlepšie funguje", "reklama teraz, SEO popri nej.")],
   """SEO alebo reklama v Google? 🔍

Reklama prinesie návštevy hneď, ale len kým platíte. SEO trvá mesiace, no potom vám ľudia chodia aj bez platenia za každý klik.

Väčšina firiem potrebuje oboje, len v inom pomere.

📌 Ako sa dostať na prvé miesto v Google: ambidesign.eu/blog/ako-sa-dostat-na-1-miesto-v-google

Čo vám prináša viac zákazníkov? 👇

#seo #googleads #marketing """ + HT),
 S(13, "web-2027", ("Web", "pripravený", "na 2027?", "Test webu zadarmo:\nvýsledok za minútu")),
 R(14, "instagram-alebo-facebook", ("Instagram", "alebo", "Facebook?", "Kde majú byť\nmalé firmy aktívne"),
   ["networks", "audience", "phone_menu"],
   [L("Facebook:", "staršie publikum, skupiny, udalosti."), L("Instagram:", "vizuál, reels, mladšie publikum."), L("Vyberte jednu", "a robte ju poriadne.")],
   """Instagram alebo Facebook? 📱

Facebook stále funguje pre miestne firmy, skupiny a staršie publikum. Instagram je silnejší vo vizuále a pri mladších zákazníkoch.

Najčastejšia chyba nie je zlá sieť, ale snaha byť všade naraz a nikde poriadne.

👉 ambidesign.eu

Kde máte viac zákazníkov vy? 👇

#instagram #facebook #socialnesiete """ + HT),
 # ---------------- TÝŽDEŇ 2 (15.–21.12.): meranie a web
 R(15, "tiktok", ("TikTok", "pre malú", "firmu?", "Kedy sa oplatí\na kedy je to strata času"),
   ["phone_menu", "clock", "stars"],
   [L("Oplatí sa,", "ak ukážete, ako pracujete."), L("Neoplatí sa,", "ak nemáte čas natáčať."), L("Rozhoduje", "pravidelnosť, nie dokonalosť.")],
   """TikTok pre malú firmu: áno či nie? 🎥

Funguje najmä tam, kde sa dá ukázať práca: remeslo, premeny, zákulisie. Ak nemáte kapacitu natáčať aspoň raz týždenne, výsledky neprídu.

👉 ambidesign.eu

Používate TikTok vo firme? 👇

#tiktok #socialnesiete #marketing """ + HT),
 R(16, "konverzie-nefunguju", ("Konverzie", "v Ads", "nefungujú?", "Najčastejšie dôvody\na ako ich opraviť"),
   ["donut", "magnifier", "gear"],
   [L("Kampaň beží,", "ale konverzie ukazujú 0?"), L("Často chýba značka", "na ďakovnej stránke."), L("Bez konverzií sa", "algoritmus neučí.")],
   """Google Ads ukazuje 0 konverzií, hoci objednávky chodia? 📉

Najčastejšie chýba značka na ďakovnej stránke, meranie sa spúšťa dvakrát alebo ho blokuje cookie lišta. Bez správnych konverzií sa kampaň nemá podľa čoho učiť.

📌 Ako to nájsť a opraviť: ambidesign.eu/blog/google-ads-konverzie-nefunguju

Viete, koľko objednávok vám prinesie reklama? 👇

#googleads #konverzie #ppc """ + HT),
 C(17, "cookie-lista", """Cookie lišta vám môže „ukradnúť“ polovicu dát 🍪

Od zavedenia Consent Mode v2 Google bez súhlasu neuvidí veľkú časť návštev a konverzií. Najčastejšie chyby:

1️⃣ Lišta bez Consent Mode v2
2️⃣ Značky sa spúšťajú pred súhlasom
3️⃣ Tlačidlo „Odmietnuť“ je schované
4️⃣ GA4 a Google Ads nedostávajú signály
5️⃣ Nikto to po nasadení nekontroloval

Potiahnite doprava 👉 ku každej chybe je riešenie.

📌 Nastavenie krok za krokom: ambidesign.eu/blog/consent-mode-v2-nastavenie-ga4-google-ads

Máte na webe Consent Mode v2? 👇

#gdpr #cookies #ga4 #googleads """ + HT),
 R(18, "chatgpt-alebo-gemini", ("ChatGPT", "alebo", "Gemini?", "Ktorý AI nástroj\npomôže firme viac"),
   ["chat", "gear", "documents"],
   [L("ChatGPT:", "texty, nápady, e-maily."), L("Gemini:", "napojený na Gmail a Dokumenty."), L("Rozhoduje,", "kde už máte svoju prácu.")],
   """ChatGPT alebo Gemini? 🤖

Oba zvládnu texty, nápady aj odpovede zákazníkom. Gemini má výhodu, ak firma beží na Gmaile a Google Dokumentoch. ChatGPT je univerzálnejší a ľahší na začiatok.

📌 Ako využiť AI v marketingu malej firmy: ambidesign.eu/blog/ai-v-marketingu-malej-firmy

Ktorý používate vy? 👇

#chatgpt #gemini #ai """ + HT),
 S(19, "zakaznici", ("Koľko", "zákazníkov", "stratíte?", "Chyby na webe odhalí\nbezplatný test")),
 R(20, "google-mapy", ("Nie ste", "v Google", "Mapách?", "Prečo sa firma\nnezobrazuje a čo s tým"),
   ["map_pin", "magnifier", "checklist"],
   [L("Profil nie je", "overený."), L("Zlá kategória", "alebo adresa."), L("Overte profil", "a doplňte údaje.")],
   """Hľadáte svoju firmu v Google Mapách a nie ste tam? 📍

Najčastejšie ide o neoverený profil, zlú kategóriu alebo duplicitný záznam. Kým to neopravíte, zákazníci z okolia nájdu konkurenciu.

📌 Čo skontrolovať: ambidesign.eu/blog/firma-sa-nezobrazuje-v-google-mapach

Nájdete sa v Mapách? 👇

#googlemapy #lokalneseo #googleprofil """ + HT),
 C(21, "web-pred-2027", """Skontrolujte web, kým začne rok 2027 ✅

Pár minút teraz vám ušetrí stres v januári:

1️⃣ Kedy vám vyprší doména
2️⃣ Či funguje záloha webu
3️⃣ Aktualizácie systému a pluginov
4️⃣ Kontakty a otváracie hodiny
5️⃣ GDPR a obchodné podmienky

Potiahnite doprava 👉 pri každom bode je, čo presne pozrieť.

📌 Uložte si to a prejdite ešte pred Silvestrom.

Kedy ste naposledy kontrolovali svoj web? 👇

👉 Kontrolu webu spravíme za vás: https://ambidesign.eu

#webstranka #wordpress #udrzbawebu """ + HT),
 # ---------------- TÝŽDEŇ 3 (22.–28.12.): bezpečnosť webu, pluginy, PHP 8.2 končí 31.12.
 R(22, "php-82-konci", ("PHP 8.2", "končí", "31.12.", "Od januára bez\nbezpečnostných záplat."),
   ["calendar", "warning", "magnifier", "plugins", "server_php", "shield"],
   [L("31. decembra končí", "podpora PHP 8.2."), L("Od januára žiadne", "bezpečnostné záplaty."), L("Nová diera v PHP 8.2?", "Už ju nikto neopraví."),
    L("Staré pluginy nemusia", "zvládnuť PHP 8.4."), L("Záloha → test →", "prechod na PHP 8.4."), L("Prechod urobíme za vás", "ešte pred Silvestrom.")],
   """Ak váš web beží na PHP 8.2, o 9 dní prestane dostávať bezpečnostné záplaty. Oficiálna podpora PHP 8.2 končí 31. decembra 2026.

Web 1. januára nespadne. Práve to je ten problém: navonok bude všetko vyzerať v poriadku, ale každá nová diera v PHP 8.2 už ostane otvorená. Navždy.

Vo videu je za 30 sekúnd všetko, čo potrebujete vedieť. A tu je postup, ktorý stihnete ešte tento týždeň:
✅ Zistite verziu PHP (v administrácii hostingu alebo vo WordPresse v Nástroje → Stav webu)
✅ Urobte zálohu webu aj databázy
✅ Skontrolujte, či pluginy a šablóna podporujú PHP 8.3 alebo 8.4
✅ Prepnite verziu v hostingu a otestujte formuláre, košík a platby

👉 Nechcete to riešiť sami? Prechod urobíme za vás: https://ambidesign.eu/#kontakt

Na akej verzii PHP beží váš web? Napíšte do komentára 👇

#php #wordpress #bezpecnostwebu #webstranka #hosting """ + HT),
 R(23, "91-percent-pluginy", ("91 % dier", "je v", "pluginoch", "Nie vo WordPresse, ale\nv doplnkoch, ktoré ste pridali."),
   ["plugins", "warning", "update"],
   [L("V roku 2025 našli", "11 334 nových dier."), L("91 % z nich", "bolo v pluginoch."), L("Aktualizujte ich", "a nepoužívané zmažte.")],
   """91 % bezpečnostných dier vo WordPresse nie je v samotnom WordPresse, ale v pluginoch. Ukazujú to dáta Patchstack za rok 2025.

Za jediný rok našli 11 334 nových zraniteľností. Väčšina sa skrýva v doplnkoch, ktoré si človek raz nainštaluje a potom na ne zabudne. Kontaktný formulár, slider, galéria z roku 2021…

Čo s tým? Stačia 3 kroky, ktoré zvládnete aj bez programátora:
1️⃣ Aktualizujte pluginy pravidelne, nie raz za rok
2️⃣ Nepoužívané pluginy nielen vypnite, ale zmažte
3️⃣ Plugin, ktorý autor roky neaktualizoval, nahraďte iným

👉 Skontrolujeme vaše pluginy aj PHP a bezpečne ich zaktualizujeme: https://ambidesign.eu/#kontakt

Koľko pluginov máte na webe? Tipnite si a potom to skontrolujte 👇

#wordpress #pluginy #bezpecnostwebu #webstranka """ + HT),
 S(24, "vianoce", ("Pokojné", "Vianoce", "prajeme", "Ďakujeme, že ste s nami.\nTím Ambi Design"), label="ambidesign.eu"),
 R(27, "ake-php-mate", ("Aké PHP", "máte", "na webe?", "Zistíte to za 30 sekúnd.\nUkážeme vám kde."),
   ["magnifier", "server_php", "checklist"],
   [L("WordPress: Nástroje", "→ Stav webu → Server."), L("Alebo v administrácii", "vášho hostingu."), L("8.2 a staršie?", "Treba prejsť na 8.4.")],
   """Verziu PHP na svojom webe zistíte za 30 sekúnd a do 31. decembra by ste ju mali poznať. Potom PHP 8.2 stratí bezpečnostnú podporu.

Väčšina majiteľov webov netuší, na čom ich web beží. Hosting to sám neprepne a web vás neupozorní. Pritom stačí jedno kliknutie navyše.

Kde to nájdete:
🔎 WordPress: Nástroje → Stav webu → Informácie → Server
🔎 Hosting: v administrácii pri doméne, zvyčajne v časti PHP alebo Nastavenia webu

Ak tam vidíte 8.2 alebo nižšie číslo, je čas na aktualizáciu. Vo videu je celý postup.

👉 Chcete to mať z krku? Skontrolujeme a prepneme to za vás: https://ambidesign.eu/#kontakt

Akú verziu ste našli? Napíšte číslo do komentára 👇

#php #wordpress #webstranka #hosting """ + HT),
 R(28, "5-hodin", ("5 hodín", "stačí", "hackerom.", "Toľko trvá, kým zneužijú\nnovú dieru vo WordPresse."),
   ["clock", "warning", "shield"],
   [L("Diera sa zverejní ráno.", "Útoky začnú poobede."), L("Medián do masového", "zneužitia: 5 hodín."), L("Automatické aktualizácie", "a firewall vás chránia.")],
   """Útočníkom stačí 5 hodín od zverejnenia novej diery vo WordPresse, kým ju začnú hromadne zneužívať. To je medián podľa správy Patchstack za rok 2025.

Ráno sa objaví správa o zraniteľnosti v obľúbenom plugine. Poobede už roboty skúšajú tisíce webov. Nikto si váš web nevyberá ručne, stačí, že beží na starej verzii.

Ako to skrátiť z dní na minúty:
⚡ Zapnite automatické aktualizácie pre bezpečnostné záplaty
🛡️ Používajte firewall (WAF) priamo na hostingu alebo cez plugin
💾 Majte zálohu, ktorú viete obnoviť za pár minút

👉 Skontrolujeme, ako je na tom váš web: https://ambidesign.eu/#kontakt

Aktualizujete web hneď, alebo raz za čas? 👇

#bezpecnostwebu #wordpress #hacker #webstranka """ + HT),
 # ---------------- TÝŽDEŇ 4 (29.–31.12.): aktualizácie a správa webu, koniec roka
 R(29, "zaloha-pred-updatom", ("Záloha", "pred", "updatom.", "Bezpečná aktualizácia\nwebu v 3 krokoch."),
   ["documents", "update", "checklist"],
   [L("1. Záloha webu", "aj databázy."), L("2. Test na kópii,", "až potom na živom webe."), L("3. Skontrolujte formuláre,", "košík a platby.")],
   """Pred každou aktualizáciou webu urobte zálohu. Ak pri update niečo zlyhá, vrátite web späť za pár minút namiesto pár dní.

Najčastejší scenár, ktorý riešime: „Kliknul som Aktualizovať všetko a web je biely.“ Bez zálohy je to drahá oprava. So zálohou je to 5 minút.

Bezpečná aktualizácia v 3 krokoch:
1️⃣ Záloha súborov aj databázy (nie len jedného z nich)
2️⃣ Aktualizácia najprv na kópii webu, až potom na živom
3️⃣ Kontrola po aktualizácii: formuláre, košík, platby, mobil

Platí to aj pre prechod z PHP 8.2 na novšiu verziu, ktorý treba stihnúť do 31.12.

👉 Aktualizáciu a zálohy vám radi spravíme: https://ambidesign.eu/#kontakt

Kedy ste naposledy zálohovali web? 👇

#zaloha #wordpress #bezpecnostwebu #webstranka """ + HT),
 dict(id="2026-12-30_12-00_post-dakujeme-2026", at="2026-12-30T12:00:00+01:00", type="post",
      cover=("Ďakujeme", "za rok", "2026", "Za dôveru, spoluprácu\na každý zdieľaný príspevok"),
      label="Ambi Design · ambidesign.eu",
      caption="""Ďakujeme za rok 2026. 🧡

Za každý projekt, každú otázku v komentároch aj každé zdieľanie. Do nového roka vstupujeme s ďalšími návodmi o webe, reklame a AI vyhľadávaní.

Čo by ste chceli, aby sme v roku 2027 vysvetlili? Napíšte do komentára 👇

👉 Napíšte nám, čo chystáte v roku 2027: https://ambidesign.eu/#kontakt

#ambidesign #dakujeme #2027 """ + HT),
 R(30, "kto-sa-stara-o-web", ("Kto", "sa stará", "o web?", "Ak neviete odpovedať,\nnestará sa nikto."),
   ["audience", "lock", "shield"],
   [L("Web, na ktorý nikto", "nesiahne, starne."), L("Správa = aktualizácie,", "zálohy a kontrola."), L("Postaráme sa o to", "za vás.")],
   """Ak neviete, kto sa stará o váš web, pravdepodobne sa o neho nestará nikto. A web bez správy starne rýchlejšie, než si myslíte.

Webstránku si väčšina firiem dá spraviť raz a potom na ňu roky nesiahne. Medzitým vychádzajú nové verzie PHP, pluginov aj WordPressu. Každá vynechaná aktualizácia je otvorené okno.

Čo patrí do pravidelnej správy webu:
🔄 Aktualizácie WordPressu, pluginov a PHP
💾 Automatické zálohy mimo hostingu
🛡️ Kontrola bezpečnosti a funkčnosti formulárov

👉 Správu webu prevezmeme za vás, od 59 € mesačne: https://ambidesign.eu/#kontakt

Kto sa stará o váš web? Vy, agentúra, alebo nikto? 👇

#spravawebu #wordpress #bezpecnostwebu #webstranka """ + HT),
 S(31, "pf-2027", ("Šťastný", "nový rok", "2027", "Úspešný rok\na veľa spokojných zákazníkov"), label="ambidesign.eu"),
 R(31, "php-82-dnes-konci", ("PHP 8.2", "dnes", "končí.", "Posledný deň\nbezpečnostných záplat."),
   ["calendar", "lock", "update"],
   [L("Dnes je posledný deň", "podpory PHP 8.2."), L("Od 1. januára", "nové diery nikto neopraví."), L("Prechod na PHP 8.4", "urobíme v januári.")],
   """Dnes končí bezpečnostná podpora PHP 8.2. Od zajtra už pre túto verziu nevyjde žiadna bezpečnostná oprava.

Ak ste prechod nestihli, nepanikárte. Web zajtra nespadne. Ale s každým týždňom pribúda rizika, preto ho nenechávajte na leto.

Čo urobiť v prvom januárovom týždni:
1️⃣ Zistite verziu PHP na hostingu
2️⃣ Zálohujte web a databázu
3️⃣ Prejdite na PHP 8.4 a otestujte web

👉 Prechod na PHP 8.4 vám urobíme v januári: https://ambidesign.eu/#kontakt

Šťastný a bezpečný nový rok 2027! 🥂 Stihli ste to? 👇

#php #wordpress #bezpecnostwebu #2027 """ + HT),
]

CAROUSELS = {
 "2026-12-11_12-00_karusel-kalendar-2027": dict(
   p1=("Kalendár", "marketingu", "na 2027", "5 období, na ktoré\nsa pripravte vopred"),
   p2=("Január", "Výpredaje a predsavzatia: ľudia hľadajú novinky a zľavy.", "kampaň pripravte už v decembri."),
   p3=("Február: ", "Valentín", " sa blíži", "Darčeky, zážitky a reštaurácie zažívajú silné dni.", "začnite 3 týždne vopred."),
   p4=("Jar", "Veľká noc, jarné upratovanie a záhrady.", " ponuku pripravte v marci."),
   p5=("Leto", "Dovolenky, sezónne služby a cestovanie.", "\nkampane spustite\nuž v máji."),
   p6=("Jeseň", "Black Friday a Vianoce sú najdrahšie obdobie.", "publikum zbierajte od septembra."),
   p7=("Ktoré obdobie je vaše?", "Uložte si kalendár na celý rok 2027.", "Test webu zadarmo → ambidesign.eu")),
 "2026-12-17_12-00_karusel-cookie-lista": dict(
   p1=("Cookie", "lišta", "a vaše dáta", "5 chýb, pre ktoré\nprichádzate o čísla"),
   p2=("Bez Consent\nMode v2", "Google bez neho nevidí veľkú časť konverzií.", "lišta s podporou Consent Mode v2."),
   p3=("Značky ", "pred", " súhlasom", "Meranie sa spustí skôr, než človek klikne na súhlas.", "spúšťajte značky až po súhlase."),
   p4=("Skryté\nodmietnutie", "Schované tlačidlo „Odmietnuť“ je problém pre GDPR.", " rovnako viditeľné obe tlačidlá."),
   p5=("Chýbajú\nsignály", "GA4 a Google Ads nedostávajú informáciu o súhlase.", "\nskontrolujte to\nv Tag Assistante."),
   p6=("Bez\nkontroly", "Po nasadení lišty to už nikto neoveril.", "test raz za štvrťrok."),
   p7=("Máte Consent Mode v2?", "Celý návod nájdete na blogu ambidesign.eu", "Test webu zadarmo → ambidesign.eu")),
 "2026-12-21_12-00_karusel-web-pred-2027": dict(
   p1=("Skontrolujte", "web", "pred 2027", "5 vecí na 10 minút,\nktoré ušetria starosti"),
   p2=("Doména", "Keď vyprší, web aj e-maily prestanú fungovať.", "zapnite automatické predĺženie."),
   p3=("Funguje ", "záloha", " webu?", "Bez zálohy môže jedna chyba zmazať celý web.", "obnovu si aspoň raz vyskúšajte."),
   p4=("Aktualizácie", "Staré pluginy sú najčastejšia cesta pre útočníkov.", " aktualizujte systém aj pluginy."),
   p5=("Kontakty\na hodiny", "Sviatočné otváracie hodiny ľudia hľadajú práve teraz.", "\nskontrolujte web\naj Google profil."),
   p6=("GDPR a\npodmienky", "Staré texty nemusia zodpovedať tomu, ako dnes predávate.", "prejdite ich raz ročne."),
   p7=("Kedy ste kontrolovali web?", "Rýchly test vám ukáže prvé chyby.", "Test webu zadarmo → ambidesign.eu")),
}
