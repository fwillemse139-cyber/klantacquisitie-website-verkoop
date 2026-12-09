# Overdracht: klantacquisitie verder op je eigen computer

## Stap 1: werk binnenhalen
De cloud-sessie kon niet naar GitHub pushen. Al het werk zit in `klantacquisitie.patch`.

```bash
git clone https://github.com/fwillemse139-cyber/plassmannwebsite.git
cd plassmannwebsite
git checkout claude/klantacquisitie-website-verkoop-fq7nj8
git am /pad/naar/klantacquisitie.patch
git push -u origin claude/klantacquisitie-website-verkoop-fq7nj8
```

## Stap 2: Claude Code lokaal starten
Open de map `plassmannwebsite` in de Claude Desktop-app, of typ `claude` in een terminal in die map.
Zet daarna dezelfde connectors aan in claude.ai (Notion, Composio met Vercel, Firecrawl).

## Stap 3: de werkwijze (plak dit als eerste bericht)
> We werken aan klantacquisitie voor Suerte Marketing. Lees `verkoop/README.md`, `verkoop/templates/mail-demo.md` en `verkoop/overdracht-lokaal.md`. Notion-database: Suerte → Website Klantacquisitie → Pipeline. Daarna: volgende klant.

## Vaste regels
- Regio Den Haag, Delft, Rijswijk, Westland en omgeving. Bouw, renovatie, dak en aanverwant.
- Alleen bedrijven met een echt zwakke site. Elk verbeterpunt in de mail eerst zelf controleren.
- Geen emoji's, ook niet in Notion. Iconen als SVG.
- Geen verzonnen reviews: lege plekken voor reviews.
- Nooit oude klanten of referenties noemen.
- Onderwerp: "[Bedrijfsnaam], ik heb uw website alvast vernieuwd".
- Intro: "Mijn naam is Floris Willemse, van Suerte Marketing. Ik maak websites voor ondernemers en bedrijven, met als doel dat ze online net zo sterk overkomen als in hun vak."
- Slot: "Het is volledig vrijblijvend en het voorbeeld kost niets." … "Ik bel u vrijdag even…" … handtekening met +31 6 24 57 55 30 … "Geen interesse? Laat het gerust weten!"

## Demo bouwen en publiceren
- Sjabloon: kopieer de meest recente demo in `demos/` (bijvoorbeeld `demos/maurice-bosman/index.html`) en pas kleuren, teksten en foto's aan.
- Altijd `<meta name="robots" content="noindex, nofollow">` en de gele balk "Voorbeeld van een nieuwe website".
- Foto's van de klant inbouwen als data-URI (veel sites blokkeren hotlinken).
- Publiceren via Vercel: lokaal kan dat met `npx vercel --prod` in een map met alleen `index.html` (projectnaam `<bedrijf>-demo`), of via Composio zoals in de cloud.
- Na publiceren een screenshot bekijken voordat de mail eruit gaat.

## Stand van zaken (14-10-2026)
Gemaild, bellen vrijdag 16-10 tussen 16:00 en 17:30: S-Bouw, Bouwservice Eves, Arie, FLM Klusbedrijf, Daktechniek Zoetermeer, Proto Tegelzetbedrijf, Van der Meijde, Allroundbouw, Van Drunen, JR Timmerfabriek (voor 16:30!), Khenech, Klusbedrijf Pijnacker, Maurice Bosman, Ch. Smit & Zoon.
Reserve: Glashandel Berserik, Den Haag (glas-in-lood atelier; op hun site staat een placehold.it-afbeelding bij een review).

## Stand 19-11-2026
- 20 nieuwe demo's live op `https://suerte-demos.vercel.app/<slug>/` (config: `verkoop/tools/configs_2026-11-19.py`), productiedeployment dpl_6zQxV4QPeEVBLXug6qt5Hvukv3LE.
- 20 concepten staan in Zoho, alle 20 in Notion op "Demo klaar" met volgende actie vrijdag 20-11 bellen. Na versturen status op "Gemaild" zetten.
- `gen_demo.py` kent nu `contact_h2` (salons: "Een vraag? Neem contact op.").

