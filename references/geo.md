# GEO: zichtbaarheid in AI-zoeksystemen

Geldt voor elke site. GEO bouwt verder op technische SEO; het vervangt die niet. Een pagina die niet crawlbaar is, wordt ook niet geciteerd.

## 1. Bereikbaarheid voor AI-bots

- **Ruwe HTML is de basis.** De meeste AI-crawlers voeren geen JavaScript uit. De rendering-gate in SKILL.md is voor GEO nog belangrijker dan voor Google.
- **Bewuste keuze in robots.txt.** Maak onderscheid tussen bots die trainen en bots die live zoeken en citeren. Veel aanbieders hebben aparte user-agents, bijvoorbeeld bij OpenAI `GPTBot` (training) en `OAI-SearchBot` (zoeken) plus `ChatGPT-User` (opvragingen door gebruikers), bij Anthropic `ClaudeBot`, `Claude-SearchBot` en `Claude-User`, en `PerplexityBot`. Google gebruikt `Google-Extended` als token om gebruik voor Gemini-training te regelen, los van Googlebot. Controleer de actuele lijst in de documentatie van de aanbieders, want die verandert.
- **Een gangbare keuze** voor bedrijven die zichtbaar willen zijn: zoek- en gebruikersbots toelaten, en per klant beslissen over trainingsbots. Vraag het de gebruiker als het niet duidelijk is; het is een zakelijke keuze, geen technische.
- **Firewall en botbeveiliging.** Cloudflare en vergelijkbare diensten blokkeren AI-bots soms standaard. Controleer de instellingen als de gebruiker AI-zichtbaarheid wil maar bots geen toegang krijgen.

## 2. Feiten server-side en leesbaar

AI-systemen citeren concrete, controleerbare informatie. Zorg dat die als tekst in de HTML staat:

- prijzen of prijsranges, pakketten
- adressen, openingsuren, werkgebied
- specificaties, afmetingen, compatibiliteit
- oprichtingsjaar, aantal klanten, certificeringen, team
- voorwaarden (levering, retour, garantie)

Niet alleen in afbeeldingen, pdf's, tooltips of client-side opgehaalde widgets.

## 3. Entiteitsinformatie

Zoeksystemen moeten begrijpen wie het merk is en kunnen controleren dat het bestaat.

- Een over-ons-pagina met feiten: wie, wat, waar, sinds wanneer, voor wie.
- Teampagina's of auteursprofielen met expertise.
- Organization-schema met `sameAs` naar externe profielen.
- Consistente naam, adres en beschrijving over de site, Google Business Profile, LinkedIn en directories.

## 4. Content die citeerbaar is

- Beantwoord de kernvraag van de pagina bovenaan in één tot drie zinnen, en werk daarna uit.
- Gebruik duidelijke koppen die als vraag of onderwerp leesbaar zijn.
- Tabellen en lijsten voor vergelijkingen en specificaties.
- Vergelijkings- en alternatievenpagina's ("X vs Y", "alternatief voor X") worden vaak geciteerd bij B2B en SaaS.
- Toon actualiteit: zichtbare datum van laatste update bij content waar dat telt.
- Bronvermelding bij cijfers en claims.

## 5. llms.txt

`llms.txt` is een voorstel voor een markdown-bestand in de root dat een site samenvat voor taalmodellen. Er is geen bewijs dat grote AI-zoeksystemen het systematisch gebruiken. Behandel het als optioneel en goedkoop: voeg het toe als de gebruiker het wil, maar presenteer het niet als een factor met aangetoonde impact.

## 6. Meten

AI-zichtbaarheid meet je niet in Search Console. Adviseer na de fixes een meting met een AI-visibility-tool die prompts over meerdere AI-systemen opvolgt (vermeldingen, citaties, share of voice tegenover concurrenten), en een herhaalmeting na enkele weken. Leg de nulmeting vast vóór de fixes als dat nog kan.
