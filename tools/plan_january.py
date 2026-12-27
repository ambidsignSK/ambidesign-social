"""Januárový plán 2027 (2.–31.1.) – Ambi Design (FB + IG).
18 reels, 3 karusely, 1 post, 4 stories. Témy: povianočný výpredaj (🛒) a bezpečnosť webu (🔒).
Popisy: pointa v 1. vete, háčik, dôvod čítať ďalej. Odkazy na formulár ambidesign.eu/#kontakt.
December: najlepší reel bol konkrétny problém (zablokovaný účet), interakcie 0 → konkrétne výzvy do komentárov."""

HT = "#malefirmy #podnikanie #slovensko"
K = "https://ambidesign.eu/#kontakt"
LAB = "Napíšte nám → ambidesign.eu"


def L(a, b): return [[a, "w"], [b, "o"]]


def R(day, slug, cover, scenes, texts, caption, label="Napíšte nám → ambidesign.eu"):
    return dict(id=f"2027-01-{day:02d}_18-00_reel-{slug}", at=f"2027-01-{day:02d}T18:00:00+01:00", type="reel",
                cover=cover, label=label, scenes=scenes, texts=texts, caption=caption)


def S(day, slug, cover, label=LAB):
    return dict(id=f"2027-01-{day:02d}_11-00_story-{slug}", at=f"2027-01-{day:02d}T11:00:00+01:00", type="story",
                cover=cover, label=label, caption="")


def C(day, slug, caption):
    return dict(id=f"2027-01-{day:02d}_12-00_karusel-{slug}", at=f"2027-01-{day:02d}T12:00:00+01:00", type="carousel",
                caption=caption)


