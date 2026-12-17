# language: it
@integration
@odp_004_Pagamento_saldo_residuo
Funzionalità: Gestione del pagamento del saldo residuo

  Contesto:
    Dato che la PD contiene una DOWNPAYMENT
    E la rata acconto risulta pagata
    E l'EC mantiene la responsabilità della pagabilità del saldo

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_004_01
  @positive
  Scenario: Pagamento del saldo residuo con saldo pagabile
    Dato che la rata saldo è valorizzata, in stato pagabile e di importo maggiore di 1 cent
    Quando il Touchpoint richiede a pagoPA le opzioni associate all'avviso "__TODO_D001__"
    Allora la risposta di ricerca riporta la rata acconto in stato pagato
    E la risposta di ricerca riporta la rata saldo con importo e stato pagabile
    Quando il Touchpoint richiede a pagoPA l'attivazione della rata saldo
    Allora il Touchpoint riceve una risposta positiva di attivazione con i dati dell'avviso
    E il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_004_02
  @positive
  Scenario: Pagamento del saldo residuo con saldo di 0,01 €
    Dato che la rata saldo è valorizzata e in stato pagabile
    E l'acconto pagato è pari al totale dell'opzione meno 0,01 €
    Quando il Touchpoint richiede a pagoPA le opzioni associate all'avviso "__TODO_D001__"
    Allora la risposta di ricerca riporta la rata saldo con importo di 1 eurocent e stato pagabile
    Quando il Touchpoint richiede a pagoPA l'attivazione della rata saldo
    Allora il Touchpoint riceve una risposta positiva di attivazione
    E il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_004_03
  @positive
  Scenario: Pagamento del saldo residuo derivante da acconto di 0,01 €
    Dato che la rata saldo è valorizzata e in stato pagabile
    E l'opzione ha minAmount pari a 1 eurocent
    E l'acconto pagato è di 0,01 €
    Quando il Touchpoint richiede a pagoPA le opzioni associate all'avviso "__TODO_D001__"
    Allora la risposta di ricerca riporta la rata saldo con importo pari al totale dell'opzione meno 0,01 €
    Quando il Touchpoint richiede a pagoPA l'attivazione della rata saldo
    Allora il Touchpoint riceve una risposta positiva di attivazione
    E il Touchpoint ha ricevuto i dati per procedere al pagamento del saldo

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_004_04
  @negative
  Scenario: Tentativo di attivare un saldo non pagabile
    Dato che la rata saldo non è in stato pagabile
    Quando il Touchpoint richiede a pagoPA l'attivazione della rata saldo dell'avviso "__TODO_D001__"
    Allora il Touchpoint non riceve una risposta di attivazione riuscita

  # Dati irrisolti: D-001; scenario non pronto all'esecuzione
  @skip
  @odp_004_05
  @negative
  Scenario: Tentativo di attivare un saldo scaduto e non pagabile
    Dato che la rata saldo è scaduta e non pagabile
    Quando il Touchpoint richiede a pagoPA l'attivazione della rata saldo dell'avviso "__TODO_D001__"
    Allora il Touchpoint non riceve una risposta di attivazione riuscita
    E il Touchpoint riceve da pagoPA l'errore "PAA_PAGAMENTO_SCADUTO"
