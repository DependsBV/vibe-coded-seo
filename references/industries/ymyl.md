# YMYL-sectoren

YMYL ("Your Money or Your Life") zijn onderwerpen die gezondheid, financiële situatie, veiligheid of rechten van mensen kunnen beïnvloeden: zorg en gezondheid, financiën en verzekeringen, juridisch advies, veiligheid, en informatie over overheid en burgerzaken. Zoekmachines en AI-systemen leggen hier de lat voor betrouwbaarheid hoger.

Gebruik deze module naast het sitetype als de sector YMYL is.

## Wat extra aandacht krijgt

**Wie staat erachter**
- Volledige bedrijfsgegevens: juridische naam, ondernemingsnummer, adres, toezichthouder of erkenning (bijvoorbeeld FSMA-registratie bij financiële diensten in België, RIZIV-nummer of beroepsorde bij zorgverleners, balie bij advocaten).
- Teampagina's met kwalificaties.

**Wie schreef of controleerde de content**
- Auteur met relevante expertise, en waar passend een vermelding "nagelezen door" met naam en kwalificatie.
- Zichtbare datum van laatste inhoudelijke controle.

**Bronnen**
- Verwijzingen naar primaire bronnen (wetgeving, officiële instanties, wetenschappelijke publicaties).

**Juridische en verplichte informatie**
- Disclaimers waar wettelijk vereist, privacybeleid, cookiebeleid, klachtenprocedure.
- Bij financiële producten: kosten, risico's en voorwaarden duidelijk en volledig. Die informatie nooit inkorten om een pagina compacter te maken.

## Vibe-coded valkuilen in YMYL

- AI-gegenereerde copy met algemene of onjuiste claims over gezondheid, rendement of rechten. Signaleer zulke claims in de audit en laat ze controleren door een vakexpert. Herschrijf ze niet zelf tot nieuwe inhoudelijke claims.
- Placeholder-teams, verzonnen testimonials of stockfoto's als "ons team". Signaleer dit als prioriteit; het schaadt vertrouwen en kan misleidend zijn.
- Ontbrekende wettelijke vermeldingen omdat de generator ze niet voorzag.

## Structured data

- `Organization` met `identifier` (ondernemingsnummer), `address`, `sameAs` naar officiële registers waar mogelijk.
- `Person` voor auteurs en reviewers met `hasCredential` of `jobTitle`.
- Zorg: `MedicalOrganization` of een specifiek subtype (`Dentist`, `Physician`) waar passend. Gebruik medische schema's voor content alleen als de inhoud door professionals is opgesteld.
- `Article` met `author` en eventueel `reviewedBy` op `WebPage`.

## GEO

AI-systemen zijn bij YMYL-vragen terughoudender en verwijzen vaker naar gezaghebbende bronnen. Vermeldingen op officiële of erkende externe bronnen (beroepsverenigingen, overheidssites, kwaliteitsmedia) wegen hier zwaarder dan in andere sectoren.