PLAN = [
 # ---------------- TÝŽDEŇ 1 (2.–8.1.)
 R(2, "falosny-email-meta", ("Falošný", "e-mail", "od Mety?", "„Účet bude zablokovaný“\nje často podvod."),
   ["warning", "chat", "lock"],
   [L("„Váš účet bude", "zablokovaný do 24 h.“"), L("Odkaz vedie na", "falošné prihlásenie."), L("Stav účtu overte", "len v Meta Business.")],
   f"""Ak vám príde e-mail, že Meta zablokuje vašu stránku do 24 hodín, takmer určite ide o podvod. Cieľom je ukradnúť vám prístup k stránke aj reklamnému účtu.

Vyzerá dôveryhodne: logo, odkaz na „Pravidlá komunity“ a tlačidlo „Odvolať sa“. Po kliknutí sa ocitnete na falošnej prihlasovacej stránke. Kto tam zadá heslo, môže prísť o stránku aj o reklamný účet s uloženou kartou.

Ako podvod spoznáte za 10 sekúnd:
1️⃣ Odosielateľ nie je z oficiálnej domény Mety (facebookmail.com, facebook.com, fb.com, meta.com, instagram.com)
2️⃣ Tlačí na čas: „do 24 hodín“, „posledné upozornenie“
3️⃣ E-mail nie je v zozname Centrum účtov → Heslo a zabezpečenie → Nedávne e-maily. Pozor, podvodníci vedia zneužiť aj pravú doménu, preto rozhoduje tento zoznam.

👉 Máte podozrivý e-mail alebo už zablokovaný účet? Napíšte nám: {K}

Prišiel vám už taký e-mail? Napíšte do komentára „áno“ 👇

#metaads #facebook #phishing #bezpecnost """ + HT),
 S(3, "vypredaj-zacal", ("Výpredaj", "začal.", "Reklama?", "Ľudia hľadajú zľavy\npráve teraz.")),
 R(4, "januar-lacnejsia-reklama", ("Január:", "lacnejšia", "reklama.", "Ale nie automaticky\nviac predajov."),
   ["chart_up", "cart", "target"],
   [L("Ceny zobrazení", "v januári klesajú."), L("Ľudia však kupujú", "opatrnejšie."), L("Vyhrá jasná ponuka", "a správne cielenie.")],
   f"""Reklama na Facebooku a Instagrame je v januári výrazne lacnejšia ako v decembri. Lacnejšie zobrazenia však ešte neznamenajú viac objednávok.

Podľa týždenných dát agentúry Gupta Media klesla minulú sezónu cena za 1 000 zobrazení (CPM) na Mete z 12,48 $ začiatkom decembra 2025 na 6,59 až 6,99 $ v januárových týždňoch 2026. Ide o americké dáta jednej agentúry, no januárový pokles sa opakuje každý rok. Firmy po Vianociach šetria a menej konkurencie znamená lacnejší priestor. Lenže aj zákazníci po sviatkoch kupujú opatrnejšie.

Ako využiť lacný január naplno:
✅ Dajte jasnú ponuku s termínom (napr. výpredaj do 31. 1.)
✅ Cieľte na ľudí, ktorí vás už poznajú: návštevníkov webu a zákazníkov
✅ Testujte nové reklamy teraz, kým je testovanie lacné

👉 Januárovú kampaň vám nastavíme: {K}

Beží vám v januári reklama? Napíšte „beží“ alebo „pauza“ 👇

#metaads #facebookreklama #ppc #reklama """ + HT),
 R(5, "3-chyby-vypredaja", ("3 chyby", "výpredaja,", "čo nepredá", "Zľava sama osebe\nnestačí."),
   ["warning", "cart", "checklist"],
   [L("1. Zľava bez termínu:", "nikto sa neponáhľa."), L("2. Reklama vedie", "na hlavnú stránku."), L("3. Žiadna pripomienka", "tým, čo už boli na webe.")],
   f"""Povianočný výpredaj nepredá len preto, že dáte -30 %. Najčastejšie ho pokazia tri chyby, ktoré vidíme rok čo rok.

Zľava je len začiatok. Ak človek nevie, dokedy platí, kde ju nájde a nikto mu ju nepripomenie, odíde ku konkurencii, ktorá to má vyriešené.

Tri chyby a ako ich opraviť:
1️⃣ Zľava bez termínu → napíšte presný dátum konca
2️⃣ Reklama vedie na hlavnú stránku → pošlite ľudí rovno do kategórie Výpredaj
3️⃣ Žiadna pripomienka → remarketing na ľudí, ktorí boli na webe v decembri

👉 Výpredajovú kampaň vám pripravíme: {K}

Ktorú chybu robíte vy? Napíšte číslo 1, 2 alebo 3 👇

#vypredaj #eshop #reklama #marketing """ + HT),
 C(7, "checklist-vypredaja", f"""Povianočný výpredaj pripravíte za jedno popoludnie a predá viac ako zľava, ktorú len napíšete na web. Stačí 5 krokov.

Výpredaj nie je len červená cenovka. Predáva termín, prehľadná stránka a pripomienka ľuďom, ktorí už u vás boli. Potiahnite doprava 👉 a máte celý postup.

1️⃣ Vyberte produkty a zľavy
2️⃣ Určte presný termín konca
3️⃣ Pripravte stránku Výpredaj
4️⃣ Spustite reklamu na ľudí, ktorí vás poznajú
5️⃣ Pošlite e-mail zákazníkom a sledujte predaje

📌 Uložte si to na ďalší výpredaj.

👉 Kampaň aj stránku výpredaja vám pripravíme: {K}

Dokedy vám platí výpredaj? Napíšte dátum 👇

#vypredaj #eshop #marketing """ + HT),
 R(8, "2fa-administracia", ("Heslo", "nestačí.", "Treba 2FA.", "Dvojfaktorové prihlásenie\nza 5 minút."),
   ["lock", "phone_menu", "shield"],
   [L("Ukradnuté heslo", "= otvorený web."), L("S 2FA treba aj kód", "z vášho mobilu."), L("Zapnete ho za 5 minút", "pluginom alebo v hostingu.")],
   f"""Samotné heslo dnes web neochráni, dvojfaktorové prihlásenie áno. Zapnete ho za 5 minút a útočník s ukradnutým heslom sa ďalej nedostane.

Heslá unikajú z iných služieb, kde ste ich niekedy použili. Útočníci ich potom automaticky skúšajú na tisícoch webov. S 2FA potrebuje aj kód z vášho mobilu, ktorý nemá.

Kde 2FA zapnúť:
🔐 WordPress: bezpečnostný plugin, napr. Wordfence alebo WP 2FA
🔐 Hosting a doména: v nastaveniach účtu
🔐 E-mail a Meta Business: v nastaveniach zabezpečenia

👉 Zabezpečenie webu vám nastavíme: {K}

Máte 2FA aspoň na jednom účte? Napíšte „mám“ alebo „nemám“ 👇

#bezpecnostwebu #wordpress #2fa """ + HT),
 # ---------------- TÝŽDEŇ 2 (10.–16.1.)
 R(10, "remarketing-december", ("Nekúpili", "v decembri?", "Ozvite sa.", "Remarketing na ľudí,\nktorí už boli na webe."),
   ["audience", "target", "cart"],
   [L("V decembri si veľa ľudí", "produkt len pozrelo."), L("Remarketing im ukáže", "výpredaj ešte raz."), L("Najlacnejší predaj:", "ľuďom, čo vás poznajú.")],
   f"""Ľudia, ktorí boli na vašom webe v decembri a nenakúpili, sú dnes vaši najlacnejší zákazníci. Remarketing im ukáže výpredaj práve vtedy, keď majú po Vianociach čas aj peniaze.

V decembri si veľa ľudí produkt len pozrelo a nákup odložilo. Teraz ich netreba presviedčať od začiatku, stačí pripomenúť, že to, čo chceli, je lacnejšie.

Ako na to:
1️⃣ Publikum: návštevníci webu za posledných 30 až 60 dní
2️⃣ Reklama: konkrétne produkty, ktoré si pozerali, so zľavou
3️⃣ Vylúčte tých, čo už nakúpili

Funguje to cez Meta pixel aj Google Ads. Podmienka: meranie musí na webe bežať už teraz.

👉 Remarketing vám nastavíme: {K}

Máte na webe Meta pixel? Napíšte „áno“ alebo „neviem“ 👇

#remarketing #metaads #googleads #eshop """ + HT),
 R(11, "admin-heslo", ("„admin“", "a 123456?", "Zmeňte to.", "Prvé, čo útočník\nna webe skúsi."),
   ["warning", "lock", "checklist"],
   [L("Roboty skúšajú", "„admin“ ako prvé meno."), L("Slabé heslo prelomia", "za pár sekúnd."), L("Iné meno, dlhé heslo", "a limit pokusov.")],
   f"""Ak sa do WordPressu prihlasujete menom „admin“, útočník už pozná polovicu vašich prihlasovacích údajov. Roboty to meno skúšajú ako úplne prvé.

Útoky na prihlásenie nie sú ručné. Automaty denne skúšajú tisíce kombinácií mien a hesiel na náhodných weboch. Nehľadajú práve vás, hľadajú najľahší cieľ.

Čo urobiť ešte dnes:
1️⃣ Vytvorte nového administrátora s iným menom a starý účet „admin“ zmažte
2️⃣ Heslo aspoň 14 znakov, najlepšie zo správcu hesiel
3️⃣ Obmedzte počet pokusov o prihlásenie bezpečnostným pluginom

👉 Prihlásenie na web vám zabezpečíme: {K}

Používate ešte meno „admin“? Priznajte sa v komentári 😉👇

#wordpress #bezpecnostwebu #heslo """ + HT),
 R(12, "zlava-alebo-darcek", ("Zľava", "alebo", "darček?", "Čo predá a zároveň\nochráni maržu."),
   ["gift", "donut", "cart"],
   [L("Zľava -20 % berie", "z každej objednávky."), L("Darček k nákupu", "zvyšuje hodnotu košíka."), L("Otestujte oboje", "a sledujte maržu.")],
   f"""Darček k nákupu často predá rovnako dobre ako zľava a nechá vám vyššiu maržu. Vo výpredaji to môže byť rozdiel medzi ziskom a prácou zadarmo.

Zľava -20 % znižuje tržbu z každej objednávky. Darček, doprava zadarmo nad určitú sumu alebo balíček produktov naopak zvyšujú hodnotu košíka. Zákazník má pocit výhody a vy nepredávate pod cenou.

Kedy čo použiť:
🏷️ Zľava: na tovar, ktorý potrebujete doprodať
🎁 Darček alebo doprava zadarmo: na bežný sortiment
📦 Balíček: na produkty, ktoré sa kupujú spolu

👉 Pomôžeme vám nastaviť ponuku aj kampaň: {K}

Čo vás presvedčí viac: zľava alebo darček? Napíšte 👇

#vypredaj #eshop #marketing """ + HT),
 R(13, "zamok-nie-je-ochrana", ("Zámok", "nie je", "ochrana.", "HTTPS chráni prenos,\nnie celý web."),
   ["lock", "warning", "shield"],
   [L("Zámok = šifrované", "spojenie (HTTPS)."), L("Napadnutý web", "môže mať zámok tiež."), L("Bezpečnosť robia", "aktualizácie a zálohy.")],
   f"""Zámok vedľa adresy webu znamená len šifrované spojenie, nie bezpečný web. Aj napadnutý web môže mať zámok.

HTTPS chráni údaje na ceste medzi návštevníkom a serverom, napríklad heslo alebo číslo karty. Nepovie však nič o tom, či web nemá starý plugin, škodlivý kód alebo podvrhnuté presmerovanie.

Čo bezpečnosť webu naozaj robí:
🔄 Aktualizovaný WordPress, pluginy a PHP
💾 Pravidelná záloha mimo hostingu
🔐 Silné prihlásenie s 2FA

👉 Bezpečnosť webu vám skontrolujeme: {K}

Mysleli ste si, že zámok stačí? Napíšte „áno“ alebo „nie“ 👇

#bezpecnostwebu #https #wordpress """ + HT),
 C(14, "napadnuty-web", f"""Napadnutý web často na prvý pohľad vyzerá úplne normálne. Prezradí ho 5 znakov, ktoré skontrolujete za 10 minút.

Útočníci nechcú, aby ste si ich všimli. Presmerujú len časť návštevníkov, pridajú stránky, ktoré na úvode nevidno, alebo posielajú spam z vašej domény. Potiahnite doprava 👉

1️⃣ Presmerovanie na cudzí web, najmä z mobilu
2️⃣ Cudzie stránky vo výsledkoch Google
3️⃣ Neznámy administrátor vo WordPresse
4️⃣ Varovanie prehliadača „Nebezpečný web“
5️⃣ E-maily z vašej domény, ktoré ste neposlali

📌 Uložte si to a raz za mesiac prejdite.

👉 Našli ste aspoň jeden znak? Napíšte nám: {K}

Skúšali ste už do Google zadať „site:“ a adresu svojho webu? 👇

#bezpecnostwebu #wordpress #hacker """ + HT),
 S(16, "kontrola-webu", ("Je váš", "web", "v bezpečí?", "Skontrolujeme pluginy,\nPHP aj zálohy.")),
 # ---------------- TÝŽDEŇ 3 (17.–23.1.)
 R(17, "stranka-vypredaj", ("Reklama", "vedie na", "úvod?", "Pošlite ľudí rovno\ndo výpredaja."),
   ["phone_menu", "target", "cart"],
   [L("Klik z reklamy", "a hľadanie zľavy?"), L("Kto zľavu nenájde,", "odíde ku konkurencii."), L("Stránka Výpredaj", "= menej klikov k nákupu.")],
   f"""Ak reklama na výpredaj vedie na hlavnú stránku, platíte za kliky ľudí, ktorí zľavu musia ešte hľadať. Mnohí to vzdajú skôr, než ju nájdu.

Človek klikol na „-30 % na zimné bundy“. Čaká bundy so zľavou, nie úvod e-shopu s novinkami. Každý klik navyše je príležitosť odísť.

Ako to spraviť správne:
1️⃣ Vytvorte kategóriu alebo stránku Výpredaj
2️⃣ Reklama na konkrétny produkt vedie na ten produkt
3️⃣ Na stránke výpredaja uveďte termín konca a zoradenie podľa zľavy

👉 Stránku výpredaja aj kampaň vám pripravíme: {K}

Kam vedie vaša reklama? Napíšte „úvod“ alebo „produkt“ 👇

#vypredaj #eshop #landingpage #reklama """ + HT),
 R(18, "zaloha-mimo-hostingu", ("Záloha", "len na", "hostingu?", "Keď padne hosting,\npadne aj záloha."),
   ["documents", "warning", "update"],
   [L("Záloha na tom istom", "serveri nestačí."), L("Pravidlo 3-2-1:", "3 kópie, 2 miesta, 1 mimo."), L("A raz za čas", "obnovu vyskúšajte.")],
   f"""Záloha uložená len na tom istom hostingu ako web vás nezachráni vtedy, keď ju najviac potrebujete. Ak padne server alebo útočník získa prístup, zmizne web aj záloha naraz.

Veľa firiem má pocit, že „hosting zálohuje“. Často áno, ale len pár dní dozadu a na tom istom mieste. Keď si chybu všimnete po týždni, záloha už môže obsahovať aj problém.

Pravidlo 3-2-1, ktoré stačí aj malej firme:
3️⃣ tri kópie webu
2️⃣ na dvoch rôznych úložiskách
1️⃣ jedna mimo hostingu, napr. v cloude

A raz za štvrťrok si obnovu vyskúšajte. Neotestovaná záloha je len nádej.

👉 Automatické zálohy mimo hostingu vám nastavíme: {K}

Kde máte zálohu vy? Napíšte „hosting“, „cloud“ alebo „neviem“ 👇

#zaloha #bezpecnostwebu #wordpress """ + HT),
 R(19, "email-po-vianociach", ("Vianoční", "zákazníci?", "Napíšte im.", "Druhý nákup je lacnejší\nako prvý."),
   ["chat", "audience", "cart"],
   [L("Decembroví zákazníci", "vás už poznajú."), L("E-mail s výpredajom", "im stačí poslať."), L("Žiadna reklama,", "len vaša databáza.")],
   f"""Zákazníci, ktorí u vás nakúpili na Vianoce, sú najľahší ďalší predaj v januári. Stačí im poslať jeden dobrý e-mail.

Už vás poznajú, dôverujú vám a majú skúsenosť s doručením. Získať ich znova je lacnejšie ako hľadať nových cez reklamu. Napriek tomu im väčšina e-shopov po Vianociach nenapíše nič.

Čo do e-mailu dať:
1️⃣ Poďakovanie za vianočný nákup
2️⃣ Výpredaj s termínom alebo zľavu len pre nich
3️⃣ Tip na produkt, ktorý sa hodí k tomu, čo kúpili

Pozor na súhlas: píšte tým, ktorí s tým súhlasili. Bez súhlasu môžete osloviť len svojich zákazníkov a len s ponukou podobných produktov, s možnosťou odhlásenia v každom e-maile.

👉 E-mail aj kampaň vám pripravíme: {K}

Posielate zákazníkom e-maily? Napíšte „áno“ alebo „nie“ 👇

#emailmarketing #eshop #vypredaj """ + HT),
 R(20, "pristupy-k-webu", ("Kto má", "prístup", "k webu?", "Bývalý dodávateľ\nmôže mať stále heslo."),
   ["audience", "lock", "checklist"],
   [L("Bývalý webár, agentúra,", "brigádnik…"), L("Ich prístupy často", "nikto nezrušil."), L("Raz ročne prejdite", "používateľov a heslá.")],
   f"""Na vašom webe môžu mať stále prístup ľudia, s ktorými už roky nespolupracujete. Bývalý webár, agentúra alebo brigádnik, ktorého účet nikto nezrušil.

Nejde o to, že by vám chceli škodiť. Ich účty sú však často chránené starým heslom a nikto ich nesleduje. Pre útočníka je to ideálny vstup.

Kde prístupy skontrolovať:
👤 WordPress: Používatelia → kto má rolu Administrátor
👤 Hosting a doména: kto má prihlasovacie údaje
👤 Google Analytics, Search Console, Meta Business: zoznam ľudí a partnerov

Čo nepoznáte, odstráňte. Heslá, ktoré ste kedysi poslali e-mailom, zmeňte.

👉 Audit prístupov vám spravíme: {K}

Viete presne, kto má prístup k vášmu webu? Napíšte „áno“ alebo „neviem“ 👇

#bezpecnostwebu #wordpress #pristupy """ + HT),
 dict(id="2027-01-21_12-00_post-kontrola-webu", at="2027-01-21T12:00:00+01:00", type="post",
      cover=("Kontrola", "webu", "krok za krokom", "Čo presne kontrolujeme\na čo dostanete"),
      label="Ambi Design · ambidesign.eu",
      caption=f"""Pri kontrole webu prejdeme 5 oblastí a na konci dostanete jasný prehľad: čo je v poriadku a čo treba opraviť.

Často sa nás pýtate, čo presne kontrolujeme. Tu je celý postup, bez technických slov:

1️⃣ Verzia PHP, WordPressu a všetkých pluginov
2️⃣ Zálohy: či existujú a dajú sa obnoviť
3️⃣ Prístupy: kto sa môže prihlásiť do webu a hostingu
4️⃣ Bezpečnosť: 2FA, slabé heslá, známe diery
5️⃣ Funkčnosť: formuláre, košík, platby, mobil

Výsledok vám pošleme ako prehľad s odporúčaniami. Opravy urobíme, len ak sa rozhodnete.

👉 Chcete kontrolu aj pre váš web? Napíšte nám: {K}

Ktorý bod by ste chceli mať skontrolovaný ako prvý? Napíšte číslo 👇

#kontrolawebu #wordpress #bezpecnostwebu """ + HT),
 S(23, "termin-vypredaja", ("Dokedy", "platí váš", "výpredaj?", "Bez termínu sa\nnikto neponáhľa.")),
 # ---------------- TÝŽDEŇ 4 (24.–31.1.)
 R(24, "ferova-urgencia", ("Posledné", "kusy?", "Naozaj?", "Férová urgencia predá\nviac ako večný odpočet."),
   ["clock", "calendar", "stars"],
   [L("Večné „posledné kusy“", "ľudia prehliadnu."), L("Falošný odpočet", "poškodí dôveru."), L("Skutočný termín", "predá a nenahnevá.")],
   f"""Skutočný termín konca výpredaja predá viac ako odpočet, ktorý sa každý deň vynuluje. Zákazníci falošnú urgenciu spoznajú a zapamätajú si ju.

„Posledné kusy“ pri produkte, ktorý je na sklade celý rok, alebo časovač, ktorý po obnovení stránky beží odznova, vyzerajú ako trik. Nepravdivé tvrdenie, že ponuka platí len veľmi krátko, je navyše podľa zákona o ochrane spotrebiteľa nekalou obchodnou praktikou.

Férová urgencia, ktorá funguje:
⏰ Presný dátum konca výpredaja, aj v reklame
📦 Skutočný počet kusov na sklade, ak je naozaj nízky
📩 Pripomienka 2 dni pred koncom

👉 Výpredajovú kampaň s termínom vám nastavíme: {K}

Kúpili ste už niečo kvôli odpočtu? Napíšte „áno“ alebo „nie“ 👇

#vypredaj #eshop #marketing """ + HT),
 R(25, "nulled-pluginy", ("Platený", "plugin", "zadarmo?", "Pirátske verzie často\nskrývajú škodlivý kód."),
   ["plugins", "warning", "shield"],
   [L("„Prémiový plugin", "zadarmo“ = pirátska kópia."), L("Často obsahuje", "skrytý škodlivý kód."), L("Kupujte od autora", "alebo z WordPress.org.")],
   f"""Platený plugin stiahnutý „zadarmo“ z neoficiálnej stránky je jedna z najčastejších ciest, ako sa do webu dostane škodlivý kód. Ušetríte desiatky eur a riskujete celý web.

Takzvané nulled verzie prémiových pluginov a šablón kolujú po internete. Niekto z nich odstránil licenciu a často pridal aj vlastný kód: zadné vrátka, reklamy alebo presmerovania. Navyše nedostávajú aktualizácie.

Ako sa chrániť:
1️⃣ Pluginy a šablóny len z WordPress.org alebo priamo od autora
2️⃣ Platené licencie si predlžujte, aby chodili aktualizácie
3️⃣ Plugin, ktorého pôvod nepoznáte, vymeňte

👉 Pluginy na vašom webe vám skontrolujeme: {K}

Viete, odkiaľ sú pluginy na vašom webe? Napíšte „viem“ alebo „neviem“ 👇

#wordpress #pluginy #bezpecnostwebu """ + HT),
 R(26, "pmax-vypredaj", ("Výpredaj", "v Google", "Shopping?", "Bez dozoru rozpočet\nzje bestseller."),
   ["gauges", "cart", "chart_up"],
   [L("PMax míňa tam,", "kde vidí najviac predajov."), L("Zľavnený tovar", "môže zostať bokom."), L("Výpredaj dajte", "do samostatnej kampane.")],
   f"""Ak výpredaj necháte na Performance Max bez úprav, rozpočet často minie na bestsellery a zľavnený tovar zostane bokom. Výpredaj potom beží, ale predáva sa to, čo by sa predalo aj tak.

Performance Max sa učí z minulých predajov. Produkty, ktoré sa doteraz predávali slabo, preto často dostanú menej priestoru, aj keď majú zľavu.

Čo s tým:
1️⃣ Výpredajové produkty dajte do samostatnej skupiny alebo kampane
2️⃣ Nastavte jej vlastný rozpočet a termín konca
3️⃣ Pridajte do feedu zľavnenú cenu (sale_price), aby ju Google mohol ukázať v reklame aj s prečiarknutou pôvodnou cenou

👉 Výpredaj v Google Ads vám nastavíme: {K}

Používate Performance Max? Napíšte „áno“ alebo „nie“ 👇

#googleads #performancemax #eshop #vypredaj """ + HT),
 R(27, "spam-z-formulara", ("Spam", "z formulára", "každý deň?", "Dá sa zastaviť\nbez otravných obrázkov."),
   ["chat", "shield", "checklist"],
   [L("Roboty vypĺňajú", "formuláre automaticky."), L("Pomôže skryté pole", "a neviditeľná kontrola."), L("Skutoční zákazníci", "nič nespozorujú.")],
   f"""Spam z kontaktného formulára sa dá zastaviť bez toho, aby ste zákazníkov otravovali hľadaním semaforov na obrázkoch. Stačia neviditeľné ochrany.

Spam posielajú roboty, ktoré automaticky vyplnia každý formulár, aký nájdu. Okrem otravy je to aj riziko: odkazy v takých správach vedú na podvodné stránky.

Čo pomáha:
1️⃣ Skryté pole (honeypot), ktoré vyplní len robot
2️⃣ Neviditeľná kontrola, napr. Cloudflare Turnstile
3️⃣ Obmedzenie počtu odoslaní z jednej adresy

Skutočný zákazník nič z toho nespozoruje.

👉 Ochranu formulára vám nastavíme: {K}

Koľko spamu vám denne príde? Napíšte číslo 👇

#web #spam #wordpress """ + HT),
 C(28, "bezpecnost-2027", f"""Bezpečný web v roku 2027 nepotrebuje drahé nástroje, ale 15 minút raz za mesiac. Celý checklist máte v 5 bodoch.

Väčšina útokov na weby malých firiem nie je cielená. Roboty hľadajú zanedbané weby a berú, čo je otvorené. Kto robí tieto základy, je pre nich nezaujímavý. Potiahnite doprava 👉

1️⃣ Aktualizácie: WordPress, pluginy, PHP 8.3 alebo 8.4
2️⃣ Zálohy mimo hostingu, otestované
3️⃣ Prihlásenie s 2FA a bez mena „admin“
4️⃣ Prístupy len pre tých, ktorí ich potrebujú
5️⃣ Doména s automatickým predĺžením a formulár bez spamu

📌 Uložte si to a raz mesačne prejdite.

👉 Nechcete to robiť sami? Správu webu prevezmeme: {K}

Koľko bodov z 5 už máte splnených? Napíšte číslo 👇

#bezpecnostwebu #wordpress #checklist """ + HT),
 R(29, "automaticke-aktualizacie", ("Auto-", "update?", "Áno, ale…", "Kedy zapnúť automatické\naktualizácie a kedy nie."),
   ["update", "gear", "checklist"],
   [L("Bezpečnostné záplaty:", "automaticky áno."), L("Veľké verzie e-shopu:", "najprv test, potom update."), L("A vždy", "záloha pred updatom.")],
   f"""Automatické aktualizácie webu sa oplatí zapnúť, ale nie na všetko. Bezpečnostné záplaty áno, veľké zmeny e-shopu radšej s kontrolou.

Malé bezpečnostné opravy WordPressu a pluginov riešia známe diery a len zriedka niečo rozbijú. Veľké verzie, napríklad WooCommerce alebo šablóny, však môžu zmeniť košík či platby. Tie je lepšie najprv vyskúšať.

Ako to nastaviť:
✅ Automaticky: menšie aktualizácie WordPressu a bezpečnostné záplaty pluginov
⚠️ S kontrolou: veľké verzie e-shopu, šablóny a pluginy na platby
💾 Vždy: automatická záloha pred aktualizáciou

👉 Aktualizácie vám nastavíme a budeme strážiť: {K}

Máte zapnuté automatické aktualizácie? Napíšte „áno“, „nie“ alebo „neviem“ 👇

#wordpress #aktualizacie #bezpecnostwebu """ + HT),
 S(30, "po-vypredaji", ("Výpredaj", "končí.", "Čo ďalej?", "Február patrí\nValentínovi.")),
 R(31, "koniec-vypredaja", ("Výpredaj", "skončil.", "Čo teraz?", "Ako si nechať zákazníkov,\nktorí prišli na zľavu."),
   ["calendar", "audience", "chat"],
   [L("Noví zákazníci", "prišli kvôli zľave."), L("Poďakujte a dajte", "im dôvod vrátiť sa."), L("E-mail, recenzia,", "ďalší nákup.")],
   f"""Koniec výpredaja je najlepší čas premeniť jednorazových kupujúcich na stálych zákazníkov. Väčšina e-shopov ho však len ticho ukončí.

Ľudia, ktorí prišli na zľavu, vás teraz poznajú. Ak sa im neozvete, ďalší nákup urobia u toho, kto im niečo ponúkne ako prvý.

Čo urobiť po výpredaji:
1️⃣ Poďakujte za nákup a požiadajte o recenziu
2️⃣ Ponúknite prihlásenie na novinky s malou výhodou
3️⃣ Pripravte ďalší dôvod nakúpiť: Valentín je o dva týždne

👉 Kampaň na február vám pripravíme: {K}

Čo pripravujete na február? Napíšte 👇

#eshop #marketing #zakaznici """ + HT),
]

