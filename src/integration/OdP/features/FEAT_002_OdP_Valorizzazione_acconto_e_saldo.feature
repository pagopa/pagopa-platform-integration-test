# language: it

@integration
@odp_002_Valorizzazione_acconto_saldo
Funzionalità: Valorizzazione dell'opzione Acconto e Saldo

  # Dati irrisolti: D-002, D-003, D-004 (riga 1); D-003 (riga 2); scenario non pronto all'esecuzione
  @skip
  @odp_002_01
  @positive
  Schema dello scenario: Valorizzazione dell'acconto con importo ammesso
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E la rata acconto ammette un importo minimo di 1 eurocent e un importo massimo di [totale -1] eurocent
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto
    Allora pagoPA restituisce al Touchpoint l'opzione di pagamento valorizzata
    E l'importo di acconto restituito è uguale all'importo scelto
    E il saldo restituito è pari al totale dell'opzione meno l'acconto
    E la DOWNPAYMENT risulta valorizzata con gli importi di acconto e di saldo residuo

    
  # Dato irrisolto: D-003; scenario non pronto all'esecuzione
  @skip
  @odp_002_02
  @positive
  Scenario: Valorizzazione dell'acconto con importo pari al massimo ammesso
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E la rata acconto ammette un importo massimo di [totale-1] eurocent, pari al totale dell'opzione meno 1 eurocent
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto
    Allora pagoPA restituisce al Touchpoint l'opzione di pagamento valorizzata
    E l'importo di acconto restituito è uguale all'importo scelto
    E il saldo restituito è pari al totale dell'opzione meno l'acconto
    E il saldo restituito è di 1 eurocent
    E la DOWNPAYMENT risulta valorizzata con gli importi di acconto e di saldo residuo

  # Dati irrisolti: D-002, D-004; scenario non pronto all'esecuzione
  @skip
  @odp_002_03
  @negative
  Scenario: Importo di acconto inferiore al minimo ammesso
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E la rata acconto ammette un importo minimo di 1 eurocent
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con una cifra inferiore all'importo minimo ammesso
    Allora pagoPA inoltra al Touchpoint l'errore HTTP 422
    E la valorizzazione della rata acconto non si completa

  # Dati irrisolti: D-003, D-004; scenario non pronto all'esecuzione
  @skip
  @odp_002_04
  @negative
  Scenario: Importo di acconto superiore al massimo ammesso
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E la rata acconto ammette un importo massimo di [totale-1] eurocent
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con una cifra superiore all'importo massimo ammesso
    Allora pagoPA inoltra al Touchpoint l'errore HTTP 422

  @skip
  @odp_002_05
  @negative
  Scenario: Valorizzazione richiesta per una PD inesistente
    Dato che la PD indicata non esiste
    E il Touchpoint dispone dell'importo scelto
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto
    Allora pagoPA inoltra al Touchpoint l'errore HTTP 404

  @skip
  @odp_002_06
  @negative
  Scenario: Valorizzazione richiesta con pagatore diverso dal debitore
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore è diverso dal debitore
    E il Touchpoint dispone dell'importo scelto
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto
    Allora pagoPA inoltra al Touchpoint l'errore HTTP 403

  @skip
  @odp_002_07
  @negative
  Scenario: Valorizzazione richiesta con un NAV non associato all'acconto
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E il NAV indicato nella richiesta non è associato all'acconto
    E il Touchpoint dispone dell'importo scelto
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto
    Allora pagoPA inoltra al Touchpoint l'errore HTTP 422

  @skip
  @odp_002_08
  @negative
  Scenario: Valorizzazione richiesta mentre è in corso una valorizzazione concorrente
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E il Touchpoint dispone dell'importo scelto
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto mentre è in corso un'altra valorizzazione concorrente della stessa rata
    Allora pagoPA restituisce al Touchpoint l'errore "ODP_DOWNPAYMENT_IN_CORSO"
    E pagoPA non esegue una seconda valorizzazione riuscita

  @skip
  @odp_002_09
  @negative
  Schema dello scenario: Valorizzazione richiesta con un token non valido
    Dato che la PD e la DOWNPAYMENT con acconto e saldo esistono
    E l'opzione e la rata acconto sono valorizzabili
    E il pagatore coincide con il debitore
    E il Touchpoint dispone dell'importo scelto
    Quando il Touchpoint richiede a pagoPA la valorizzazione della rata acconto con l'importo scelto utilizzando un token <condizione del token>
    Allora pagoPA restituisce al Touchpoint l'errore "<codice errore>"

    Esempi:
      | condizione del token    | codice errore              |
      | scaduto                 | ODP_TOKEN_SCADUTO          |
      | privo di autorizzazione | ODP_TOKEN_NON_AUTORIZZATO  |
