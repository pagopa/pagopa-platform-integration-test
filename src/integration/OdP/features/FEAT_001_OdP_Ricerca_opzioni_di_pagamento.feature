# language: it

@integration
@odp_001_Ricerca_opzioni_di_pagamento
Funzionalità: Ricerca e verifica delle opzioni di pagamento

  Contesto:
    Dato che il Touchpoint dispone del codice fiscale dell'Ente Creditore e del Numero Avviso

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_01
  @positive
  Scenario: Ricerca delle opzioni di una DOWNPAYMENT con acconto pagabile e saldo non pagabile
    Dato che la Posizione Debitoria è configurata con una DOWNPAYMENT composta da una rata acconto e una rata saldo
    E l'acconto non è stato pagato ed è pagabile
    E il saldo non è pagabile
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora il Touchpoint riceve la struttura della Posizione Debitoria con la DOWNPAYMENT
    E la DOWNPAYMENT contiene esattamente una rata di tipo DOWNPAYMENT e una rata di tipo BALANCE
    E la risposta contiene l'importo totale dell'opzione, minAmount, maxAmount e i costi di gestione dell'acconto
    E la rata acconto risulta pagabile
    E la rata saldo risulta non pagabile
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_02
  @positive
  Scenario: Ricerca delle opzioni quando il pagatore è diverso dal debitore
    Dato che il pagatore è diverso dal debitore della Posizione Debitoria
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la risposta di ricerca non contiene l'opzione DOWNPAYMENT
    E il Touchpoint dispone della risposta di ricerca

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_03
  @positive
  Scenario: Ricerca delle opzioni di una DOWNPAYMENT con acconto scaduto e non pagato
    Dato che la Posizione Debitoria prevede una DOWNPAYMENT composta da una rata acconto e una rata saldo
    E l'acconto è scaduto e non è stato pagato
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la rata acconto risulta scaduta
    E la rata saldo risulta non pagabile
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_04
  @positive
  Scenario: Ricerca delle opzioni dopo il pagamento di un'alternativa mutuamente esclusiva
    Dato che la Posizione Debitoria prevede opzioni mutuamente esclusive
    E una delle alternative è stata pagata
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora il Touchpoint riceve gli stati aggiornati delle opzioni
    E le alternative rese non pagabili sono riportate in stato non pagabile
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_05
  @positive
  Scenario: Ricerca delle opzioni di una Posizione Debitoria con solo SINGLE
    Dato che la Posizione Debitoria prevede una sola opzione SINGLE con una rata
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la risposta contiene soltanto l'opzione SINGLE e la relativa rata
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_06
  @positive
  Scenario: Ricerca delle opzioni di una Posizione Debitoria con solo INSTALLMENTS
    Dato che la Posizione Debitoria prevede soltanto un piano INSTALLMENTS con le relative rate
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la risposta contiene il piano INSTALLMENTS
    E la risposta contiene tutte le rate previste dalla configurazione
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_07
  @positive
  Scenario: Ricerca delle opzioni di una Posizione Debitoria con SINGLE e INSTALLMENTS
    Dato che la Posizione Debitoria prevede un'opzione SINGLE e un piano INSTALLMENTS
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la risposta contiene sia l'opzione SINGLE sia il piano INSTALLMENTS
    E la risposta contiene le rate relative a ciascuna opzione
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_08
  @positive
  Scenario: Ricerca delle opzioni di una Posizione Debitoria con più SINGLE con scadenze differenti
    Dato che la Posizione Debitoria prevede più opzioni SINGLE con scadenze differenti
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora la risposta contiene tutte le opzioni SINGLE
    E ciascuna opzione SINGLE conserva la propria scadenza
    E il Touchpoint dispone della risposta di ricerca con opzioni, rate e stati

  # Dati irrisolti: D-001, D-003; scenario non pronto all'esecuzione
  @skip
  @odp_001_09
  @negative
  Scenario: Ricerca delle opzioni per una Posizione Debitoria non trovata
    Dato che il Numero Avviso non corrisponde ad alcuna Posizione Debitoria
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D003__"
    Allora il Touchpoint riceve l'errore di avviso o Posizione Debitoria inesistente
    E il Touchpoint non riceve una risposta di ricerca riuscita
    E il Touchpoint non riceve alcun elenco valido di opzioni

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_10
  @negative
  Scenario: Ricerca delle opzioni con errore tecnico dell'Ente Creditore
    Dato che l'Ente Creditore restituisce un errore tecnico alla ricerca delle opzioni di pagamento
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora il Touchpoint riceve da pagoPA l'errore 500 Internal Server Error con codice "ODP-103", nome "PAA_SYSTEM_ERROR" e descrizione "Errore generico"

  # Dati irrisolti: D-001, D-002; scenario non pronto all'esecuzione
  @skip
  @odp_001_11
  @negative
  Scenario: Ricerca delle opzioni con risposta non conforme dell'Ente Creditore
    Dato che l'Ente Creditore restituisce una risposta non conforme alla ricerca delle opzioni di pagamento
    Quando il Touchpoint cerca le opzioni di pagamento con codice fiscale dell'Ente Creditore "__TODO_D001__" e Numero Avviso "__TODO_D002__"
    Allora il Touchpoint riceve da pagoPA l'errore "ODP_INVALID_CI_RESPONSE"
