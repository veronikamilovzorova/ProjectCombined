# Testiplaani mall

*   **Autor:** Gemini CLI
*   **Kuupäev:** 30. jaanuar 2026
*   **Versioon:** 1.0

## 1. Sissejuhatus (eesmärk, kontekst)
- Projekti nimi: Testing Project Combined
- Osapooled ja rollid: Arendajad, Testijad, Projektijuht

## 2. Ulatus
- Kaasatud moodulid (backend, frontend, API-d, CI, koormus)
- Mittekäsitletavad osad

## 3. Nõuded ja aktsepteerimiskriteeriumid
- Funktsionaalsed nõuded
  - API-d: Kõik backend API endpoint'id peavad vastama spetsifikatsioonile ja tagastama korrektseid andmeid.
    - Ühiktestid: Backend API ühiktestid on realiseeritud Pytestiga failis `tests-python/test_api.py`. Nende tulemused on kättesaadavad logifailis `docs/results/pytest/pytest.log`.
    - Integratsioonitestid: Backend API integratsioonitestid on realiseeritud Pytestiga failis `tests-integration/test_koostoime.py`. Nende tulemused on kättesaadavad logifailis `docs/results/integration/integration.log`.
    - Aktsepteerimiskriteeriumid: API testid läbivad 100%, veakoode käsitletakse korrektselt. Kõik integratsioonitestid läbivad.
    - Mõõdikud: Testide läbimise protsent, API vastuseaeg.
  - GA4: Google Analytics 4 sündmused peavad olema korrektselt implementeeritud ja andmed peavad laekuma GA4 raportitesse.
    - Aktsepteerimiskriteeriumid: Kõik määratletud GA4 sündmused (nt lehevaatamised, nupuvajutused) on jälgitavad.
    - Mõõdikud: Andmete korrektne laekumine GA4-sse.
  - A/B testimine: A/B testimise lahendus peab võimaldama erinevate variantide kuvamist kasutajatele ja tulemuste analüüsi.
    - Ühiktestid: Frontend A/B loogika ühiktestid on realiseeritud Jestiga failis `tests-js/__tests__/ab.test.js`. Nende tulemused on kättesaadavad logifailis `docs/results/jest/jest.log`.
    - Aktsepteerimiskriteeriumid: Erinevad versioonid laetakse korrektselt, tulemused on mõõdetavad ja analüüsitavad.
    - Mõõdikud: Konversioonimäärade erinevused A/B gruppide vahel, kasutaja seotus (engagement), klikkimise määr (CTR). Minimaalne prooviaeg: 2 nädalat või kuni statistiliselt oluline tulemus on saavutatud.
  - CI: Pidev integratsiooni (CI) süsteem peab automaatselt käivitama testid ja ehitama rakenduse iga koodimuudatusega.
    - Aktsepteerimiskriteeriumid: Kõik testid läbivad CI käigus, ehitus on edukas.
    - Mõõdikud: CI/CD pipeline läbimise aeg, ebaõnnestumiste määr.
  - Locust (koormustestimine): Süsteem peab taluma ettenähtud koormust ilma jõudluse languseta.
    - Aktsepteerimiskriteeriumid: Süsteem vastab jõudlusnõuetele ettenähtud kasutajate arvu juures (nt 1000 samaaegset kasutajat).
    - Mõõdikud: Läbilaskevõime (requests/sec), vastuseaeg, veamäär koormuse all.
- Mittenõuded (jõudlus, turvalisus)
  - Jõudlus: Süsteem on optimeeritud kiireks tööks vastavalt eespool toodud koormustestimise kriteeriumidele.
  - Turvalisus: Põhilised turvanõuded on täidetud (nt andmete krüpteerimine edastamisel).
- Aktsepteeritavuse kontroll-leht: Asjakohased testjuhtumid on loodud ja läbitud kõigi funktsionaalsete ja mittefunktsionaalsete nõuete jaoks.

## 4. Riskid ja maandus
- Riskitabel:

| ID  | Kirjeldus                        | Mõju      | Tõenäosus | Maandus                                                |
| :-- | :------------------------------- | :-------- | :-------- | :----------------------------------------------------- |
| R01 | Integratsiooniprobleemid         | Kõrge     | Keskmine  | Pidev integratsioonitestimine, selged API spetsifikatsioonid |
| R02 | Jõudlusprobleemid koormuse all   | Kõrge     | Keskmine  | Regulaarne koormustestimine Locustiga (väliste API-de mo(c)kimisega stabiilsete tulemuste tagamiseks)                  |
| R03 | Ebakorrektsed GA4 andmed         | Keskmine  | Madal     | GA4 andmete regulaarne kontroll ja valideerimine      |
| R04 | A/B testimise seadistusvead      | Keskmine  | Madal     | A/B testimise seadistuse topeltkontroll                |
| R05 | Ressursside puudus testimiseks   | Keskmine  | Madal     | Testimisplaani realistlik ajastamine ja ressursside tagamine |

## 5. Meetodid ja tööriistad
- Testimise liigid (ühiku, integratsiooni, A/B, koormus)
- Automaatika vahendid (pytest, Jest, Locust, GitHub Actions)

## 6. Testkeskkonnad ja andmed
- Konfiguratsioonid:
  - Operatsioonisüsteem: MacOS/Linux (development), Linux (CI/production)
  - Python: 3.9 (.venv põhjal)
  - Node.js: (tests-js/node_modules põhjal)
- Testandmete allikad (mock, API sandbox)

## 7. Ajajoon ja vastutajad
- 10-tunnine ajajoon testimiseks:
  - Tund 1-2: Testiplaani ülevaatamine ja täpsustamine (Testijad, Projektijuht)
  - Tund 3-4: Ühiktestide loomine/uuendamine (Arendajad)
  - Tund 5-6: Integratsioonitestide loomine/uuendamine (Arendajad, Testijad)
  - Tund 7: A/B testimise seadistamine (Arendajad, Marketing)
  - Tund 8: GA4 sündmuste valideerimine (Testijad, Marketing)
  - Tund 9: Koormustestide käivitamine Locustiga (Testijad)
  - Tund 10: Raporteerimine ja tulemuste analüüs (Testijad, Projektijuht)
- Omanikud iga tegevuse ees

## 8. Raporteerimine
- Aruannete formaadid ja asukoht `docs/results/`
- Edukriteeriumid (nt kõik kriitilised testid rohelised)