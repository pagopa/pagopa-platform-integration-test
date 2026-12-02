#0123456789
# language: it
@fdrhybrid_002_Invio_FDR1_Recupero_FDR3
Funzionalità: Invio di un flusso con la modalità legacy e recupero con la modalità nuova

  Contesto:
    Dato che il PSP e l'EC sono censiti e abilitati rispettivamente a inviare e a ricevere flussi di rendicontazione
    E che il PSP e l'EC dispongono delle credenziali e delle abilitazioni previste per le due modalità
    E che la coppia PSP-EC è gestita dal sistema dei flussi di rendicontazione
    E che le modalità legacy e nuova e la conversione dalla legacy alla nuova sono operative
    E che il PSP e l'EC sono noti anche alla modalità nuova
    E che l'identificativo del flusso non è mai stato usato dal PSP ed è valido per entrambe le modalità

  @fdrhybrid_002_01 @positive
  Schema dello scenario: Il PSP invia un flusso con la modalità legacy e l'EC lo recupera con la modalità nuova
    Dato che il flusso contiene <numero_pagamenti> pagamenti con importi <importi>, esiti <esiti> e indici di trasferimento <indici_trasferimento>

    # Phase 1: submission with the legacy mode
    Quando il PSP invia il flusso con la modalità legacy
    Allora la piattaforma convalida l'invio e conserva il flusso con i seguenti valori:
      | attributo        | valore atteso                 |
      | esito invio      | positivo                      |
      | conservazione    | flusso conservato             |
      | numero pagamenti | <numero_pagamenti>            |

    # Phase 2: retrieval with the new mode
    Quando l'EC consulta con la modalità nuova l'elenco dei flussi pubblicati del PSP e richiede il dettaglio del flusso individuato
    Allora l'EC riceve il dettaglio del flusso entro il tempo massimo previsto dalla conferma dell'invio con i seguenti valori:
      | attributo             | valore atteso                                                      |
      | presenza in elenco    | entro il tempo massimo previsto dalla conferma dell'invio          |
      | revisione             | prevista                                                           |
      | identificativo        | uguale a quello inviato                                            |
      | data e ora            | uguale a quelle inviate                                            |
      | giorno di regolamento | uguale a quello inviato, senza spostamento di giorno               |
      | numero pagamenti      | <numero_pagamenti>                                                 |
      | importo totale        | uguale a quello inviato e a quello ricostruito dai pagamenti recuperati |

    # Phase 3: payment retrieval
    Quando l'EC richiede i pagamenti del flusso
    Allora l'EC ottiene tutti i pagamenti del flusso, senza mancanti, duplicati o aggiunti, e per ogni pagamento importo, esito, indice di trasferimento e giorno dell'esito sono uguali a quelli inviati

    Esempi:
      | numero_pagamenti | importi                                | esiti                                                                                              | indici_trasferimento |
      | 3                | 100.00, 100.00, 100.00                 | eseguito, eseguito, eseguito                                                                       | 1, 1, 1              |
      | 4                | 100.00, 100.00, 100.00, 100.00         | eseguito, eseguito in stand-in, eseguito in stand-in in assenza di RPT, eseguito in assenza di RPT | 1, 1, 1, 1           |
      | 3                | 100.00, 100.00, 100.00                 | eseguito, eseguito, eseguito                                                                       | 1, 3, 5              |
      | 1                | 100.00                                 | eseguito                                                                                           | 1                    |
      | 5                | 100.00, 100.00, 100.00, 100.00, 100.00 | eseguito, eseguito, eseguito, eseguito, eseguito                                                   | 1, 1, 1, 1, 1        |
      | 4                | 0.01, 10.00, 1234.56, 999999.99        | eseguito, eseguito, eseguito, eseguito                                                             | 1, 1, 1, 1           |