## Stand 19-11-2026 (tweede batch)
- Nog 20 demo's live (config: `verkoop/tools/configs_2026-11-19b.py`, foto's in de werkomgeving onder `/mnt/files/suerte/img3/`). Productiedeployment dpl_H4HCF1essotn9hNMuQVg3jA1tfU7.
- Nieuw in deze batch: sectoren `zorg` (fysiotherapie) en `schoon` (schoonmaak) met eigen stappen en boekteksten.
- 20 concepten in Zoho, alle 20 in Notion op "Demo klaar", volgende actie vrijdag 20-11 bellen.
- Let op: demo's bouwen in de werkomgeving als los proces (`build_rest.py <slug> ...`), niet in de Jupyter-kernel; die crashte op geheugen. Houd elke demo onder ca. 3 MB (MW=1100 Q=60 als hij te groot wordt).

## Stand 19-11-2026 (derde batch)
- Nog 20 demo's live (config: `verkoop/tools/configs_2026-11-19c.py`, gedeelde helpers in `verkoop/tools/demo_common.py`, foto's in de werkomgeving onder `/mnt/files/suerte/img4/`). Productiedeployment dpl_Hp48NANFSNqAppkkCHsSJxutKQ6w (65 demo's).
- Sectoren breder dan bouw: ook garages, rijscholen, kapsalon, haarwerken, yoga en therapie. De bouwbedrijven blijven de kern.
- De werkomgeving is tussendoor gereset. Het sjabloon (`TPL`) is daarom nu een gedownloade, gedeployde demo. Bouwen gaat met `verkoop/tools/build_rest.py <config> [slug ...]` (MW/Q via omgevingsvariabelen).
- 20 concepten in Zoho, alle 20 in Notion op "Demo klaar", volgende actie vrijdag 20-11 bellen.

## Stand 20-11-2026 (batch van 50)
- 50 demo's live (config: `verkoop/tools/configs_2026-11-20.py` met de teksten in `cfg20_final.json`). Productiedeployment dpl_4eXLThfSfnM5ZZ2SNuqgDW1WsdV9 (115 demo's).
- Nieuwe werkwijze voor grote aantallen:
  1. Kandidaten via OpenStreetMap (Overpass, Zuid-Holland, vakmensen met website) plus Firecrawl-zoekopdrachten op "lorem ipsum" met beroep en plaats.
  2. `probe.py` scant per site tot ~25 pagina's op Lorem ipsum, John Doe, example.com, Hello world/Voorbeeldpagina; `score.py` rangschikt (zichtbaar op homepage hoger dan verborgen standaardberichten).
  3. `gather.py` haalt teksten en foto's op; contactvellen met `sheet2.py` om eigen foto's van stock te onderscheiden.
  4. Teksten per bedrijf via `invoke_llm` met `cfgprompt.txt` (alleen feiten uit de bron), daarna handmatig nagekeken; telefoon en e-mail automatisch tegen de bron gecontroleerd.
  5. Belhoek (mail-punt 2) en eigen foto's per bedrijf in `plan20.py`; `assemble20.py` maakt de configs.
- Let op: de werkomgeving reset regelmatig (alles onder `/mnt/files/suerte` weg). Tools staan in de repo; productielijst is te herstellen via GET /v6/deployments/<id>/files.
- Sectoren in deze batch: bouw/installatie (34), garages en rijschool, fysiotherapie, beauty/wellness. Regio ruimer: ook Rotterdam, Dordrecht, Ridderkerk, Leiden, Hoeksche Waard.
- 50 concepten in Zoho, alle 50 in Notion op "Demo klaar".

## Calendly (27-11-2026)
- Link: https://calendly.com/floriswillemse-suertemarketing/30min (event "Kennismaking (15 of 30 minuten)", klant kiest de duur, Google Meet).
- In `mailhtml()` komt na "Ik bel u vrijdag even om te horen wat u ervan vindt." de zin: "Liever zelf een moment kiezen? Plan dan hier een kort gesprek van 15 of 30 minuten: <link>. Bellen of appen kan ook, op +31 6 24 57 55 30."

