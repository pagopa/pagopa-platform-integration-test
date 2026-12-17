# language: it
@integration
@odp_003_Attivazione_pagamento
Funzionalità: Attivazione del pagamento di una rata

  Contesto:
    Dato che il Touchpoint ha individuato la rata da pagare
    E la rata appartiene a un'opzione di pagamento

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_003_01
  @positive
  Scenario: Attivazione del pagamento di una rata acconto valorizzata e pagabile
    Dato che la valorizzazione della rata acconto è stata completata
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto "__TODO_D001__"
    Allora il Touchpoint riceve una risposta positiva di attivazione
    E la risposta contiene i dati dell'avviso da pagare
    E il Touchpoint ha ricevuto i dati necessari per procedere al pagamento

  # Dati irrisolti: D-002; scenario non pronto all'esecuzione
  @skip
  @odp_003_02
  @positive
  Scenario: Attivazione del pagamento di una rata SINGLE pagabile senza valorizzazione dell'acconto
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata SINGLE "__TODO_D002__", senza valorizzazione dell'acconto
    Allora il Touchpoint riceve una risposta positiva di attivazione
    E la risposta contiene i dati dell'avviso da pagare
    E l'attivazione avviene senza una richiesta di valorizzazione dell'acconto
    E il Touchpoint ha ricevuto i dati necessari per procedere al pagamento

  # Dati irrisolti: D-003; scenario non pronto all'esecuzione
  @skip
  @odp_003_03
  @positive
  Scenario: Attivazione del pagamento di una rata INSTALLMENTS pagabile
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata INSTALLMENTS "__TODO_D003__"
    Allora il Touchpoint riceve una risposta positiva di attivazione
    E la risposta contiene i dati dell'avviso da pagare
    E il Touchpoint ha ricevuto i dati necessari per procedere al pagamento

  # Dati irrisolti: D-004; scenario non pronto all'esecuzione
  @skip
  @odp_003_04
  @negative
  Scenario: Attivazione del pagamento di una rata acconto scaduta
    Dato che la valorizzazione della rata acconto è stata completata
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto scaduta "__TODO_D004__"
    Allora il Touchpoint riceve l'errore "PAA_PAGAMENTO_SCADUTO"
    E il Touchpoint non riceve una risposta di attivazione riuscita

  # Dati irrisolti: D-005; scenario non pronto all'esecuzione
  @skip
  @odp_003_05
  @negative
  Scenario: Attivazione del pagamento di una rata acconto in stato non pagabile
    Dato che la valorizzazione della rata acconto è stata completata
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto "__TODO_D005__" in stato non pagabile
    Allora il Touchpoint non riceve una risposta di attivazione riuscita

  # Dati irrisolti: D-006; scenario non pronto all'esecuzione
  @skip
  @odp_003_06
  @negative
  Scenario: Attivazione del pagamento di una rata acconto di un'opzione resa non pagabile da un'alternativa
    Dato che la valorizzazione della rata acconto è stata completata
    Quando il Touchpoint richiede a pagoPA l'attivazione del pagamento della rata acconto "__TODO_D006__" di un'opzione resa non pagabile dal pagamento di un'alternativa
    Allora il Touchpoint non riceve una risposta di attivazione riuscita