# Karusely: obálka (3 riadky + podnadpis), 5 obsahových slajdov (nadpis, text, tip), záverečný (nadpis, text, CTA)
CAROUSELS = {
 "2027-01-07_12-00_karusel-checklist-vypredaja": dict(
   cover=("Checklist", "výpredaja", "v 5 krokoch", "Pripravíte ho\nza jedno popoludnie"),
   slides=[("Produkty\na zľavy", "Vyberte, čo chcete doprodať, nie celý sklad.", "zľavu dajte tam, kde máte maržu."),
           ("Termín", "Bez dátumu konca sa nikto neponáhľa.", "„do 31. 1.“ priamo v reklame."),
           ("Stránka\nVýpredaj", "Všetky zľavnené produkty na jednom mieste.", "reklama vedie sem, nie na úvod."),
           ("Reklama", "Najlepšie predáva ľuďom, ktorí vás už poznajú.", "remarketing na decembrových návštevníkov."),
           ("E-mail a\nmeranie", "Napíšte zákazníkom a sledujte, čo predáva.", "konverzie overte ešte pred spustením.")],
   end=("Pripravení na výpredaj?", "Kampaň aj stránku výpredaja vám pripravíme.", "Napíšte nám → ambidesign.eu")),
 "2027-01-14_12-00_karusel-napadnuty-web": dict(
   cover=("5 znakov,", "že je web", "napadnutý", "Skontrolujte ich\nza 10 minút"),
   slides=[("Presmerovanie", "Návštevníkov z mobilu to hádže na cudzí web.", "otvorte web z mobilu cez Google."),
           ("Cudzie\nstránky", "V Google sú stránky, ktoré ste nerobili.", "zadajte do Google site:vasweb.sk"),
           ("Neznámy\nadmin", "Vo WordPresse pribudol používateľ, ktorého nepoznáte.", "Používatelia → rola Administrátor."),
           ("Varovanie\nprehliadača", "Chrome ukazuje červenú stránku „Nebezpečný web“.", "pozrite Google Search Console."),
           ("Spam z vašej\ndomény", "Ľudia dostávajú e-maily, ktoré ste neposlali.", "hneď zmeňte všetky heslá.")],
   end=("Našli ste aspoň jeden znak?", "Neodkladajte to, každý deň škodí.", "Napíšte nám → ambidesign.eu")),
 "2027-01-28_12-00_karusel-bezpecnost-2027": dict(
   cover=("Bezpečnosť", "webu", "na 2027", "Checklist na\n15 minút mesačne"),
   slides=[("Aktualizácie", "WordPress, pluginy a PHP v podporovanej verzii.", "PHP 8.3 alebo 8.4."),
           ("Zálohy", "Automaticky, mimo hostingu, raz za čas otestované.", "pravidlo 3-2-1."),
           ("Prihlásenie", "2FA, žiadny „admin“, obmedzený počet pokusov.", "heslá zo správcu hesiel."),
           ("Prístupy", "Len ľudia, ktorí ich naozaj potrebujú.", "bývalých dodávateľov odstráňte."),
           ("Doména a\nformuláre", "Automatické predĺženie domény, formulár bez spamu.", "kontaktný e-mail, ktorý čítate.")],
   end=("Uložte si checklist", "Raz mesačne 15 minút a máte pokoj.", "Napíšte nám → ambidesign.eu")),
}

