# Matrice di tracciabilità del porting GEC

Tracciabilità tra i test di integrazione originali del calcolatore AFM
(`pagopa-afm-calculator/integration-test`, Cucumber JS) e il loro porting in
`src/integration/gec` (Behave, Gherkin in italiano).

Scopo: verificare che il primo step del porting sia **isofunzionale** (stessi
scenari, stesse richieste, stessi controlli) e offrire al team di prodotto che ha
scritto i test originali un unico documento su cui rivedere le differenze.

I feature file sono scritti in italiano per scelta di progetto; i titoli degli
scenari sono riportati alla lettera nelle due lingue (originali in inglese, port
in italiano). Ogni riga delle tabelle seguenti è uno scenario **originale** (53 in
totale).

## 1. Riepilogo

| Esito | Scenari |
|---|---|
| Equivalente | 16 |
| Equivalente, con note (controlli più stretti o differenze tecniche minori, vedi sezione 4) | 32 |
| Deviazione (il port verifica qualcosa che l'originale non verificava) | 4 |
| Non portato | 1 |

Lato port: 48 scenari/schemi Gherkin si espandono in 52 esecuzioni
(`FEAT_005_01` espande 4 scenari originali, `FEAT_006_06` ne espande 2).

Verificato con script, non a occhio:

- ogni payload del port (`payload.yaml`) è identico al body JSON scritto inline nella feature originale (campi `null` ignorati);
- ogni tabella di valori attesi (`onUs`, `idsCiBundle`, codici EC, `bundleId`) è identica;
- i file di configurazione JSON (`data.json`, `bundle_poste.json`, `payment-methods-*.json`) sono identici;
- host dev/uat, id dei canali Poste e tabelle issuer coincidono con i `.env.dev` / `.env.uat` originali.

Non verificato: per questa analisi non è stato eseguito nulla su DEV/UAT.

## 2. Come leggere le tabelle

Codici delle asserzioni (dizionario completo step originale → step del port nella
sezione 5): `STATUS n`, `ONE_PER_PSP`, `ONUS_ORDER`, `IDS_CI_BUNDLE`, `FEE_SUM`,
`EC_CODES` (`FEE_SUM+EC_CODES` è un unico step nell'originale), `BUNDLE_ID_ORDER`,
`BODY_EQUALS`, `POSTE_PRESENT` / `POSTE_ABSENT`, `PM_PRESENT`, `PM_ABSENT`,
`PM_STATES(table)`, `CART_FIRST`, `ALPHA`. Un `*` finale indica un'asserzione che
esiste solo nel port.

"V2 … (+maxOccurrences=10)": l'originale aggiunge `?maxOccurrences=10`
(`AFM_API_EXTENSION_V2`) a ogni chiamata V2; il port fa lo stesso tramite
`gec.extension`.

## 3. Matrice degli scenari

### V1 – commissioni per PSP (`getFeeByPsp.feature` → FEAT_001)

| # | Origine (file:riga) / titolo | Richiesta | Port (feature, tag) / titolo | Chiave payload nel port | Asserzioni (origine → port) | Esito |
|---|---|---|---|---|---|---|
| 1 | `getFeeByPsp.feature:6`<br>Get List of fees by CI, amount, method, touchpoint and single PSP | V1 POST /psps/PPAYITR1XXX/fees | `FEAT_001` @gec_001_01<br>Recupero delle commissioni per CI, importo, metodo, touchpoint e singolo PSP | `commissioni_ci_importo_metodo_touchpoint` | STATUS 200, BODY_EQUALS<br>→ STATUS 200, BODY_EQUALS | Equivalente |
| 2 | `getFeeByPsp.feature:54`<br>Get List of fees by CI, amount, method and single PSP | V1 POST /psps/PPAYITR1XXX/fees | `FEAT_001` @gec_001_02<br>Recupero delle commissioni per CI, importo, metodo e singolo PSP | `commissioni_ci_importo_metodo` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 3 | `getFeeByPsp.feature:81`<br>Get List of fees by CI, amount and single PSP | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_03<br>Recupero delle commissioni per CI, importo e singolo PSP | `commissioni_ci_importo` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 4 | `getFeeByPsp.feature:110`<br>Get List of fees by CI, amount, touchpoint and single PSP | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_04<br>Recupero delle commissioni per CI, importo, touchpoint e singolo PSP | `commissioni_ci_importo_touchpoint` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 5 | `getFeeByPsp.feature:140`<br>Get List of fees by CI, amount, touchpoint and single PSP 2 | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_05<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP e con timbro digitale | `commissioni_ci_importo_touchpoint_timbro_digitale` | STATUS 200, BODY_EQUALS<br>→ STATUS 200, BODY_EQUALS | Equivalente |
| 6 | `getFeeByPsp.feature:218`<br>Get List of fees by CI, amount, touchpoint, single PSP and above threshold | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_06<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP oltre il limite di importo | `commissioni_ci_importo_touchpoint_oltre_limite` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 7 | `getFeeByPsp.feature:248`<br>Get fee by psp with non-existing bin | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_07<br>Recupero delle commissioni per PSP con bin non esistente | `commissioni_bin_non_esistente` | STATUS 200, BODY_EQUALS<br>→ STATUS 200, BODY_EQUALS | Equivalente |
| 8 | `getFeeByPsp.feature:278`<br>Get List of fees by CI, amount, method, touchpoint and single PSP for AMEX payment | V1 POST /psps/UNCRITMM/fees | `FEAT_001` @gec_001_08<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP per pagamenti AMEX | `commissioni_ci_importo_touchpoint_amex` | STATUS 200, BODY_EQUALS<br>→ STATUS 200, BODY_EQUALS | Equivalente |
| 9 | `getFeeByPsp.feature:189`<br>Get List of fees by CI, amount, touchpoint and single PSP 3 | V1 POST /psps/BPPIITRRXXX/fees | `FEAT_001` @gec_001_09<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP e con timbro digitale su entrambi i trasferimenti | `commissioni_ci_importo_touchpoint_timbro_digitale_entrambi` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |

### V1 – commissioni (`getFees.feature` → FEAT_002)

| # | Origine (file:riga) / titolo | Richiesta | Port (feature, tag) / titolo | Chiave payload nel port | Asserzioni (origine → port) | Esito |
|---|---|---|---|---|---|---|
| 1 | `getFees.feature:7`<br>Execute a GetFees request | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_01<br>Recupero delle commissioni per importo, metodo e touchpoint | `commissioni_importo_metodo_touchpoint` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 2 | `getFees.feature:38`<br>Execute a GetFees request 2 | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_02<br>Recupero delle commissioni per importo e metodo | `commissioni_importo_metodo` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 3 | `getFees.feature:73`<br>Get List of fees by CI, amount, method and single PSP | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_03<br>Recupero delle commissioni per CI, importo, metodo e singolo PSP | `commissioni_ci_importo_metodo_psp` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 4 | `getFees.feature:103`<br>Get List of fees by CI, amount, touchpoint and single PSP | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_04<br>Recupero delle commissioni per CI, importo, touchpoint e singolo PSP | `commissioni_ci_importo_touchpoint_psp` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 5 | `getFees.feature:134`<br>Get List of fees by CI, amount, touchpoint and single PSP 2 | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_05<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP e con timbro digitale su una richiesta | `commissioni_ci_importo_touchpoint_timbro_digitale_singolo_psp` | STATUS 200, BODY_EQUALS<br>→ STATUS 200, BODY_EQUALS | Equivalente |
| 6 | `getFees.feature:185`<br>Get List of fees by CI, amount, touchpoint and single PSP 3 | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_06<br>Recupero delle commissioni per CI, importo, touchpoint, singolo PSP e con timbro digitale | `commissioni_ci_importo_touchpoint_timbro_digitale_psp` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 7 | `getFees.feature:217`<br>Execute a GetFees request and above threshold | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_07<br>Recupero delle commissioni oltre il limite | `commissioni_oltre_limite` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |
| 8 | `getFees.feature:253`<br>Execute a GetFees request with non-existing bin | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_08<br>Recupero delle commissioni con bin non esistente | `commissioni_bin_non_esistente_2` | STATUS 200, ONUS_ORDER<br>→ STATUS 200 | Equivalente |
| 9 | `getFees.feature:280`<br>Execute a GetFees request with allCcp flag set to false | V1 POST /fees?maxOccurrences=10&allCcp=false | `FEAT_002` @gec_002_09<br>Recupero delle commissioni con impostazione allCcp spenta | `commissioni_ccp` | STATUS 200, POSTE_ABSENT<br>→ STATUS 200, POSTE_ABSENT | Equivalente |
| 10 | `getFees.feature:306`<br>Execute a GetFees request with allCcp flag set to true | V1 POST /fees?maxOccurrences=10&allCcp=true | `FEAT_002` @gec_002_10<br>Recupero delle commissioni con impostazione allCcp accesa | `commissioni_ccp` | STATUS 200, POSTE_PRESENT<br>→ STATUS 200, POSTE_PRESENT | Equivalente |
| 11 | `getFees.feature:332`<br>Execute a GetFees request for AMEX payment | V1 POST /fees?maxOccurrences=10 | `FEAT_002` @gec_002_11<br>Recupero delle commissioni per un pagamento AMEX | `commissioni_amex` | STATUS 200, ONUS_ORDER<br>→ STATUS 200, ONUS_ORDER | Equivalente, con note (D4) |

### V2 – commissioni per PSP (`getFeesByPspMulti.feature` → FEAT_003)

| # | Origine (file:riga) / titolo | Richiesta | Port (feature, tag) / titolo | Chiave payload nel port | Asserzioni (origine → port) | Esito |
|---|---|---|---|---|---|---|
| 1 | `getFeesByPspMulti.feature:6`<br>Commission is higher than the sum of the fees (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_01<br>Commissione superiore alla somma delle commissioni con PSP specificato | `commissioni_v2_psp_superiore` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 2 | `getFeesByPspMulti.feature:37`<br>Commission is lower than the sum of the fees (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_02<br>Commissione inferiore alla somma delle commissioni con PSP specificato | `commissioni_v2_psp_inferiore` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 3 | `getFeesByPspMulti.feature:68`<br>No ciBundles present (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_03<br>Nessun bundle del creditore presente con PSP specificato | `commissioni_v2_psp_senza_ci_bundle` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE(empty)*, EC_CODES(empty)* | **Deviazione** (D2) |
| 4 | `getFeesByPspMulti.feature:107`<br>Multiple ciBundles present but one paymentNoticeItem has EC code not corresponding (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_04<br>Bundle del creditore multipli con codice EC di un avviso non corrispondente e PSP specificato | `commissioni_v2_psp_ec_non_corrispondente` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE(empty)*, EC_CODES(empty)* | **Deviazione** (D2) |
| 5 | `getFeesByPspMulti.feature:146`<br>Multiple ciBundles present but only one element in the paymentNotice (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_05<br>Bundle del creditore multipli con un solo avviso di pagamento e PSP specificato | `commissioni_v2_psp_un_avviso` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 6 | `getFeesByPspMulti.feature:177`<br>Multiple ciBundles and multiple paymentNoticeItems (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_06<br>Bundle del creditore e avvisi di pagamento multipli con PSP specificato | `commissioni_v2_psp_piu_avvisi` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 7 | `getFeesByPspMulti.feature:218`<br>Multiple ciBundles present with multiple attributes, cartesian product is returned (psp id specified) | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_07<br>Bundle del creditore con più attributi e prodotto cartesiano con PSP specificato | `commissioni_v2_psp_prodotto_cartesiano` | STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 8 | `getFeesByPspMulti.feature:259`<br>Multiple bundles are available, but only one is returned | V2 POST /psps/PPAYITR1XXX/fees (+maxOccurrences=10) | `FEAT_003` @GEC_004_08<br>Più bundle disponibili ma ne viene restituito uno solo con PSP specificato | `commissioni_v2_psp_un_solo_bundle` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |

### V2 – commissioni (`getFeesMulti.feature` → FEAT_004 / FEAT_005)

| # | Origine (file:riga) / titolo | Richiesta | Port (feature, tag) / titolo | Chiave payload nel port | Asserzioni (origine → port) | Esito |
|---|---|---|---|---|---|---|
| 1 | `getFeesMulti.feature:6`<br>Commission is higher than the sum of the fees | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_01<br>Commissione superiore alla somma delle commissioni | `commissioni_v2_superiore` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 2 | `getFeesMulti.feature:44`<br>Commission is higher than the sum of the fees with one psp | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_02<br>Commissione superiore alla somma delle commissioni con un solo PSP richiesto | `commissioni_v2_superiore_un_psp` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 3 | `getFeesMulti.feature:79`<br>Commission is lower than the sum of the fees | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_03<br>Commissione inferiore alla somma delle commissioni | `commissioni_v2_inferiore` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 4 | `getFeesMulti.feature:117`<br>No ciBundles present | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_04<br>Nessun bundle del creditore presente | `commissioni_v2_senza_ci_bundle` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE(empty)*, EC_CODES(empty)* | **Deviazione** (D2) |
| 5 | `getFeesMulti.feature:161`<br>Multiple ciBundles present but one paymentNoticeItem has EC code not corresponding | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_05<br>Bundle del creditore multipli con codice EC di un avviso non corrispondente | `commissioni_v2_ec_non_corrispondente` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE(empty)*, EC_CODES(empty)* | **Deviazione** (D2) |
| 6 | `getFeesMulti.feature:205`<br>Multiple ciBundles present but only one element in the paymentNotice | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_06<br>Bundle del creditore multipli con un solo avviso di pagamento | `commissioni_v2_un_avviso` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 7 | `getFeesMulti.feature:241`<br>Multiple ciBundles and multiple paymentNoticeItems | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_07<br>Bundle del creditore e avvisi di pagamento multipli | `commissioni_v2_piu_avvisi` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 8 | `getFeesMulti.feature:287`<br>Multiple ciBundles present with multiple attributes, cartesian product is returned | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_08<br>Bundle del creditore con più attributi e prodotto cartesiano restituito | `commissioni_v2_prodotto_cartesiano` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 9 | `getFeesMulti.feature:333`<br>Multiple ciBundles and multiple paymentNoticeItems | V2 POST /fees (+maxOccurrences=10) | — | — | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES | **Non portato** (D1) |
| 10 | `getFeesMulti.feature:379`<br>Multiple bundles are available, but only one per psp is returned | V2 POST /fees (+maxOccurrences=10) | `FEAT_004` @GEC_004_09<br>Più bundle disponibili ma ne viene restituito uno solo per PSP | `commissioni_v2_un_bundle_per_psp` | STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM+EC_CODES<br>→ STATUS 200, ONE_PER_PSP, ONUS_ORDER, IDS_CI_BUNDLE, FEE_SUM, EC_CODES | Equivalente, con note (D3) |
| 11 | `getFeesMulti.feature:417`<br>Bundles ordered by fee and onUsFirst false | V2 POST /fees (+maxOccurrences=10) with onUsFirst false and orderBy fee | `FEAT_005` @gec_005_01<br>Ordinamento delle opzioni bundle per criterio e priorità onUsFirst | `commissioni_v2_ordinamento (outline, esempio 1)` | STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER<br>→ STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER | Equivalente |
| 12 | `getFeesMulti.feature:448`<br>Bundles ordered by fee and onUsFirst true | V2 POST /fees (+maxOccurrences=10) with onUsFirst true and orderBy fee | `FEAT_005` @gec_005_01<br>Ordinamento delle opzioni bundle per criterio e priorità onUsFirst | `commissioni_v2_ordinamento (outline, esempio 2)` | STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER<br>→ STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER | Equivalente |
| 13 | `getFeesMulti.feature:479`<br>Bundles ordered by pspname and onUsFirst true | V2 POST /fees (+maxOccurrences=10) with onUsFirst false and orderBy pspname | `FEAT_005` @gec_005_01<br>Ordinamento delle opzioni bundle per criterio e priorità onUsFirst | `commissioni_v2_ordinamento (outline, esempio 3)` | STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER<br>→ STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER | Equivalente |
| 14 | `getFeesMulti.feature:510`<br>Bundles ordered by pspname and onUsFirst true | V2 POST /fees (+maxOccurrences=10) with onUsFirst true and orderBy pspname | `FEAT_005` @gec_005_01<br>Ordinamento delle opzioni bundle per criterio e priorità onUsFirst | `commissioni_v2_ordinamento (outline, esempio 4)` | STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER<br>→ STATUS 200, ONE_PER_PSP, BUNDLE_ID_ORDER | Equivalente |

### Metodi di pagamento (`getPaymentMethods*.feature` → FEAT_006 / FEAT_007)

| # | Origine (file:riga) / titolo | Richiesta | Port (feature, tag) / titolo | Chiave payload nel port | Asserzioni (origine → port) | Esito |
|---|---|---|---|---|---|---|
| 1 | `getPaymentMethodsUserTouchpointOk.feature:7`<br>Simple search payment request using userTouchpoint IO, which is present in the payment methods configuration | V1 POST /payment-methods/search | `FEAT_006` @gec_006_01<br>Ricerca con touchpoint IO presente nella configurazione dei metodi di pagamento | `ricerca_metodi_touchpoint_io_ios` | STATUS 200, PM_PRESENT, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, CART_FIRST, ALPHA | Equivalente, con note (D5) |
| 2 | `getPaymentMethodsUserTouchpointKo.feature:7`<br>Search payment request using userTouchpoint IO, which is not present in the payment methods configuration | V1 POST /payment-methods/search | `FEAT_006` @gec_006_02<br>Ricerca con touchpoint IO non presente nella configurazione dei metodi di pagamento | `ricerca_metodi_touchpoint_io_ios` | STATUS 200, PM_ABSENT<br>→ STATUS 200, PM_ABSENT | Equivalente |
| 3 | `getPaymentMethodsUserTouchpointKo.feature:38`<br>Search payment request using incorrect userTouchpoint value | V1 POST /payment-methods/search | `FEAT_006` @gec_006_06<br>Ricerca rifiutata per touchpoint o dispositivo utente con valore non valido | `ricerca_metodi_touchpoint_non_valido (outline, esempio 1)` | STATUS 400, BODY_EQUALS<br>→ STATUS 400, BODY_EQUALS | Equivalente |
| 4 | `getPaymentMethodsUserDeviceOk.feature:7`<br>Search payment request using userDevice WEB, which is present in the payment methods configuration | V1 POST /payment-methods/search | `FEAT_006` @gec_006_03<br>Ricerca con dispositivo utente WEB presente nella configurazione dei metodi di pagamento | `ricerca_metodi_device_web` | STATUS 200, PM_PRESENT, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, CART_FIRST, ALPHA | Equivalente, con note (D5) |
| 5 | `getPaymentMethodsNoUserDeviceOk.feature:7`<br>Search payment request using no userDevice | V1 POST /payment-methods/search | `FEAT_006` @gec_006_04<br>Ricerca senza indicare il dispositivo utente | `ricerca_metodi_senza_device` | STATUS 200, PM_PRESENT, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, CART_FIRST, ALPHA | Equivalente, con note (D5) |
| 6 | `getPaymentMethodsUserDeviceKo.feature:7`<br>Search payment request using userDevice WEB, which is not present in the payment methods configuration | V1 POST /payment-methods/search | `FEAT_006` @gec_006_05<br>Ricerca con dispositivo utente WEB non presente nella configurazione dei metodi di pagamento | `ricerca_metodi_device_web` | STATUS 200, PM_ABSENT<br>→ STATUS 200, PM_ABSENT | Equivalente |
| 7 | `getPaymentMethodsUserDeviceKo.feature:38`<br>Search payment request using incorrect userDevice value | V1 POST /payment-methods/search | `FEAT_006` @gec_006_06<br>Ricerca rifiutata per touchpoint o dispositivo utente con valore non valido | `ricerca_metodi_device_non_valido (outline, esempio 2)` | STATUS 400, BODY_EQUALS<br>→ STATUS 400, BODY_EQUALS | Equivalente |
| 8 | `getPaymentMethodsRangeAmount.feature:7`<br>Search payment request for range amount | V1 POST /payment-methods/search | `FEAT_007` @gec_007_01<br>Ricerca con importo fuori intervallo solo per il metodo PAYPAL-test | `ricerca_metodi_importo_1200` | STATUS 200, PM_PRESENT+PAYPAL_DISABLED_ONLY, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, PM_STATES(table), CART_FIRST, ALPHA | Equivalente, con note (D5) |
| 9 | `getPaymentMethodsTotalAmount.feature:7`<br>Search payment request using an amount out of bound for both test payment methods | V1 POST /payment-methods/search | `FEAT_007` @gec_007_02<br>Ricerca con importo fuori intervallo per entrambi i metodi di pagamento di test | `ricerca_metodi_importo_200` | STATUS 200, PM_PRESENT+BOTH_DISABLED<br>→ STATUS 200, PM_PRESENT, PM_STATES(table) | Equivalente, con note (D5) |
| 10 | `getPaymentMethodsTotalAmount.feature:38`<br>Search payment request using an incorrect amount | V1 POST /payment-methods/search | `FEAT_007` @gec_007_03<br>Ricerca con importo negativo per entrambi i metodi di pagamento di test | `ricerca_metodi_importo_negativo` | STATUS 200, PM_PRESENT+BOTH_DISABLED, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, PM_STATES(table), CART_FIRST, ALPHA | Equivalente, con note (D5) |
| 11 | `getPaymentMethodsTotalAmount.feature:73`<br>Search payment request using an amount in range for both test payment methods | V1 POST /payment-methods/search | `FEAT_007` @gec_007_04<br>Ricerca con importo in intervallo per entrambi i metodi di pagamento di test | `ricerca_metodi_importo_5` | STATUS 200, PM_PRESENT+BOTH_ENABLED, CART_FIRST+ALPHA<br>→ STATUS 200, PM_PRESENT, PM_STATES(table), CART_FIRST, ALPHA | Equivalente, con note (D5) |

## 4. Differenze e note

### A livello di scenario

**D1 – Scenario non portato.** `getFeesMulti.feature:333` ("Multiple ciBundles and
multiple paymentNoticeItems") è un duplicato di `getFeesMulti.feature:241`: stesso
titolo, stesso payload, stessi valori attesi (cambia solo l'indentazione). Non è
stato portato. Da decidere: portarlo comunque o mantenere l'omissione documentata
qui.

**D2 – Il port asserisce ciò che l'originale non verifica (4 scenari).** Nell'originale,
per "No ciBundles present" e "… one paymentNoticeItem has EC code not
corresponding" (V2 e V2 per PSP) le tabelle di `idsCiBundle` e di
`the sum of the fees is correct and the EC codes are:` sono **vuote**: gli step
iterano su zero righe e non verificano nulla. Il port asserisce che `idsCiBundle`
sia assente/vuoto e che `fees` sia vuoto. Scenari coinvolti: `FEAT_003` 03/04 e
`FEAT_004` 04/05. Se il servizio restituisse legittimamente dei valori, questi
scenari fallirebbero mentre l'originale passava.

### A livello di asserzione (valgono per molte righe)

**D3 – I controlli sulle liste V2 sono più stretti.**
(a) L'originale confronta solo i primi *N* elementi di `idsCiBundle` e della lista
EC di ogni riga (*N* = colonne della tabella); il port confronta l'intera lista.
(b) Il controllo della somma delle commissioni nel port è su tutti i bundle
restituiti, nell'originale sui primi *N*. (c) Il confronto della somma usa una
tolleranza di 1e-6 nel port, uguaglianza stretta nell'originale. (d) L'unico step
originale `the sum of the fees is correct and the EC codes are:` è stato diviso in
due step (`FEE_SUM`, `EC_CODES`).

**D4 – Il controllo `onUs` in V1 richiede il numero esatto di righe.** In V1
l'originale itera solo sulle righe attese; eventuali bundle in più nella risposta
sono ignorati. Il port
(``i valori del campo `onUs` …, dopo l'ordinamento previsto per l'API "V1"``)
asserisce `len(risposta) == len(tabella)`. (Lo step `onUs` per la V2 è equivalente
all'originale.)

**D5 – Controlli sui metodi di pagamento.**
(a) Per "entrambi disabilitati" l'originale controlla solo `disabledReason`; il
port controlla anche `status = DISABLED` (`FEAT_007_02`, `FEAT_007_03`).
(b) `CART_FIRST`: l'originale controlla solo che `paymentMethods[0].group` sia
`CP`; il port richiede in più che `CARDS-test` sia tra gli id restituiti.
(c) `ALPHA`: l'originale usa `localeCompare` di JS; il port usa una chiave di
ordinamento casefold senza distinzione degli accenti.

### Titoli, tag, struttura

**D6 – Tag.** Gli scenari di `FEAT_003` hanno i tag `@GEC_004_01…08` (e la feature
`@GEC_004`), in collisione con quelli di `FEAT_004`. Anche la forma dei tag è
mista (`@GEC_004…` contro `@gec_001…`) e `FEAT_003/004` iniziano con una riga di
commento `# qa-hub:` prima di `# language: it`.

**D7 – I titoli non sono traduzioni 1:1.** I titoli italiani sono stati riscritti
anziché tradotti; due titoli originali fuorvianti non sono stati riportati:
`getFeesMulti.feature:479` si intitola "…pspname and onUsFirst **true**" ma invia
`onUsFirst=false` (stesso titolo di :510); "Multiple ciBundles and multiple
paymentNoticeItems" compare due volte (D1). `FEAT_004` si intitola "…per più
avvisi di pagamento", mentre la feature originale è "GetFeesMulti – … using V2
APIs". Il numero reale di avvisi per payload è nella sezione 6.

**D8 – Schemi dello scenario.** `FEAT_005_01` raggruppa i 4 scenari di ordinamento
e `FEAT_006_06` i 2 scenari "incorrect value" in Scenario Outline.

### Infrastruttura (non visibile nella tabella degli scenari)

| Area | Originale | Port |
|---|---|---|
| Configurazione | `.env.<env>` | `dev.yaml` / `uat.yaml` + segreti |
| Caricamento dati di test | `Background` per scenario (`data.json`; bundle Poste solo in `getFees`) | uguale, per scenario (bundle Poste solo in `FEAT_002`) |
| Teardown bundle / metodi di pagamento: esito | `assert 200` (fa fallire l'esecuzione; il primo fallimento salta le cancellazioni successive) | solo warning nel log |
| Bundle cancellati | `validBundles` è riassegnato a ogni scenario: a fine run contiene solo i bundle di `data.json` dell'ultimo scenario (più i Poste solo se quello scenario li ha aggiunti). Con l'ordine alfabetico di Cucumber i bundle Poste di `getFees` risultano probabilmente mai cancellati (inferenza dal codice, da verificare con un run) | ogni upload (`data.json` e Poste) è tracciato, deduplicato e cancellato con un'unica `POST /configuration/bundles/delete` |
| Frequenza del caricamento di `data.json` | Caricato a ogni scenario perché sta nel `Background` (effetto del funzionamento di Cucumber, non una scelta esplicita) | Caricato a ogni scenario (lo step `Dato che i sistemi sono operativi` esegue l'upload, `E la configurazione dei dati di test è caricata` è un no-op idempotente). Nei lanci locali: 3 POST per scenario, circa 0,25 s su uno scenario da circa 0,3 s. I metodi di pagamento sono per scenario perché ogni scenario ne carica una configurazione diversa |
| Touchpoint e payment types (`data.json`) | caricati, mai cancellati | caricati, mai cancellati. **Scelta voluta**: sono dati di configurazione potenzialmente condivisi con i dati di collaudo dell'ambiente, quindi non si cancellano |
| Metodi di pagamento: cancellazione | cancella solo `CARDS-test` e `PAYPAL-test` (nomi fissi nel codice) | cancella solo gli id dei metodi caricati con successo dal test (in pratica `CARDS-test` e `PAYPAL-test`). Gli altri metodi non si toccano: **scelta voluta** |
| Tabella issuer (Azure): scrittura | cancella le partizioni `300000`, `309500`, `340000` e inserisce i 3 record di test; `setup` non atteso (`await` mancante) | stesse operazioni sugli stessi 3 record, eseguite solo se `gec.azure_connection_string` è valorizzata (altrimenti il setup è saltato senza errori) |
| Tabella issuer (Azure): ripristino | nessuno: le righe preesistenti delle 3 partizioni vanno perse | snapshot iniziale e restore a fine run (rimozione dei record di test e ricreazione dello snapshot): **comportamento nuovo**; se il run è interrotto o il restore fallisce, le righe preesistenti restano cancellate |
| Timeout | nessun timeout HTTP; timeout dello step 30 s | timeout HTTP 5 s |
| Header `X-CANARY` (variabile `canary`) | supportato | non supportato |
| Canale Poste di default | nessuno | fallback a `65434098438_01` se vuoto |
| Id dei metodi di pagamento di test | `PAYPAL_PAYMENT_METHOD_TEST_NAME` / `CP_PAYMENT_METHOD_TEST_NAME` | `global_configuration.payment_method_*` |

## 5. Dizionario delle asserzioni (step originale → step del port)

| Codice | Step originale | Step del port |
|---|---|---|
| `STATUS n` | `check statusCode is n` | `il sistema risponde con codice di stato n` |
| `BODY_EQUALS` | `check response body is` | `il corpo della risposta corrisponde al payload "<nome>_response"` |
| `ONE_PER_PSP` | `the body response has one bundle for each psp` | `il sistema risponde con un solo bundle per ciascun PSP` |
| `ONUS_ORDER` | `…ordering for the bundleOptions.onUs field for the "V1"/"V2" API is:` | V1: ``i valori del campo `onUs` …, dopo l'ordinamento previsto per l'API "V1"``; V2: `i valori del campo "onUs" … nell'ordine restituito` |
| `IDS_CI_BUNDLE` | `…bundleOptions.idsCiBundle field is:` | `i valori del campo "idsCiBundle" …` (caso vuoto: `le opzioni bundle non riportano valori per il campo "idsCiBundle"`, D2) |
| `FEE_SUM+EC_CODES` | `the sum of the fees is correct and the EC codes are:` | `per ogni opzione la commissione massima meno quella effettiva del cittadino è la somma…` + `i codici EC delle commissioni … corrispondono a` (caso vuoto: `le commissioni delle opzioni bundle non riportano codici EC`, D2) |
| `BUNDLE_ID_ORDER` | `…bundleOptions.bundleId field is:` | `i valori del campo "idBundle" delle prime opzioni bundle …` |
| `POSTE_PRESENT/ABSENT` | `the body response contain / does not contain the Poste bundles` | `nella risposta è / non è riportato il bundle delle Poste Italiane` |
| `PM_PRESENT` | `…contains the added test payment methods` | `la risposta contiene i metodi di pagamento di test configurati` |
| `PM_ABSENT` | `…does not contain the added test payment methods` | `la risposta non contiene i metodi di pagamento di test configurati` |
| `PM_STATES(table)` | tre step dedicati (entrambi disabilitati / entrambi abilitati / solo PAYPAL-test disabilitato) | `i metodi di pagamento di test hanno i seguenti stati` (tabella `metodo \| stato \| motivo`) |
| `CART_FIRST`, `ALPHA` | `the the cart is first and others in alphabetic order` | `il metodo "cart" è il primo della risposta` + `i metodi diversi da "cart" sono in ordine alfabetico` |

## 6. Payload V2: numero di avvisi di pagamento

Rilevante per il significato di "multi" in `FEAT_003/004/005`. Solo 4 dei 9
scenari di `FEAT_004` (e 4 degli 8 di `FEAT_003`) inviano più di un
`paymentNotice`; ogni `transferList` contiene un solo trasferimento. La
situazione è ereditata dai payload originali.

| Chiave payload nel port | Avvisi | Enti creditori primari | Trasferimenti per avviso |
|---|---|---|---|
| `commissioni_v2_psp_superiore` | 1 | 77777777777 | 1 |
| `commissioni_v2_psp_inferiore` | 1 | 77777777777 | 1 |
| `commissioni_v2_psp_senza_ci_bundle` | 2 | 77777777777, 77777777778 | 1, 1 |
| `commissioni_v2_psp_ec_non_corrispondente` | 2 | 77777777777, 77777777778 | 1, 1 |
| `commissioni_v2_psp_un_avviso` | 1 | 88888888888 | 1 |
| `commissioni_v2_psp_piu_avvisi` | 2 | 77777777777, 88888888888 | 1, 1 |
| `commissioni_v2_psp_prodotto_cartesiano` | 2 | 77777777777, 88888888888 | 1, 1 |
| `commissioni_v2_psp_un_solo_bundle` | 1 | 77777777777 | 1 |
| `commissioni_v2_superiore` | 1 | 77777777777 | 1 |
| `commissioni_v2_superiore_un_psp` | 1 | 77777777777 | 1 |
| `commissioni_v2_inferiore` | 1 | 77777777777 | 1 |
| `commissioni_v2_senza_ci_bundle` | 2 | 77777777777, 77777777778 | 1, 1 |
| `commissioni_v2_ec_non_corrispondente` | 2 | 77777777777, 77777777778 | 1, 1 |
| `commissioni_v2_un_avviso` | 1 | 88888888888 | 1 |
| `commissioni_v2_piu_avvisi` | 2 | 77777777777, 88888888888 | 1, 1 |
| `commissioni_v2_prodotto_cartesiano` | 2 | 77777777777, 88888888888 | 1, 1 |
| `commissioni_v2_un_bundle_per_psp` | 1 | 77777777777 | 1 |
| `commissioni_v2_ordinamento` | 1 | 77777777777 | 1 |

## 7. Domande aperte per il team di prodotto

1. **D1** – Lo scenario duplicato (`getFeesMulti.feature:333`) è intenzionale? Va eliminato o mantenuto?
2. **D2** – Cosa deve restituire il servizio nei casi "No ciBundles" ed "EC code not corresponding" (`idsCiBundle` vuoto o assente, `fees` vuoto)? L'originale non verificava nulla.
3. **D3/D4** – I controlli sulle liste devono richiedere una corrispondenza esatta (lista intera, numero esatto di bundle) oppure "almeno questi primi N"?
4. **D5** – Per "entrambi disabilitati" va richiesto anche `status = DISABLED`? La presenza di `CARDS-test` deve far parte di `CART_FIRST`?
5. **Carrello multi ente** – Gli scenari V2 devono coprire il carrello con più avvisi e più enti creditori? Oggi la maggior parte invia un solo avviso con un solo trasferimento.
6. **Infrastruttura** – Un teardown fallito (`assert 200`) deve far fallire l'esecuzione? L'header `X-CANARY` serve ancora?
7. **Titoli** – Nomi preferiti per gli scenari "… single PSP 2/3" (differiscono per bollo digitale su uno/entrambi i trasferimenti) e per i titoli fuorvianti di D7.
8. **Pulizia dei dati** – Conferma che touchpoint, payment types e metodi di pagamento diversi da `CARDS-test`/`PAYPAL-test` non vanno cancellati perché potenzialmente condivisi con i dati di collaudo? Nell'originale i bundle Poste di `getFees` non sembrano mai cancellati: è noto?
9. **Tabella issuer** – La scrittura sulla tabella issuer (cancellazione delle 3 partizioni e inserimento dei record di test) è accettabile su DEV/UAT condivisi? È accettabile il restore dello snapshot, con il rischio di perdere le righe preesistenti se il run è interrotto? Il setup deve essere obbligatorio (fallire se manca la connection string) invece che saltato?
10. **Frequenza del caricamento dati** – Il caricamento di `data.json` a ogni scenario è voluto o è solo un effetto del `Background`? Nessuno scenario modifica quei dati (sono tutte letture): sarebbe accettabile caricarli una volta per run, per feature o al primo scenario che li usa? Un `add` ripetuto ha effetti collaterali lato servizio (cache, indici)? I metodi di pagamento restano per scenario, perché ogni scenario ne cambia la configurazione.