## Stand 30-11-2026 (batch van 25)
- Incident: op 25-11 heeft een andere sessie een React-site (Suerte Marketing) als productie in `suerte-demos` gezet, waardoor alle demo's een 404 gaven. Hersteld op 30-11: alle oude demo's terug, en de gebouwde marketingsite (`dist`) staat nu op de hoofdpagina. Gebruik `suerte-demos` niet voor andere sites.
- 25 demo's live (config: `verkoop/tools/configs_2026-11-30.py`, teksten in `cfg30_final.json`, plan in `plan30.py`, bouw met `assemble30.py`). Productiedeployment dpl_8CeCWX9AxhXk1r5xy3v66v7BYVbW (156 bestanden).
- Werkomgeving heeft maar ~1 GB geheugen: probe met max 8-10 sites tegelijk (`probe2.py`-variant met 3 pagina-threads), anders crasht de sandbox. `invoke_llm` niet in threads aanroepen (blijft hangen); sequentieel, 3 per cel.
- Overpass (OpenStreetMap) gaf deze keer geen antwoord; kandidaten kwamen uit Firecrawl-zoekopdrachten ("lorem ipsum", "En nog een WordPress site", "Hello world" met beroep en plaats).
- Afgevallen (niet opnieuw): internoschilderwerken (Den Bosch), taloart (Diepenheim), fiechterdaksystemen, bylika, vaniwaardenbouw, relabouw, marcbouwenmontage, fijneverzorgdevoeten (Groningen), impersiglobalbv (Almere), carlonoort (plaats onbekend), at-mels, blueheartdelft, gpinstallaties, schoonheidsenpedicuresalon (geen e-mail), adriaansen-onderhoud (geen telefoon), 112loodgieterrotterdam en kapsalon108 (alleen demo-e-mail), hetschildersteam (plaats onbekend), drivingschooldenhaag (reserve).
- 25 concepten in Zoho met de Calendly-zin, alle 25 in Notion op "Demo klaar" met volgende actie vrijdag 4-12 bellen.

## Stand 08-12-2026 (batch van 10)
- 10 demo's live (config: `verkoop/tools/configs_2026-12-08.py`, teksten in `cfg40_final.json`, plan in `plan40.py`). Productiedeployment dpl_4LSzot8nM3NMdajoM9g8eMEKy1CP (166 bestanden).
- Werkomgeving was weer gereset; herstel: tools-tar uploaden, sjabloon van een live demo downloaden, productielijst via GET /v6/deployments/<id>/files + HTTP-groottes.
- Kandidaten via Firecrawl ("lorem ipsum", "Hello world", "Sample Page" + beroep + plaats). Probe met max 6-8 sites tegelijk; in een wachtlus nooit `pgrep -f` op een tekst die in de eigen opdrachtregel staat.
- Afgevallen: bouwbedrijfdarsibv (Amsterdam), bakkerbouw-aannemer (Blaricum), bckroon, thuismeesters, roysnijders-stucadoorsbedrijf en klusbedrijfmp (geen telefoon). Reserves nog niet gebruikt: wakumbouw.nl (Nootdorp) en bouwbedrijfzoetermeer.nl (alleen "Hello world").
- 10 concepten in Zoho met Calendly-zin, alle 10 in Notion op "Demo klaar" met volgende actie vrijdag 11-12 bellen.

## Stand 08-12-2026 (tweede batch van 10)
- 10 demo's live (config: `verkoop/tools/configs_2026-12-08b.py`, teksten in `cfg50_final.json`, plan in `plan50.py`). Productiedeployment dpl_7tKvLyaRb9HAbqHubgodNZibUiwg (176 bestanden).
- Mix: bouw/schilder/hovenier/kozijnen (6), garages (2), rijschool (1), schoonheidssalon (1).
- Afgevallen: mkdakwerken (Uden), uniekbouw (Friesland), dellebeke-installateurs (Zeeland), verburg-loodgieter (geen e-mail), dedaktopper (plaats onbekend), rovekamprenovaties en keijzerdakbedekking (placeholder niet meer te zien). Reserves: rijschoollaari.com (Den Haag, "Hello world"), debbyhaarstudio.nl (Rotterdam, geen e-mail op site).
- 10 concepten in Zoho met Calendly-zin, alle 10 in Notion op "Demo klaar" met volgende actie vrijdag 11-12 bellen.