# ---------------- DOPLNENÉ 27.12.: vzdelávacie karusely (PHP, starý plugin, záloha)
PLAN += [
 C(6, "co-je-php", f"""PHP je jazyk, na ktorom beží váš WordPress. Keď jeho verzia zostarne, web prestane dostávať bezpečnostné opravy, aj keď navonok vyzerá v poriadku.

Často sa nás pýtate, čo to vlastne je a prečo sa to musí aktualizovať. Tu je vysvetlenie bez technických slov. Potiahnite doprava 👉

1️⃣ PHP je „motor“ webu. Beží na ňom celý WordPress a zhruba dve tretiny webov na svete
2️⃣ Pri každom otvorení stránky ju PHP poskladá z obsahu a databázy
3️⃣ Verziu PHP nastavuje hosting, nie WordPress
4️⃣ Každá verzia dostáva opravy približne 4 roky. PHP 8.2 skončilo 31. 12. 2026
5️⃣ Bez opráv zostávajú známe bezpečnostné diery otvorené

📌 Uložte si to a pozrite, akú verziu PHP máte v administrácii hostingu.

👉 Verziu PHP vám skontrolujeme a bezpečne aktualizujeme: {K}

Viete, akú verziu PHP má váš web? Napíšte číslo alebo „neviem“ 👇

#php #wordpress #bezpecnostwebu #malefirmy #podnikanie #slovensko"""),
 C(15, "stary-plugin", f"""Neaktualizovaný plugin je najčastejšia cesta, ktorou sa útočník dostane do WordPressu. Stačí jeden zabudnutý doplnok a ohrozený je celý web aj údaje zákazníkov.

Podľa výročnej správy Patchstack pribudlo v roku 2025 vo WordPresse 11 334 nových zraniteľností a 91 % z nich bolo v pluginoch. Pri najzneužívanejších začali hromadné útoky v mediáne len 5 hodín po zverejnení diery. Potiahnite doprava 👉

Čo môže starý plugin spôsobiť:
1️⃣ Otvorené dvere: dieru poznajú útočníci, opravu ste nenainštalovali
2️⃣ Cudzí administrátor, ktorý prevezme web
3️⃣ Škodlivý kód, presmerovania a varovanie „Nebezpečný web“
4️⃣ Únik objednávok a kontaktov zákazníkov
5️⃣ Pád webu po zmene PHP, keď starý plugin novú verziu nezvládne

📌 Uložte si to a dnes otvorte Pluginy → Aktualizácie.

👉 Aktualizácie vám urobíme a budeme ich strážiť: {K}

Koľko pluginov čaká na vašom webe na aktualizáciu? Napíšte číslo 👇

#wordpress #pluginy #bezpecnostwebu #malefirmy #podnikanie #slovensko"""),
 C(22, "zaloha-ako-casto", f"""Záloha webu je jediná vec, ktorá vás po útoku alebo chybe vráti späť za pár hodín namiesto týždňov. Ako často ju robiť, závisí od toho, ako často sa váš web mení.

Zálohu nepotrebujete, kým sa nič nestane. Potom je to jediné, na čom záleží. Potiahnite doprava 👉

Prečo a ako často zálohovať:
1️⃣ Po napadnutí je čistá záloha najrýchlejšia cesta späť
2️⃣ Chyba pri úprave alebo aktualizácii sa stane každému, preto zálohujte pred každou aktualizáciou
3️⃣ E-shop: denne, ideálne automaticky každú noc
4️⃣ Web, ktorý meníte len občas: raz týždenne a po každej väčšej zmene
5️⃣ Zálohy držte aspoň 30 dní, mimo hostingu, a raz za štvrťrok vyskúšajte obnovu

📌 Uložte si to a pozrite, kedy vznikla vaša posledná záloha.

👉 Automatické zálohy mimo hostingu vám nastavíme: {K}

Kedy ste naposledy zálohovali web? Napíšte „dnes“, „tento mesiac“ alebo „neviem“ 👇

#zaloha #wordpress #bezpecnostwebu #malefirmy #podnikanie #slovensko"""),
]
PLAN.sort(key=lambda x: x['id'])

