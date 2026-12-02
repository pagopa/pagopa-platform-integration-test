#0123456789
# language: it
@fdrhybrid_001_Pubblicazione_FDR3_Recupero_FDR1
Funzionalità: Pubblicazione di un flusso con la modalità nuova e recupero con la modalità legacy

  Contesto:
    Dato che il PSP e l'EC sono censiti e abilitati ad operare con le modalità nuova e legacy
    E che le credenziali del PSP e dell'EC sono valide per le rispettive modalità
    E che la coppia PSP-EC è gestita dal sistema dei flussi di rendicontazione
    E che i servizi di rendicontazione e di conversione sono operativi
    E che l'identificativo del flusso non è mai stato usato ed è valido per entrambe le modalità

  @fdrhybrid_001_01 @positive
  Schema dello scenario: Il PSP pubblica un flusso con la modalità nuova e l'EC lo recupera con la modalità legacy
    Dato che il flusso contiene <numero_pagamenti> pagamenti con importi <importi>, esiti <esiti> e indici di trasferimento <indici_trasferimento>

    # Phase 1: publication with the new mode
    Quando il PSP crea il flusso con la modalità nuova, aggiunge i pagamenti e lo pubblica
    Allora la piattaforma conferma la pubblicazione con i seguenti valori:
      | attributo        | valore atteso                                |
      | stato            | pubblicato                                   |
      | revisione        | 1                                            |
      | numero pagamenti | <numero_pagamenti>                           |
      | importo totale   | uguale alla somma degli importi dichiarati   |

    # Phase 2: retrieval with the legacy mode
    Quando l'EC consulta con la modalità legacy l'elenco dei flussi del PSP e richiede il flusso individuato
    Allora l'EC riceve il flusso entro il tempo massimo previsto dalla conferma con i seguenti valori:
      | attributo             | valore atteso                                                  |
      | presenza in elenco    | entro il tempo massimo previsto dalla conferma                 |
      | identificativo        | uguale a quello pubblicato                                     |
      | data e ora            | uguale a quelle pubblicate                                     |
      | giorno di regolamento | uguale a quello pubblicato, senza spostamento di giorno        |
      | documento             | valido rispetto allo schema della modalità legacy              |
      | numero pagamenti      | <numero_pagamenti>                                             |
      | importo totale        | uguale a quello pubblicato e a quello ricostruito dai pagamenti |

    # Phase 3: payment-by-payment verification
    Quando l'EC ottiene i pagamenti ricevuti dal flusso
    Allora i pagamenti ricevuti sono tutti e soli quelli pubblicati, senza mancanti né duplicati, e per ogni pagamento importo, esito, indice di trasferimento e giorno dell'esito sono uguali a quelli pubblicati

    Esempi:
      | numero_pagamenti | importi                           | esiti                                                                                          | indici_trasferimento |
      | 3                | 100.00, 100.00, 100.00            | eseguito, eseguito, eseguito                                                                   | 1, 1, 1              |
      | 4                | 100.00, 100.00, 100.00, 100.00    | eseguito, eseguito in stand-in, eseguito in stand-in in assenza di RPT, eseguito in assenza di RPT | 1, 1, 1, 1           |
      | 3                | 100.00, 100.00, 100.00            | eseguito, eseguito, eseguito                                                                   | 1, 3, 5              |
      | 1                | 100.00                            | eseguito                                                                                       | 1                    |
      | 5                | 100.00, 100.00, 100.00, 100.00, 100.00 | eseguito, eseguito, eseguito, eseguito, eseguito                                          | 1, 1, 1, 1, 1        |
      | 4                | 0.01, 10.00, 1234.56, 999999.99   | eseguito, eseguito, eseguito, eseguito                                                         | 1, 1, 1, 1           |
