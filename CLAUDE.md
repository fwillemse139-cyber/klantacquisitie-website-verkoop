# Werkafspraken: klantacquisitie Suerte Marketing

Floris Willemse (Suerte Marketing) verkoopt websites aan lokale bedrijven. Als hij "volgende klant" zegt, lever je een compleet pakket. Lees eerst `verkoop/overdracht-lokaal.md` voor de werkwijze en de stand van zaken.

## Het pakket per klant
1. Zoek een bedrijf in de regio Den Haag, Delft, Rijswijk, Westland of omgeving (bouw, renovatie, dak en aanverwant) met een echt zwakke site. Controleer eerst in Notion of het bedrijf al in de Pipeline staat.
2. Verzamel bedrijfsgegevens, eigen foto's en het logo. Controleer elk verbeterpunt zelf op de site.
3. Bouw een demo in `demos/<bedrijf>/index.html`. Gebruik de meest recente demo als sjabloon. Altijd `noindex`, de gele balk "Voorbeeld" en lege plekken voor reviews.
4. Publiceer op Vercel als `<bedrijf>-demo` en bekijk een screenshot.
5. Schrijf `demos/<bedrijf>/mail-en-belnotities.md` volgens `verkoop/templates/mail-demo.md`.
6. Zet het bedrijf in Notion (Suerte → Website Klantacquisitie → Pipeline) op "Demo klaar". Na "verzonden" zet je het op "Gemaild", met de volgende actie op vrijdag bellen.
7. Commit en push.

## Vaste regels
- Geen emoji's, niet op sites, niet in Notion en niet in mails.
- Nooit oude klanten of referenties noemen.
- Geen verzonnen reviews.
- Onderwerp: "[Bedrijfsnaam], ik heb uw website alvast vernieuwd".
- Werktelefoon Floris: +31 6 24 57 55 30.
- Calendly (kennismaking, 15 of 30 min, de klant kiest): https://calendly.com/floriswillemse-suertemarketing/30min. Zet deze link in elke demo- en opvolgmail, direct na de zin over vrijdag bellen: "Liever zelf een moment kiezen? Plan dan hier een kort gesprek van 15 of 30 minuten: [link]".

## Publiceren (stand 16-11-2026)
- Vercel (Hobby) zit op de limiet van 200 projecten. Nieuwe projecten `<bedrijf>-demo` lukken niet meer.
- Nieuwe demo's gaan daarom naar het project `suerte-demos` als map: `https://suerte-demos.vercel.app/<slug>/` (met `vercel.json` die `X-Robots-Tag: noindex` meestuurt).
- Een deployment vervangt alle bestanden. Neem bestaande mappen mee door ze met `sha` + `size` te verwijzen (POST `/v13/deployments` via Composio `proxy_execute`); alleen nieuwe bestanden gaan als `data` mee. Composio staat maximaal 4,7 MB per request toe, dus één nieuwe demo per deployment.
- Demo's bouwen met `verkoop/tools/gen_demo.py` (draait in de Composio-werkomgeving) en een configbestand per batch, zoals `verkoop/tools/configs_2026-11-16.py`. De gebouwde HTML staat in de werkomgeving onder `/mnt/files/suerte/demos/<slug>/`.
- Gebruik geen foto's die op de site van de klant uit een WordPress-thema komen (stock) alsof het hun werk is. Sfeerbeelden van Unsplash mogen, maar dan niet onder een kop als "onze projecten".
- Mailformaat: zie de laatst verzonden mails in Zoho (kort, drie punten onder "Wat deze website voor u doet"). Concepten via `ZOHO_MAIL_MESSAGES_CREATE_DRAFT` (account 369948000000002002, regio eu).