## Stand 08-12-2026 (derde batch van 20)
- 20 demo's live (config: `verkoop/tools/configs_2026-12-08c.py`, teksten in `cfg60_final.json` in de werkomgeving, plan in `plan60.py`, bouw met `assemble60.py`). Productiedeployment dpl_AZ923EMmJmex4cuasPxiwTHZepXq (196 bestanden).
- Nieuwe beeldpools: KRAAM (kraamzorg) en FIT (sportschool; Fitnessclub HS is alleen voor vrouwen, dus geen mannenfoto's).
- Klanten: Haarstyl (Poeldijk), Schildersbedrijf Rijnmond (Bergschenhoek), Crystal Chi Studio, Pronk Elektra, Rijschool Laari, Fitnessclub HS, Kraamzorg Amrani (Den Haag), Jean Paul Kappers, Fris Cleaning, Rioolservice 010, Bouwbedrijf AlexC, Berchemi Schilders, Mekel Bouwadvies (Rotterdam), Steev Hoveniers (Lekkerkerk), Studio voor Cosmeopathy (Zoetermeer), Beautyfull feet (Valkenburg), Berkdar Klusbedrijf (Vlaardingen), Van der Zon Hovenier (Hazerswoude-Rijndijk), The Clean Window (Ridderkerk), Heijdra Services (Delft).
- Let op: Rioolservice 010 heeft het mailadres van Regioriool op de site staan.
- Afgevallen (niet opnieuw): buiten regio bouwbedrijfdelaat, hamglas, impersiglobalbv, gomesschilderwerken, ramo; geen bruikbaar telefoonnummer of e-mail: cvservicerotterdam, allroundklusbedrijfkoot, luijtenverwarming, sisebeauty, viphair-beauty, superworks, beautysalon-magnifique, kapsalonferihan, kapsalonlabella, yalistukadoors, beautycentrumhongkong, mwbouwgroep; geen gegevens: ruigrokkitwerken. Stonden al in Notion: drevijn, schoenmeijer, kizil, warmteenzo, dvanamerongen, acsrijnmond, idinbeeld, schilderwerkenarjanratsma, daallin.
- 20 concepten in Zoho met Calendly-zin, alle 20 in Notion op "Demo klaar" met volgende actie vrijdag 11-12 bellen.

## Stand 09-12-2026 (batch van 25)
- 25 demo's live (config: `verkoop/tools/configs_2026-12-09.py`, teksten in `cfg70_final.json` in de werkomgeving, plan in `plan70.py`, bouw met `assemble70.py`). Productiedeployment dpl_GHswn2FkEgzZWA4VW3VrXibMpJ5o; `prodfiles.json` telt nu 220 bestanden.
- Klanten (bouw, dak, installatie, groen): Global Roof Care en RVA Dakbedekking (Dordrecht), MDB Daktechniek (Hendrik-Ido-Ambacht), Duckdekker, MRN B.V., SimKro en AD Totaal Techniek (Den Haag), RBL Bouw (Zwijndrecht), Hoveniersbedrijf Spaans (Delft), Ecoplan Groen (Capelle), Bestratingen Rotterdam, Van Elten Elektrotechniek, De Zon Elektrotechniek en Gumbs (Rotterdam), Verdonk Tuinaanleg (Zoetermeer), Stap Isolatie (Wateringen), Hameni (Gouda), Gilbert Isolatie (Maasland), AA Loodgieter en Dakdekker Spijkenisse (Spijkenisse), Duro Techniek (Barendrecht), H. van Hoek (Ter Aar), C.O Installatietechniek (Dordrecht), Rhandyman (Leiden), VSM Sloopwerken (Leiderdorp).
- Let op: Gumbs gebruikt een Outlook-adres (james_gumbs@outlook.com).
- Afgevallen (niet opnieuw): regio onbekend oneills; buiten regio kozijnensolution, bruca, hartman, haans, keijzerverbouwingen, lenw, add-daktechniek, hegeraat.
- Werkomgeving: bestanden uit de repo ophalen via raw.githubusercontent met de commit-SHA, niet met de branchnaam (die wordt door de CDN gecachet en geeft oude versies). MCP-calls stoppen na 60 seconden: lang werk (bouwen, deployen, Zoho) in een achtergrondthread draaien en kort pollen; `vx()` slikt prints in threads, dus resultaten in een variabele zetten.
- Alle 25 mails op 09-12 verstuurd (Calendly-zin erin), concepten opgeruimd. In Notion op "Gemaild" met volgende actie vrijdag 11-12 bellen.

## Stand 09-12-2026 (tweede batch van 25)
- 25 demo's live (config: `verkoop/tools/configs_2026-12-09b.py`, teksten in `cfg80_final.json` in de werkomgeving, plan in `plan80.py`, bouw met `assemble80.py`). Productiedeployment dpl_7SMuPBsokd7DXkz5NUztp42Tt3Uz; `prodfiles.json` telt nu 245 bestanden.
- Klanten: Bouw en Installatiebedrijf MUS, TFG Loodgieters, Mulder Kunststofkozijnen, RS Kunststofvloeren en Vos Tuinaanleg (Rotterdam), KiesRenovlies (Reeuwijk), SKM Bouwbedrijf (Noordwijk), Bart Grisnich Hoveniers (Lisse), GJ stukadoorsbedrijf, CVketelvervangen en Tradette (Den Haag), Holland MetaalWerk en Uw-Parketteur (Naaldwijk), Bouwmaker en De Alphense Stukadoor (Alphen aan den Rijn), Dakdekker Zuid-Holland (Gouda), Schildersbedrijf Carlo Noort (Voorhout), Glasdesign (Schiedam), Magna Vloeren (Bergambacht), YH Installaties (Bergschenhoek), Timmbouw (Delft), Stijnen Installatietechniek (Vlaardingen), Euroklusser (Dordrecht), Murre Bouw (Capelle aan den IJssel), Uw Schilder om de Hoek (Voorschoten).
- Murre Bouw is niet bereikbaar vanuit de werkomgeving; teksten via Firecrawl, geen eigen foto's. Vos Tuinaanleg noemt geen plaats op de site; Rotterdam volgens Werkspot.
- Afgevallen (niet opnieuw): buiten regio plafondenmuren, devastgoedschilder, renrklimaat, lenwkozijnen, altenaboom, dpbestratingen, rts, debeteredakdekker, impersiglobal, dellebeke, schuur.expert, eco-logisch, allroundgarden (sjabloon); geen bruikbaar contact wvointeriors, bergenberg, denhaagloodgieter, badkamer-verbouwen, mit.nu, nieuwbouwwand (plaats onbekend), tctbouw (plaats onbekend); al in Notion globalroofcare, kizilexclusive, dvanamerongen, bestratingen-rotterdam, ecoplangroen.
- Werkomgeving: tijdens het bouwen crashte de sandbox (1 GB geheugen); de gebouwde bestanden in `/mnt/files` bleven staan. Na een crash een nieuwe Composio-sessie starten. `pkill -f build_rest.py` niet gebruiken: dat stopt ook de eigen shell.
- Mails op 09-12 direct verstuurd via Zoho, met Calendly-zin: 22 van 25 verstuurd, in Notion op "Gemaild" met volgende actie vrijdag 11-12 bellen.
- Na 22 verzonden mails (plus de 59 van eerder vandaag) blokkeerde Zoho verder verzenden: "550 5.4.6 Unusual sending activity detected". De Alphense Stukadoor, Uw Schilder om de Hoek en Vos Tuinaanleg staan daarom als concept in Zoho en in Notion op "Demo klaar" (actie: versturen op 10-12). Les: niet meer dan ongeveer 25 mails per dag direct versturen; spreid grotere batches over meerdere dagen.
- De Zoho-aanroep voor Tradette gaf geen antwoord terug, maar de mail is wel afgeleverd (gecontroleerd met ZOHO_MAIL_SEARCH_MESSAGES op to:). Bij een vastgelopen verzendthread eerst zo controleren voordat je opnieuw verstuurt.