CAROUSELS.update({
 "2027-01-06_12-00_karusel-co-je-php": dict(
   cover=("Čo je", "PHP", "a načo je?", "Vysvetlené bez\ntechnických slov"),
   slides=[("Motor\nwebu", "PHP je jazyk, na ktorom beží WordPress aj väčšina webov.", "beží na ňom asi 2 z 3 webov."),
           ("Skladá\nstránku", "Pri každom otvorení poskladá stránku z obsahu a databázy.", "návštevník ho nevidí, ale bez neho web nejde."),
           ("Beží na\nhostingu", "Verziu PHP nastavuje hosting, nie WordPress.", "nájdete ju v administrácii hostingu."),
           ("Má dátum\nexpirácie", "Každá verzia dostáva opravy približne 4 roky.", "PHP 8.2 už opravy nedostáva."),
           ("Stará\nverzia", "Bez opráv zostávajú známe diery otvorené.", "používajte PHP 8.3 alebo novšie.")],
   end=("Viete, akú verziu PHP máte?", "Skontrolujeme ju a bezpečne aktualizujeme.", "Napíšte nám → ambidesign.eu")),
 "2027-01-15_12-00_karusel-stary-plugin": dict(
   cover=("Čo spraví", "starý", "plugin?", "5 vecí, ktoré hrozia\nneaktualizovanému webu"),
   slides=[("Otvorené\ndvere", "Dieru poznajú útočníci, opravu ste nenainštalovali.", "91 % dier WordPressu je v pluginoch."),
           ("Cudzí\nadmin", "Útočník si vytvorí vlastný účet a prevezme web.", "Používatelia → rola Administrátor."),
           ("Škodlivý\nkód", "Web presmeruje návštevníkov na podvodné stránky.", "Google potom web označí za nebezpečný."),
           ("Ukradnuté\núdaje", "Útočník sa dostane k objednávkam a kontaktom.", "únik treba často nahlásiť do 72 hodín."),
           ("Pád\nwebu", "Starý plugin nezvládne novšie PHP a web spadne.", "pluginy aktualizujte pred zmenou PHP.")],
   end=("Kedy ste naposledy aktualizovali?", "Aktualizácie vám urobíme a postrážime.", "Napíšte nám → ambidesign.eu")),
 "2027-01-22_12-00_karusel-zaloha-ako-casto": dict(
   cover=("Záloha", "webu:", "ako často?", "A prečo ju potrebujete\nskôr, než si myslíte"),
   slides=[("Napadnutý\nweb", "Čistá záloha je najrýchlejšia cesta späť.", "web obnovíte za hodiny, nie týždne."),
           ("Chyba pri\núprave", "Zlá aktualizácia či zmazaný obsah sa stane každému.", "zálohujte pred každou aktualizáciou."),
           ("E-shop:\ndenne", "Každý deň pribúdajú objednávky a zákazníci.", "ideálne automaticky každú noc."),
           ("Web:\ntýždenne", "Ak meníte obsah len občas, stačí raz týždenne.", "a navyše po každej väčšej zmene."),
           ("Mimo\nhostingu", "Zálohy držte aspoň 30 dní a mimo servera.", "raz za štvrťrok vyskúšajte obnovu.")],
   end=("Viete, kde je vaša záloha?", "Automatické zálohy vám nastavíme.", "Napíšte nám → ambidesign.eu")),
})
