# domande.py - Sezione Articolo 251 (Parte 1 di 3)

domande_251_parte1 = [
    # --- GRUPPI E CATEGORIE ---
    {"domanda": "Secondo l'Art. 1.1, quali sono i tre gruppi principali della Categoria I?", "risposta": "Gruppo N (Vetture di Produzione), Gruppo A (Vetture da Turismo) e Gruppo R (Turismo o Grande Produzione di Serie).", "riferimento": "Art. 251.1.1"},
    {"domanda": "In quale categoria e gruppo rientrano i 'Camion da Corsa'?", "risposta": "Categoria III, Gruppo F.", "riferimento": "Art. 251.1.1"},
    {"domanda": "Le vetture 'Rally5, Rally4, Rally3, Rally2' a quale gruppo appartengono?", "risposta": "Gruppo R (Categoria I).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Cosa identifica il Gruppo CN?", "risposta": "Vetture Sport di Produzione (Categoria II).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Qual è la definizione del Gruppo E-II?", "risposta": "Vetture di Formula Libera da Corsa (Categoria II).", "riferimento": "Art. 251.1.1"},

    # --- CLASSI DI CILINDRATA ---
    {"domanda": "Qual è il limite di cilindrata per la Classe 1?", "risposta": "Fino a 500 cm³ inclusi.", "riferimento": "Art. 251.1.2"},
    {"domanda": "Qual è l'intervallo di cilindrata per la Classe 8?", "risposta": "Oltre 2000 cm³ e fino a 2500 cm³.", "riferimento": "Art. 251.1.2"},
    {"domanda": "Qual è il limite superiore della Classe 11?", "risposta": "4000 cm³.", "riferimento": "Art. 251.1.2"},
    {"domanda": "In che classe rientra una vettura con cilindrata 1550 cm³?", "risposta": "Classe 6 (Oltre 1400 cm³ e fino a 1600 cm³).", "riferimento": "Art. 251.1.2"},
    {"domanda": "Qual è la classe di cilindrata massima prevista e oltre quale valore?", "risposta": "Classe 15, oltre i 6000 cm³.", "riferimento": "Art. 251.1.2"},

    # --- DEFINIZIONI GENERALI (ART. 2.1) ---
    {"domanda": "Cosa si intende per 'Vettura di Grande Produzione di Serie'?", "risposta": "Vettura prodotte in serie in un numero minimo di esemplari identici in un tempo determinato, destinate alla vendita al pubblico.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Qual è la definizione di 'Carrozzeria' secondo l'Art. 2.1.1?", "risposta": "Insieme delle parti esterne lambite dal flusso d'aria, eccetto appendici aerodinamiche mobili e componenti meccanici.", "riferimento": "Art. 251.2.1.1"},
    {"domanda": "Come viene definito il 'Peso Minimo'?", "risposta": "Peso reale della vettura in ordine di marcia (liquidi a livello) senza carburante e senza equipaggio.", "riferimento": "Art. 251.2.1.2"},
    {"domanda": "Cosa sono le 'Appendici Aerodinamiche'?", "risposta": "Elementi la cui funzione è influenzare il flusso d'aria o generare deportanza.", "riferimento": "Art. 251.2.1.10"},
    {"domanda": "Le appendici aerodinamiche mobili sono ammesse di norma?", "risposta": "No, sono vietate se non espressamente autorizzate dal regolamento specifico.", "riferimento": "Art. 251.2.1.10"},

    # --- MOTORE E SOVRALIMENTAZIONE ---
    {"domanda": "Definizione di 'Sovralimentazione':", "risposta": "Aumento del peso della carica aria-carburante nel cilindro rispetto alla pressione atmosferica.", "riferimento": "Art. 251.2.1.7"},
    {"domanda": "Qual è il coefficiente per i motori a pistoni sovralimentati?", "risposta": "1.4 x Cilindrata nominale.", "riferimento": "Art. 251.1.2"},
    {"domanda": "Come si calcola la cilindrata di un motore Wankel?", "risposta": "Volume tra le facce del rotore x 2 x numero rotori.", "riferimento": "Art. 251.2.1.12"},
    {"domanda": "Qual è il coefficiente complessivo per un motore Wankel sovralimentato?", "risposta": "Si moltiplica prima per 2 (rotativo) e poi il risultato per 1.4 (sovralimentazione).", "riferimento": "Art. 251.1.2"},
    {"domanda": "Cosa si intende per 'Scambiatore di calore' (Intercooler)?", "risposta": "Sistema destinato a raffreddare l'aria compressa all'uscita del compressore prima dell'ingresso nel motore.", "riferimento": "Art. 251.2.1.13"},

    # --- ABITACOLO E VOLUMI ---
    {"domanda": "Cosa comprende l'abitacolo?", "risposta": "Spazio interno riservato al pilota e ai passeggeri.", "riferimento": "Art. 251.2.5"},
    {"domanda": "Cosa si intende per 'Vano motore'?", "risposta": "Volume destinato a contenere il motore e i suoi accessori.", "riferimento": "Art. 251.2.5.2"},
    {"domanda": "Cos'è la 'Paratia Antifiamma'?", "risposta": "Elemento che impedisce il passaggio di fiamme o liquidi tra abitacolo e vano motore/serbatoio.", "riferimento": "Art. 251.2.5.4"},
    {"domanda": "Un cruscotto può essere modificato nell'Art. 251?", "risposta": "L'Art. 251 dà solo la definizione; le modifiche sono regolate dagli articoli specifici (es. 252, 253).", "riferimento": "Art. 251.2.5"},

    # --- TELAIO E SOSPENSIONI ---
    {"domanda": "Cos'è lo 'Chassis' (Telaio)?", "risposta": "Struttura portante che collega carrozzeria e meccanica.", "riferimento": "Art. 251.2.4.1"},
    {"domanda": "Definizione di 'Passo' (Wheelbase):", "risposta": "Distanza tra centri ruote anteriori e posteriori sullo stesso lato.", "riferimento": "Art. 251.2.4.3"},
    {"domanda": "Definizione di 'Carreggiata' (Track):", "risposta": "Distanza tra i centri delle superfici di appoggio delle ruote dello stesso asse.", "riferimento": "Art. 251.2.4.4"},
    {"domanda": "Cos'è la 'Sospensione'?", "risposta": "Insieme dei componenti che permettono movimenti relativi tra ruote e telaio.", "riferimento": "Art. 251.2.4.5"},
    {"domanda": "Definizione di 'Sbalzo Anteriore':", "risposta": "Distanza tra l'asse delle ruote anteriori e il punto più avanzato della vettura.", "riferimento": "Art. 251.2.4.6"},
    {"domanda": "Definizione di 'Sbalzo Posteriore':", "risposta": "Distanza tra l'asse delle ruote posteriori e il punto più arretrato della vettura.", "riferimento": "Art. 251.2.4.7"},

    # --- DETTAGLI TECNICI ---
    {"domanda": "Cosa definisce il 'Punto H'?", "risposta": "Centro di articolazione tra il busto e le cosce del manichino/pilota.", "riferimento": "Art. 251.2.1.8"},
    {"domanda": "Cosa si intende per 'Ruota'?", "risposta": "Insieme di cerchio e pneumatico.", "riferimento": "Art. 251.2.1.17"},
    {"domanda": "Definizione di 'Sistema di frenata a doppio circuito':", "risposta": "Comando che agisce su tutte le ruote tramite due circuiti indipendenti.", "riferimento": "Art. 251.2.1.5"},
    {"domanda": "Cos'è un 'Serbatoio di sicurezza'?", "risposta": "Contenitore omologato FIA conforme alle norme FT3-1999 o superiori.", "riferimento": "Art. 251.2.1.9"},
    {"domanda": "Cosa si intende per 'Parte in vista'?", "risposta": "Parte visibile dall'esterno senza smontare alcun pezzo.", "riferimento": "Art. 251.2.1.21"},

    # --- TECNOLOGIE AVANZATE (IDROGENO/ELETTRICO) ---
    {"domanda": "Cos'è la 'Cella di sicurezza' (Idrogeno)?", "risposta": "Struttura ad alta resistenza che contiene abitacolo e stoccaggio idrogeno.", "riferimento": "Art. 251.4.39"},
    {"domanda": "Definizione di 'Scoppio' (Burst):", "risposta": "Separazione improvvisa e violenta dovuta a pressione interna eccessiva.", "riferimento": "Art. 251.4.34"},
    {"domanda": "Cosa sono le 'Tecnologie di rilevamento perdite'?", "risposta": "Dispositivi che rilevano concentrazioni di gas idrogeno sopra una determinata soglia.", "riferimento": "Art. 251.4.36"},
    {"domanda": "Cosa si intende per 'Avvisi di rilevamento'?", "risposta": "Allarmi sonori e visivi attivati dai sensori di gas.", "riferimento": "Art. 251.4.37"},
    {"domanda": "A quale articolo si rimanda per le definizioni dei veicoli elettrici?", "risposta": "Articolo 251-3 dell'Allegato J.", "riferimento": "Art. 251.4.38"},

    # --- MISCELLANEA ---
    {"domanda": "Cosa definisce il Gruppo R-GT?", "risposta": "Vetture GT di Produzione (Categoria II).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Qual è la differenza tra Gruppo N e Gruppo A?", "risposta": "Il Gruppo N è 'Produzione' (modifiche minime), il Gruppo A è 'Turismo' (modifiche ampie).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Un'appendice aerodinamica può essere smontabile?", "risposta": "Sì, ma deve rispettare le definizioni di fissaggio dei regolamenti specifici.", "riferimento": "Art. 251.2.1.10"},
    {"domanda": "Definizione di 'Paraurti':", "risposta": "Parte esterna anteriore e posteriore destinata ad assorbire piccoli urti.", "riferimento": "Art. 251.2.1.3"},
    {"domanda": "Il vano bagagli è parte dell'abitacolo?", "risposta": "No, è un volume separato destinato ai bagagli.", "riferimento": "Art. 251.2.5.3"},
    {"domanda": "Cosa si intende per 'Radiatore'?", "risposta": "Scambiatore di calore liquido/aria.", "riferimento": "Art. 251.2.1.13"},
    {"domanda": "Il 'Passo' può essere diverso tra lato destro e sinistro?", "risposta": "L'Art. 251 definisce la misura; eventuali asimmetrie sono regolate dalle fiches o regolamenti tecnici.", "riferimento": "Art. 251.2.4.3"},
    {"domanda": "Cosa definisce la 'Fiche d'omologazione'?", "risposta": "Documento che descrive le caratteristiche tecniche della vettura approvata dalla FIA.", "riferimento": "Art. 251.2.1.23"},
    {"domanda": "In quale classe rientra un motore da 2600 cm³?", "risposta": "Classe 9 (Oltre 2500 cm³ e fino a 3000 cm³).", "riferimento": "Art. 251.1.2"},
    {"domanda": "Cosa si intende per 'Materiale Fuso'?", "risposta": "Materiale formato tramite colata in uno stampo (usato spesso per i cerchi).", "riferimento": "Art. 251.2.1"}
]

# domande.py - Sezione Articolo 251 (Parte 2 di 3)

domande_251_parte2 = [
    # --- MECCANICA E TRASMISSIONE ---
    {"domanda": "Definizione di 'Scatola del Cambio' secondo l'Art. 2.1.14:", "risposta": "Sistema che permette di variare il rapporto di trasmissione tra il motore e le ruote motrici.", "riferimento": "Art. 251.2.1.14"},
    {"domanda": "Cosa si intende per 'Differenziale'?", "risposta": "Meccanismo che permette alle ruote motrici di uno stesso asse di ruotare a velocità diverse.", "riferimento": "Art. 251.2.1.15"},
    {"domanda": "Cos'è la 'Trasmissione finale'?", "risposta": "L'ultimo stadio di riduzione della velocità prima dei mozzi delle ruote.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Sistema di scarico'?", "risposta": "Insieme di collettori e tubazioni che evacuano i gas di combustione dal motore.", "riferimento": "Art. 251.2.1.16"},
    {"domanda": "Cosa comprende il 'Sistema di Sterzo'?", "risposta": "Volante, colonna, scatola sterzo e braccetti che orientano le ruote anteriori.", "riferimento": "Art. 251.2.1.19"},

    # --- RUOTE E PNEUMATICI ---
    {"domanda": "Cosa si intende per 'Cerchio' (Rim)?", "risposta": "La parte metallica della ruota sulla quale viene montato il pneumatico.", "riferimento": "Art. 251.2.1.17"},
    {"domanda": "Qual è la definizione di 'Pneumatico da bagnato'?", "risposta": "Pneumatico con battistrada scolpito per l'evacuazione dell'acqua in condizioni di pioggia.", "riferimento": "Art. 251.2.1.20"},
    {"domanda": "Cosa si intende per 'Mozzo della ruota'?", "risposta": "Punto di fissaggio della ruota che contiene i cuscinetti di rotazione.", "riferimento": "Art. 251.2.1.18"},
    {"domanda": "Definizione di 'Superficie di appoggio'?", "risposta": "La zona del pneumatico che è a diretto contatto con il suolo durante la marcia.", "riferimento": "Art. 251.2.1.4"},

    # --- TELAIO E STRUTTURA ---
    {"domanda": "Cosa si intende per 'Scocca autoportante' (Monocoque)?", "risposta": "Struttura in cui la carrozzeria e il telaio formano un unico elemento portante.", "riferimento": "Art. 251.2.4.1"},
    {"domanda": "Cos'è un 'Sottotelaio' (Subframe)?", "risposta": "Struttura ausiliaria fissata allo chassis per sostenere il motore o le sospensioni.", "riferimento": "Art. 251.2.4"},
    {"domanda": "Definizione di 'Punto più basso della vettura' per l'altezza da terra:", "risposta": "Il punto della struttura o della carrozzeria più vicino al suolo (escluse le ruote).", "riferimento": "Art. 251.2.4.8"},
    {"domanda": "Qual è la differenza tra Passo e Carreggiata?", "risposta": "Il Passo è longitudinale (tra assi), la Carreggiata è trasversale (tra ruote dello stesso asse).", "riferimento": "Art. 251.2.4.3 / 2.4.4"},

    # --- VOLUMI E INTERNI ---
    {"domanda": "Cosa si intende per 'Volume libero dell'abitacolo'?", "risposta": "Lo spazio d'aria non occupato da sedili, roll-bar o equipaggiamento.", "riferimento": "Art. 251.2.5.1"},
    {"domanda": "Qual è la funzione della 'Paratia antifiamma' posteriore?", "risposta": "Isolare l'abitacolo dal serbatoio del carburante o dal vano bagagli.", "riferimento": "Art. 251.2.5.4"},
    {"domanda": "Un cruscotto originale deve essere conservato?", "risposta": "L'Art. 251 ne dà la definizione, l'obbligo di conservazione dipende dal regolamento di Gruppo (N o A).", "riferimento": "Art. 251.2.5"},

    # --- MOTORI ROTATIVI E CILINDRATA ---
    {"domanda": "Come viene misurato il volume di una camera di un motore Wankel?", "risposta": "Differenza tra volume massimo e minimo della camera di lavoro.", "riferimento": "Art. 251.2.1.12"},
    {"domanda": "Perché si applica il coefficiente 2.0 ai motori rotativi?", "risposta": "Per equiparare il ciclo termico a quello di un motore a pistoni a 4 tempi.", "riferimento": "Art. 251.1.2"},
    {"domanda": "Definizione di 'Cilindrata nominale':", "risposta": "Il volume geometrico totale dei cilindri (o camere) senza applicare coefficienti.", "riferimento": "Art. 251.1.2"},

    # --- SISTEMI DI SICUREZZA E FLUIDI ---
    {"domanda": "Cosa si intende per 'Circuito di lubrificazione'?", "risposta": "Insieme di condotti, pompa e radiatori destinati a lubrificare il motore.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Radiatore olio':", "risposta": "Scambiatore di calore dedicato al raffreddamento del lubrificante.", "riferimento": "Art. 251.2.1.13"},
    {"domanda": "Cos'è il 'Serbatoio di recupero' (Catch tank)?", "risposta": "Contenitore per raccogliere i vapori di olio o liquidi in eccesso per evitare lo sversamento in pista.", "riferimento": "Art. 251.2.1"},

    # --- IDROGENO E NUOVE ENERGIE (DETTAGLI) ---
    {"domanda": "Definizione di 'Liner' nel serbatoio idrogeno:", "risposta": "Strato interno del contenitore a pressione che funge da barriera ai gas.", "riferimento": "Art. 251.4.30"},
    {"domanda": "Cos'è un 'Contenitore a pressione' (Hydrogen Storage)?", "risposta": "Recipiente progettato per contenere idrogeno gassoso ad alta pressione.", "riferimento": "Art. 251.4"},
    {"domanda": "Cosa si intende per 'Sfiato di sicurezza'?", "risposta": "Condotto che permette l'espulsione controllata del gas in caso di sovrappressione.", "riferimento": "Art. 251.4.35"},
    {"domanda": "Definizione di 'Sensore di gas' (Art. 4.36):", "risposta": "Dispositivo che rileva la presenza di idrogeno nell'aria sopra una soglia di sicurezza.", "riferimento": "Art. 251.4.36"},

    # --- CLASSIFICAZIONI SPECIFICHE ---
    {"domanda": "Cos'è una vettura 'World Rally Car' (WRC)?", "risposta": "Vettura di Gruppo A con estensioni specifiche per il campionato mondiale rally.", "riferimento": "Art. 251.1.1"},
    {"domanda": "A quale gruppo appartengono le vetture TCN (Touring Car National)?", "risposta": "Sono varianti regionali delle vetture da turismo.", "riferimento": "Art. 251.1.1"},
    {"domanda": "In che classe rientra una vettura con cilindrata 3200 cm³?", "risposta": "Classe 10 (Oltre 3000 cm³ e fino a 3500 cm³).", "riferimento": "Art. 251.1.2"},
    {"domanda": "Qual è il limite di cilindrata per la Classe 2?", "risposta": "Oltre 500 cm³ e fino a 600 cm³.", "riferimento": "Art. 251.1.2"},

    # --- TERMINOLOGIA E VARIE ---
    {"domanda": "Cosa significa 'Materiale composito'?", "risposta": "Materiale formato da due o più componenti (es. fibra di carbonio e resina).", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Vettura biposto'?", "risposta": "Vettura progettata con sedili e spazio per pilota e passeggero/copilota.", "riferimento": "Art. 251.1.1"},
    {"domanda": "Cosa si intende per 'Appendice mobile'?", "risposta": "Parte aerodinamica che cambia posizione o forma durante il moto.", "riferimento": "Art. 251.2.1.10"},
    {"domanda": "Definizione di 'Sbalzo'?", "risposta": "Parte della vettura che sporge oltre l'asse delle ruote.", "riferimento": "Art. 251.2.4.6 / 2.4.7"},
    {"domanda": "Cosa si intende per 'Carenatura'?", "risposta": "Elemento di carrozzeria destinato a coprire parti meccaniche per ridurre la resistenza all'aria.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Volume del vano bagagli'?", "risposta": "Spazio misurato internamente destinato ai bagagli, separato dal motore.", "riferimento": "Art. 251.2.5.3"},
    {"domanda": "Cosa si intende per 'Altezza totale' della vettura?", "risposta": "Distanza verticale massima tra il suolo e il punto più alto del tetto.", "riferimento": "Art. 251.2.4"},
    {"domanda": "Definizione di 'Pressione atmosferica' per i test?", "risposta": "Pressione dell'aria ambiente (usata come riferimento per la sovralimentazione).", "riferimento": "Art. 251.2.1.7"},
    {"domanda": "Cosa si intende per 'Aria indotta'?", "risposta": "L'aria che entra nel motore per effetto della sola aspirazione naturale.", "riferimento": "Art. 251.2.1.7"},
    {"domanda": "Cos'è un 'Motore a 4 tempi'?", "risposta": "Motore a pistoni che completa il ciclo in 4 corse (aspirazione, compressione, espansione, scarico).", "riferimento": "Art. 251.2.1.11"},
    {"domanda": "Qual è il limite di cilindrata per la Classe 14?", "risposta": "Oltre 5500 cm³ e fino a 6000 cm³.", "riferimento": "Art. 251.1.2"},
    {"domanda": "Cosa si intende per 'Rapporto finale'?", "risposta": "Rapporto di riduzione tra l'uscita del cambio e le ruote motrici.", "riferimento": "Art. 251.2.1.15"},
    {"domanda": "Definizione di 'Albero di trasmissione'?", "risposta": "Componente che trasmette il moto rotatorio dal cambio al differenziale.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Semiasse'?", "risposta": "Albero che trasmette il moto dal differenziale al mozzo della ruota.", "riferimento": "Art. 251.2.1.18"},
    {"domanda": "Cosa si intende per 'Pressione di esercizio' (Idrogeno)?", "risposta": "Pressione nominale alla quale il sistema è progettato per funzionare normalmente.", "riferimento": "Art. 251.4"},
    {"domanda": "Definizione di 'Valvola TPRD'?", "risposta": "Valvola di sicurezza sensibile alla temperatura che rilascia il gas idrogeno in caso di incendio.", "riferimento": "Art. 251.4"},
    {"domanda": "Cosa si intende per 'Gas inerte'?", "risposta": "Gas che non reagisce chimicamente (usato per pressurizzare serbatoi o estintori).", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa definisce il Gruppo GT3?", "risposta": "Coppa Vetture Gran Turismo (Categoria II).", "riferimento": "Art. 251.1.1"},
    {"domanda": "In quale categoria rientrano le vetture di Formula Libera?", "risposta": "Categoria II (Gruppo E-II) o Categoria I (Gruppo E-I).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Cos'è la 'Cilindrata nominale' di un motore a pistoni?", "risposta": "Volume unitario del cilindro x numero di cilindri.", "riferimento": "Art. 251.1.2"}
]

# domande.py - Sezione Articolo 251 (Parte 3 di 3 - Completamento 150 domande)

domande_251_parte3 = [
    # --- MATERIALI E COSTRUZIONE ---
    {"domanda": "Cosa si intende per 'Materiale Ferroso' nelle definizioni tecniche?", "risposta": "Materiale che contiene ferro come componente principale (es. acciaio, ghisa).", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Lega di Alluminio':", "risposta": "Materiale in cui l'alluminio è l'elemento predominante in peso.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Fibra di Carbonio'?", "risposta": "Materiale di rinforzo costituito da fibre composte prevalentemente da atomi di carbonio.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è un 'Sandwich composite'?", "risposta": "Struttura composta da due pelli resistenti separate da un materiale d'anima (core) leggero.", "riferimento": "Art. 251.2.1"},

    # --- SPECIFICHE IDROGENO (AVANZATE) ---
    {"domanda": "Cosa indica il termine 'MAWP' nei sistemi a idrogeno?", "risposta": "Maximum Allowable Working Pressure (Pressione massima di esercizio ammissibile).", "riferimento": "Art. 251.4"},
    {"domanda": "Definizione di 'Zona di stoccaggio idrogeno':", "risposta": "Area della vettura destinata esclusivamente all'alloggiamento dei contenitori di pressione.", "riferimento": "Art. 251.4.39"},
    {"domanda": "Cosa si intende per 'Rilascio controllato' di gas?", "risposta": "Espulsione di idrogeno attraverso condotti specifici per evitare accumuli nell'abitacolo.", "riferimento": "Art. 251.4.35"},
    {"domanda": "Cos'è il 'LH2' secondo l'Art. 251?", "risposta": "Idrogeno in stato liquido (Liquid Hydrogen).", "riferimento": "Art. 251.4"},
    {"domanda": "Cos'è il 'CH2' secondo l'Art. 251?", "risposta": "Idrogeno gassoso compresso (Compressed Hydrogen).", "riferimento": "Art. 251.4"},

    # --- DEFINIZIONI DI CARROZZERIA E ESTERNI ---
    {"domanda": "Cosa sono i 'Passaruota'?", "risposta": "Parti della carrozzeria che sovrastano le ruote e ne delimitano l'alloggiamento.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Spoiler'?", "risposta": "Appendice aerodinamica fissata alla carrozzeria destinata a deviare il flusso d'aria senza essere un'ala sospesa.", "riferimento": "Art. 251.2.1.10"},
    {"domanda": "Cosa si intende per 'Presa d'aria'?", "risposta": "Apertura nella carrozzeria destinata a convogliare aria verso il motore o i sistemi di raffreddamento.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa definisce il 'Sottoscocca' (Underbody)?", "risposta": "La superficie inferiore della vettura rivolta verso il suolo.", "riferimento": "Art. 251.2.1"},

    # --- NORME DI RIFERIMENTO E VALIDITÀ ---
    {"domanda": "In caso di divergenze sulla traduzione dell'Art. 251, quale testo fa fede?", "risposta": "Il testo originale FIA (Inglese o Francese).", "riferimento": "Art. 251 - Nota Iniziale"},
    {"domanda": "Dove è reperibile il testo originale FIA di riferimento?", "risposta": "Sul sito ufficiale fia.com nella sezione 'Regulation'.", "riferimento": "Art. 251 - Nota Iniziale"},
    {"domanda": "A quale data di applicazione fa riferimento la versione 2025 del 251?", "risposta": "01/01/2025 (salvo diverse indicazioni sui singoli articoli).", "riferimento": "Art. 251 - Intestazione"},

    # --- DETTAGLI SULLE VETTURE E CATEGORIE ---
    {"domanda": "Cos'è una 'Vettura da Corsa' (Racing Car)?", "risposta": "Vettura costruita esclusivamente per la competizione, senza riguardo per l'uso stradale.", "riferimento": "Art. 251.1.1"},
    {"domanda": "Cosa definisce il Gruppo E-I?", "risposta": "Vetture di Formula Libera da Corsa (Categoria I).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Cosa definisce il Gruppo E-II?", "risposta": "Vetture di Formula Libera da Corsa (Categoria II).", "riferimento": "Art. 251.1.1"},
    {"domanda": "Le vetture del Gruppo GT3 sono omologate FIA?", "risposta": "Sì, devono avere una fiche di omologazione GT3 FIA.", "riferimento": "Art. 251.1.1"},

    # --- PUNTI TECNICI SPECIFICI ---
    {"domanda": "Cosa si intende per 'Altezza della linea di cintura'?", "risposta": "Altezza della linea inferiore dei finestrini laterali rispetto al suolo.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Parabrezza'?", "risposta": "Vetrata anteriore trasparente destinata a proteggere gli occupanti garantendo visibilità.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Lunotto'?", "risposta": "Vetrata posteriore della vettura.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Montante A' (A-pillar)?", "risposta": "Struttura della carrozzeria che sostiene il parabrezza ai lati.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Montante C' (C-pillar)?", "risposta": "Struttura della carrozzeria situata dietro le porte posteriori (o la porta principale nelle 2 volumi).", "riferimento": "Art. 251.2.1"},

    # --- TRASMISSIONE E CONTROLLO ---
    {"domanda": "Cosa si intende per 'Trazione Integrale' (4WD)?", "risposta": "Sistema di trasmissione che trasmette coppia motrice a tutte le ruote della vettura.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Paddle shift'?", "risposta": "Sistema di comando del cambio situato sul volante o piantone dello sterzo.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è la 'Frizione'?", "risposta": "Meccanismo che permette di disinnestare il motore dalla trasmissione.", "riferimento": "Art. 251.2.1"},

    # --- REGOLE SULLA CILINDRATA (CASI LIMITE) ---
    {"domanda": "Se un motore ha cilindrata 500.1 cm³, in che classe rientra?", "risposta": "Classe 2 (perché la Classe 1 arriva 'fino a 500').", "riferimento": "Art. 251.1.2"},
    {"domanda": "Qual è il coefficiente per i motori Diesel sovralimentati?", "risposta": "Attualmente 1.4 (salvo regolamenti specifici di campionato).", "riferimento": "Art. 251.1.2"},
    {"domanda": "In quale classe rientra una vettura con cilindrata 4400 cm³?", "risposta": "Classe 12 (Oltre 4000 cm³ e fino a 4500 cm³).", "riferimento": "Art. 251.1.2"},

    # --- VARIE ---
    {"domanda": "Cos'è un 'Autotelaio'?", "risposta": "Vettura priva di carrozzeria, completa di tutte le parti meccaniche.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Dadi ruota'?", "risposta": "Elementi di fissaggio della ruota al mozzo.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Collettore di aspirazione'?", "risposta": "Parte del sistema di aspirazione che distribuisce l'aria (o miscela) ai cilindri.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Carter secco'?", "risposta": "Sistema di lubrificazione con serbatoio dell'olio separato dal basamento del motore.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Basamento' (Block)?", "risposta": "Struttura principale del motore che alloggia i cilindri e l'albero a gomiti.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è la 'Testata' (Cylinder head)?", "risposta": "Parte superiore del motore che chiude i cilindri e alloggia le valvole.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Valvola di scarico'?", "risposta": "Valvola che permette l'uscita dei gas combusti dal cilindro.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Candela' (Spark plug)?", "risposta": "Dispositivo che genera la scintilla per l'accensione nei motori a ciclo Otto.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Iniettore'?", "risposta": "Dispositivo che nebulizza il carburante nel condotto di aspirazione o nel cilindro.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è la 'Pompa dell'acqua'?", "risposta": "Dispositivo che fa circolare il liquido di raffreddamento nel motore.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Ventola di raffreddamento'?", "risposta": "Dispositivo per forzare il flusso d'aria attraverso il radiatore.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Alternatore'?", "risposta": "Dispositivo che genera corrente elettrica per ricaricare la batteria durante il moto.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Motorino d'avviamento'?", "risposta": "Motore elettrico utilizzato per mettere in moto il motore termico.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Batteria'?", "risposta": "Accumulatore di energia elettrica a bordo della vettura.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Interruttore generale'?", "risposta": "Dispositivo per interrompere tutti i circuiti elettrici (staccabatteria).", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è la 'Pompa freno'?", "risposta": "Dispositivo che trasforma la forza del pedale in pressione idraulica.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Definizione di 'Pinza freno'?", "risposta": "Componente che stringe le pastiglie contro il disco del freno.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cosa si intende per 'Pastiglia freno'?", "risposta": "Materiale d'attrito destinato a premere contro il disco per rallentare la ruota.", "riferimento": "Art. 251.2.1"},
    {"domanda": "Cos'è il 'Pedale del freno'?", "risposta": "Comando azionato dal pilota per attivare il sistema di frenata.", "riferimento": "Art. 251.2.1"}
]

domande_db_251 = domande_251_parte1 + domande_251_parte2 + domande_251_parte3

# domande.py - Sezione Articolo 252 (Parte 1 di 3)

domande_252_parte1 = [
    # --- OSSERVAZIONI GENERALI E MODIFICHE ---
    {"domanda": "Qual è la regola base sulle modifiche secondo l'Art. 1.2?", "risposta": "Qualsiasi modifica è vietata se non espressamente autorizzata dal regolamento di gruppo o dalle prescrizioni generali.", "riferimento": "Art. 252.1.2"},
    {"domanda": "Cosa devono conservare i componenti della vettura?", "risposta": "Devono conservare la loro funzione di origine.", "riferimento": "Art. 252.1.2"},
    {"domanda": "Cosa succede se le specifiche di Gruppo N o A sono più restrittive delle generali?", "risposta": "Devono essere osservate le prescrizioni più restrittive.", "riferimento": "Art. 252.1.2"},
    {"domanda": "È possibile riparare filettature danneggiate?", "risposta": "Sì, con un nuovo filetto avvitato dello stesso diametro interno (es. Helicoil).", "riferimento": "Art. 252.1.5"},
    {"domanda": "Qual è il limite di larghezza per una vettura Gruppo A omologata dopo il 01.01.99 per i rally?", "risposta": "Non deve superare i 1800 mm.", "riferimento": "Art. 252.1.6"},
    {"domanda": "Le vetture Gruppo N possono correre nella versione integrale?", "risposta": "Sì, è esplicitamente permesso.", "riferimento": "Art. 252.1.7"},

    # --- MATERIALI (REGOLE CRUCIALI) ---
    {"domanda": "Qual è il limite generale per il modulo di elasticità specifico dei materiali?", "risposta": "È vietato l'impiego di materiali con modulo superiore a 40 GPa/g/cm³ (salvo eccezioni).", "riferimento": "Art. 252.1.3"},
    {"domanda": "Quali componenti sono esclusi dal limite dei 40 GPa/g/cm³?", "risposta": "Candele, rivestimenti scarico, turbogiunti pompa acqua, pastiglie freni, pistoni pinze, cuscinetti e sensori.", "riferimento": "Art. 252.1.3"},
    {"domanda": "Qual è il limite per i materiali metallici nei pezzi liberi o VO?", "risposta": "Modulo di elasticità specifico superiore a 30 GPa/g/cm³.", "riferimento": "Art. 252.1.3"},
    {"domanda": "Quale tipo di lega di titanio è generalmente autorizzata?", "risposta": "La lega Ti-6Al-4V ASTM di grado 5.", "riferimento": "Art. 252.1.3"},
    {"domanda": "È permesso l'uso della ceramica nel turbocompressore?", "risposta": "No, nessuna parte rotante può essere in ceramica o rivestita in ceramica (eccetto i cuscinetti).", "riferimento": "Art. 252.1.3"},
    {"domanda": "Qual è lo spessore minimo per le lamine in lega di magnesio?", "risposta": "3 mm (spessori inferiori sono vietati).", "riferimento": "Art. 252.1.3"},

    # --- DEFINIZIONE DI "LIBERO" E PESI ---
    {"domanda": "Cosa significa il termine 'libero' per un pezzo?", "risposta": "Il pezzo originale può essere rimosso o sostituito, ma il nuovo non deve avere funzioni supplementari.", "riferimento": "Art. 252.1.8"},
    {"domanda": "Le guarnizioni sono libere?", "risposta": "Sì, sia quelle statiche che quelle dinamiche.", "riferimento": "Art. 252.1.8"},
    {"domanda": "Qual è la regola sull'altezza dal suolo in caso di foratura?", "risposta": "Nessuna parte della vettura deve toccare il suolo quando tutti gli pneumatici di un lato sono sgonfi.", "riferimento": "Art. 252.2.1"},
    {"domanda": "È permessa la zavorra nel Gruppo N?", "risposta": "No, nessun tipo di zavorra è permessa sulle vetture di Produzione (Gruppo N).", "riferimento": "Art. 252.2.2"},
    {"domanda": "Come deve essere fissata la zavorra (dove autorizzata)?", "risposta": "Blocchi solidi, unitari, fissati con attrezzi, sigillabili e posizionati sul pianale dell'abitacolo.", "riferimento": "Art. 252.2.2"},

    # --- MOTORE E EQUIVALENZE ---
    {"domanda": "Quale tipo di iniezione carburante è vietata?", "risposta": "Motori in cui il carburante è iniettato e bruciato a valle di una porta di scarico.", "riferimento": "Art. 252.3.1"},
    {"domanda": "Coefficiente di sovralimentazione per motori a benzina:", "risposta": "1,7.", "riferimento": "Art. 252.3.2"},
    {"domanda": "Coefficiente di sovralimentazione per motori diesel:", "risposta": "1,5.", "riferimento": "Art. 252.3.2"},
    {"domanda": "Coefficiente di equivalenza per motori a 2 tempi:", "risposta": "1,9.", "riferimento": "Art. 252.3.3"},
    {"domanda": "Coefficiente di equivalenza per motori rotativi (Wankel):", "risposta": "1,8.", "riferimento": "Art. 252.3.4"},
    {"domanda": "Cosa succede se una vettura viene riclassificata per cilindrata fittizia?", "risposta": "Deve rispettare tutti i parametri della nuova classe (peso, posti, ecc.).", "riferimento": "Art. 252.3.2"},

    # --- SISTEMA DI SCARICO ---
    {"domanda": "Limite rumorosità nei rally (benzina) a 3500 giri/min:", "risposta": "103 dB(A).", "riferimento": "Art. 252.3.6"},
    {"domanda": "Limite rumorosità nei rally (diesel) a 2500 giri/min:", "risposta": "103 dB(A).", "riferimento": "Art. 252.3.6"},
    {"domanda": "Altezza minima e massima del terminale di scarico dal suolo:", "risposta": "Tra 10 cm (min) e 45 cm (max).", "riferimento": "Art. 252.3.6"},
    {"domanda": "Posizionamento orizzontale dello scarico:", "risposta": "Entro il perimetro della vettura (max 10 cm fuori) e dietro la mezzeria del passo.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Si possono usare parti del telaio per scaricare i gas?", "risposta": "No, è vietato.", "riferimento": "Art. 252.3.6"},
    {"domanda": "È possibile mischiare versioni catalizzate e non catalizzate?", "risposta": "No, se il modello è omologato in entrambe, la vettura deve essere interamente conforme a una delle due.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Quali gruppi devono obbligatoriamente montare il catalizzatore omologato?", "risposta": "WRC, S2000 Rally, Rally2 e Kit R4.", "riferimento": "Art. 252.3.6"},

    # --- TRASMISSIONE E AVVIAMENTO ---
    {"domanda": "Requisito per l'avviamento a bordo:", "risposta": "Deve essere elettrico (o altra fonte), azionabile dal pilota seduto al volante.", "riferimento": "Art. 252.3.7"},
    {"domanda": "È possibile riparare i cilindri nei motori non incamiciati?", "risposta": "Sì, con apporto di materiale, ma non di pezzi.", "riferimento": "Art. 252.3.8"},
    {"domanda": "Requisito fondamentale del cambio di velocità:", "risposta": "Deve avere un rapporto di retromarcia funzionante e azionabile dal pilota.", "riferimento": "Art. 252.4"},

    # --- SOSPENSIONI E RUOTE ---
    {"domanda": "I materiali compositi sono ammessi nelle sospensioni?", "risposta": "No, sono vietati.", "riferimento": "Art. 252.5"},
    {"domanda": "I materiali compositi sono ammessi nelle ruote?", "risposta": "No, sono proibiti.", "riferimento": "Art. 252.6"},
    {"domanda": "Come si misura la larghezza delle ruote?", "risposta": "In qualsiasi punto della circonferenza, tranne nella sezione a contatto con il suolo.", "riferimento": "Art. 252.6.1"},

    # --- CARROZZERIA E ABITACOLO ---
    {"domanda": "Regola per le vetture a tetto rigido apribile:", "risposta": "Devono muoversi esclusivamente con il tetto chiuso e bloccato.", "riferimento": "Art. 252.7.1"},
    {"domanda": "L'inversione della guida (da DX a SX o viceversa) è ammessa?", "risposta": "Sì, se le vetture sono meccanicamente equivalenti e i pezzi sono previsti dal costruttore.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Dove deve passare il piantone dello sterzo in caso di conversione?", "risposta": "Unicamente attraverso il foro previsto dal costruttore per quella famiglia di vetture.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Cosa può essere installato nell'abitacolo?", "risposta": "Solo accessori specifici: ruote scorta, attrezzi, ricambi, sicurezza, comunicazione, zavorra, liquido lavavetri (Gr. A).", "riferimento": "Art. 252.7.3"},
    {"domanda": "Dove devono essere fissati i pezzi di ricambio e gli attrezzi?", "risposta": "Dietro o sotto i sedili del pilota/navigatore.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Di che materiale devono essere i contenitori per i caschi?", "risposta": "Materiale non infiammabile che non sprigioni vapori tossici in caso di incendio.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Gli airbag originali possono essere rimossi?", "risposta": "Sì, senza modificare l'aspetto esterno della carrozzeria.", "riferimento": "Art. 252.7.3"},
    {"domanda": "È possibile cambiare il materiale dei pannelli carrozzeria?", "risposta": "No, devono essere dello stesso materiale e spessore dell'originale.", "riferimento": "Art. 252.7.4"},

    # --- PARASPRUZZI (SOLO RALLY) ---
    {"domanda": "Spessore e densità minima dei paraspruzzi (Mudflaps):", "risposta": "Spessore 4 mm, densità 0.85 g/cm³.", "riferimento": "Art. 252.7.7"},
    {"domanda": "Larghezza minima dei paraspruzzi posteriori:", "risposta": "Devono coprire la ruota e lasciare libero almeno 1/3 della larghezza vettura al centro.", "riferimento": "Art. 252.7.7"},
    {"domanda": "Distanza massima dei paraspruzzi dal suolo:", "risposta": "10 cm (vettura ferma senza persone).", "riferimento": "Art. 252.7.7"},
    {"domanda": "Scarto minimo tra paraspruzzi destro e sinistro (ruote post.):", "risposta": "Almeno 20 cm.", "riferimento": "Art. 252.7.7"},
    {"domanda": "I paraspruzzi anteriori possono sporgere?", "risposta": "Max 10 cm oltre la larghezza o lunghezza originale.", "riferimento": "Art. 252.7.7"},
    {"domanda": "In caso di fori per supporto fari supplementari, cosa è ammesso?", "risposta": "È permesso forare la carrozzeria anteriore solo per i fissaggi.", "riferimento": "Art. 252.7.6"}
]

# domande.py - Sezione Articolo 252 (Parte 2 di 3)

domande_252_parte2 = [
    # --- IMPIANTO ELETTRICO E ILLUMINAZIONE ---
    {"domanda": "Qual è il requisito per l'illuminazione posteriore nei rally?", "risposta": "Devono esserci almeno due luci rosse (min. 15W ciascuna o equivalente LED) e due luci stop.", "riferimento": "Art. 252.8.2"},
    {"domanda": "Le luci supplementari possono sporgere dalla carrozzeria?", "risposta": "Sì, ma devono essere integrate o fissate in modo da non costituire un pericolo.", "riferimento": "Art. 252.8.3"},
    {"domanda": "Requisito per l'interruttore generale (staccabatteria) esterno:", "risposta": "Deve interrompere tutti i circuiti e fermare il motore; deve essere segnalato da un fulmine rosso in un triangolo blu.", "riferimento": "Art. 253.13 (Richiamato da 252)"},
    {"domanda": "Qual è la tensione massima ammessa per i circuiti elettrici (salvo sistemi ibridi)?", "risposta": "24 Volt.", "riferimento": "Art. 252.8.1"},

    # --- CIRCUITI DI ALIMENTAZIONE E CARBURANTE ---
    {"domanda": "I tubi del carburante possono passare nell'abitacolo?", "risposta": "Sì, ma devono essere di tipo aeronautico (o conformi all'Art. 253) e senza raccordi, eccetto alle paratie.", "riferimento": "Art. 252.9.1"},
    {"domanda": "Qual è la pressione massima di prova per i tubi carburante?", "risposta": "Devono resistere a una pressione di 70 bar (1000 psi) e a una temperatura di 135°C.", "riferimento": "Art. 252.9.1"},
    {"domanda": "Come devono essere protetti i tubi carburante sotto la scocca?", "risposta": "Devono essere protetti contro i rischi di urti e corrosione (es. guaine o canaline).", "riferimento": "Art. 252.9.1"},
    {"domanda": "È permesso l'uso di connettori rapidi per il carburante?", "risposta": "Sì, ma devono essere di tipo autosigillante per evitare perdite durante lo scollegamento.", "riferimento": "Art. 252.9.2"},

    # --- SERBATOI SUPPLEMENTARI E SICUREZZA ---
    {"domanda": "Dove può essere posizionato un serbatoio di sicurezza FT3-1999?", "risposta": "Nella posizione originale o nel vano bagagli.", "riferimento": "Art. 252.9.8"},
    {"domanda": "Cosa deve essere previsto per eventuali sversamenti nel vano serbatoio?", "risposta": "Un foro di drenaggio che permetta al carburante di uscire all'esterno della vettura.", "riferimento": "Art. 252.9.8"},
    {"domanda": "Il bocchettone di riempimento può trovarsi nell'abitacolo?", "risposta": "Solo se separato da una protezione stagna alle fiamme e ai liquidi.", "riferimento": "Art. 252.9.8"},
    {"domanda": "I tappi del serbatoio devono avere un sistema di chiusura specifico?", "risposta": "Sì, devono essere a prova di perdite e non devono sporgere dalla carrozzeria.", "riferimento": "Art. 252.9.8"},

    # --- RAFFREDDAMENTO ---
    {"domanda": "Si può modificare il radiatore nel Gruppo A?", "risposta": "Il radiatore è libero a condizione che sia installato nella posizione originale.", "riferimento": "Art. 252.12"},
    {"domanda": "È permesso il raffreddamento del pilota?", "risposta": "Sì, i sistemi destinati al comfort termico del pilota sono autorizzati.", "riferimento": "Art. 252.12"},
    {"domanda": "Qual è il divieto principale sul trasporto di fluidi?", "risposta": "È vietato trasportare acqua o olio in condotti che passano nell'abitacolo (salvo eccezioni specifiche).", "riferimento": "Art. 252.12"},

    # --- STOCCAGGIO ENERGIA E SISTEMI IBRIDI ---
    {"domanda": "Limite totale di energia recuperabile conservata a bordo:", "risposta": "Non deve superare i 200 kJ.", "riferimento": "Art. 252.11"},
    {"domanda": "Qual è il limite di potenza per il riutilizzo dell'energia recuperata?", "risposta": "Massimo 10 kJ su un massimo di 1 kW.", "riferimento": "Art. 252.11"},

    # --- FRENI ---
    {"domanda": "I dischi freno in carbonio sono ammessi?", "risposta": "No, i dischi dei freni in carbonio sono vietati per i Gruppi N, A e R-GT.", "riferimento": "Art. 252.10"},
    {"domanda": "Si possono aggiungere prese d'aria per i freni?", "risposta": "Sì, se previsto dal regolamento specifico di gruppo (es. Gruppo A).", "riferimento": "Art. 252.10"},

    # --- CALCOLO CILINDRATA E COEFFICIENTI (DETTAGLI) ---
    {"domanda": "Perché si usa il coefficiente 1.7 per i motori turbo benzina?", "risposta": "Per equilibrare le prestazioni tra motori aspirati e motori sovralimentati nella stessa classe.", "riferimento": "Art. 252.3.2"},
    {"domanda": "Qual è il coefficiente per un motore turbo diesel sovralimentato?", "risposta": "1.5.", "riferimento": "Art. 252.3.2"},
    {"domanda": "Un motore sovralimentato può essere ammesso in una classe inferiore applicando riduzioni?", "risposta": "No, si applica sempre il coefficiente di maggiorazione.", "riferimento": "Art. 252.3.2"},

    # --- CARROZZERIA E AERODINAMICA (ESTENSIONI) ---
    {"domanda": "Cosa si intende per 'Kit Variant' (VK)?", "risposta": "Insieme di modifiche specifiche omologate per un modello di vettura.", "riferimento": "Art. 252.1"},
    {"domanda": "Le vetture R-GT devono rispettare i pesi dell'Art. 252?", "risposta": "Devono rispettare i pesi minimi stabiliti nella loro fiche d'omologazione specifica.", "riferimento": "Art. 252.2"},
    {"domanda": "È possibile usare il magnesio per le ruote?", "risposta": "Solo se la vettura di serie ne è equipaggiata originariamente.", "riferimento": "Art. 252.1.3"},

    # --- PRATICITÀ E VERIFICHE ---
    {"domanda": "Come viene verificata la conformità di un materiale?", "risposta": "Tramite analisi chimica o confronto con il modulo di elasticità specifico (max 40 GPa/g/cm³).", "riferimento": "Art. 252.1.3"},
    {"domanda": "Un pezzo 'libero' può essere costruito in titanio?", "risposta": "No, se non è previsto originariamente o esplicitamente autorizzato (limite 30 GPa/g/cm³ per pezzi liberi).", "riferimento": "Art. 252.1.3"},
    {"domanda": "Le viti e i bulloni sono liberi?", "risposta": "Sì, ma devono essere di materiale ferroso se non diversamente specificato.", "riferimento": "Art. 252.1.3"},
    {"domanda": "Si può usare il Kevlar per i pannelli porta?", "risposta": "Solo se ammesso dal regolamento specifico di Gruppo (es. Gruppo A per protezione urti).", "riferimento": "Art. 252.7.3"},

    # --- MISCELLANEA ---
    {"domanda": "Cos'è il 'Volume d'aria indotta'?", "risposta": "Il volume d'aria aspirato naturalmente dal motore senza assistenza meccanica.", "riferimento": "Art. 252.3.2"},
    {"domanda": "Un catalizzatore può essere rimosso nei rally?", "risposta": "No, se obbligatorio deve essere presente e conforme alla lista tecnica FIA n. 8.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Qual è il diametro minimo dei bulloni di fissaggio zavorra?", "risposta": "Almeno 12 mm con piastre di rinforzo.", "riferimento": "Art. 252.2.2"},
    {"domanda": "Si può usare la colla per fissare i paraspruzzi?", "risposta": "No, devono essere fissati con supporti meccanici solidi.", "riferimento": "Art. 252.7.7"},
    {"domanda": "La retromarcia deve essere azionabile dal navigatore?", "risposta": "No, deve essere azionabile obbligatoriamente dal pilota seduto.", "riferimento": "Art. 252.4"},
    {"domanda": "Cosa si intende per 'Vettura in ordine di marcia'?", "risposta": "Vettura con tutti i liquidi a livello, inclusi olio e acqua, ma senza carburante.", "riferimento": "Art. 252.2.1"},
    {"domanda": "I finestrini possono essere sostituiti con policarbonato?", "risposta": "L'Art. 252 rimanda all'Art. 253 per le specifiche sui vetri di sicurezza.", "riferimento": "Art. 252.7.2"},
    {"domanda": "Il volante è libero?", "risposta": "Sì, può essere sostituito, ma il meccanismo di sterzo deve rimanere d'origine.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Le cerniere delle porte possono essere modificate?", "risposta": "No, devono conservare il sistema di apertura e chiusura d'origine.", "riferimento": "Art. 252.7.1"},
    {"domanda": "Si può forare il cruscotto per montare strumenti?", "risposta": "Sì, per l'installazione di interruttori o indicatori supplementari.", "riferimento": "Art. 252.7.3"},
    {"domanda": "L'abitacolo deve essere stagno rispetto al motore?", "risposta": "Sì, deve esserci una paratia antifiamma continua.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Cos'è una 'Variante Opzione' (VO)?", "risposta": "Modifica tecnica proposta dal costruttore e approvata dalla FIA per un modello.", "riferimento": "Art. 252.1.2"},
    {"domanda": "Qual è il peso specifico dell'acciaio usato come riferimento?", "risposta": "Circa 7.85 g/cm³.", "riferimento": "Art. 252.1.3 (Nota tecnica)"},
    {"domanda": "I cuscinetti delle ruote sono liberi?", "risposta": "Sì, ma devono alloggiarsi nei mozzi originali.", "riferimento": "Art. 252.1.8"},
    {"domanda": "Il pedale dell'acceleratore è libero?", "risposta": "L'Art. 252 permette modifiche per l'ergonomia del pilota, pur mantenendo il comando d'origine.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Si può modificare la posizione dei fari originali?", "risposta": "No, devono rimanere nella posizione prevista dal costruttore.", "riferimento": "Art. 252.8.2"},
    {"domanda": "Cosa succede se si perde un pezzo durante la gara?", "risposta": "La vettura deve rimanere conforme al peso minimo e alle norme di sicurezza in ogni momento.", "riferimento": "Art. 252.2.1"},
    {"domanda": "È permesso l'uso di leghe di berillio?", "risposta": "No, è rigorosamente vietato per ragioni di salute e sicurezza.", "riferimento": "Art. 252.1.3"},
    {"domanda": "I sensori di dati possono essere installati liberamente?", "risposta": "Sì, a condizione che non abbiano funzioni di controllo attivo vietate.", "riferimento": "Art. 252.1.8"},
    {"domanda": "Il rivestimento del tetto interno può essere rimosso?", "risposta": "Sì, per permettere il montaggio del roll-bar di sicurezza.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Qual è la sanzione per l'uso di materiali non conformi?", "risposta": "L'esclusione dalla competizione e/o sanzioni disciplinari (RSN).", "riferimento": "Art. 252.1.3"}
]

# domande.py - Sezione Articolo 252 (Parte 3 di 3 - Completamento 150 domande)

domande_252_parte3 = [
    # --- VETRI E VISIBILITÀ ---
    {"domanda": "Qual è il requisito per il parabrezza?", "risposta": "Deve essere in vetro laminato (stratificato).", "riferimento": "Art. 252.7.2"},
    {"domanda": "I vetri laterali possono essere sostituiti?", "risposta": "Sì, con policarbonato di almeno 3.8 mm di spessore (secondo Art. 253).", "riferimento": "Art. 252.7.2"},
    {"domanda": "È permesso l'uso di pellicole colorate sui vetri?", "risposta": "No, è vietato l'uso di vetri colorati o pellicole che riducano la trasparenza (salvo specifiche rally).", "riferimento": "Art. 252.7.2"},
    {"domanda": "Cosa deve essere garantito riguardo agli specchietti retrovisori?", "risposta": "Devono essere almeno due e garantire una visibilità posteriore efficiente su entrambi i lati.", "riferimento": "Art. 252.7.3"},

    # --- ABITACOLO E PROTEZIONI ---
    {"domanda": "Le paratie antifiamma di che materiale devono essere?", "risposta": "Materiale metallico o comunque ignifugo e stagno ai liquidi.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Cosa si intende per 'Protezione stagna' tra abitacolo e serbatoio?", "risposta": "Una barriera che impedisce il passaggio di vapori e liquidi in caso di perdita.", "riferimento": "Art. 252.7.3"},
    {"domanda": "È possibile rimuovere il materiale insonorizzante?", "risposta": "Sì, il materiale isolante e insonorizzante può essere rimosso dall'abitacolo e dal vano bagagli.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Il sistema di riscaldamento originale può essere rimosso?", "risposta": "Sì, ma deve essere garantito lo sbrinamento del parabrezza se previsto dal regolamento specifico.", "riferimento": "Art. 252.7.3"},

    # --- CARROZZERIA E AERODINAMICA (DETTAGLI) ---
    {"domanda": "Qual è la larghezza massima per una vettura R-GT?", "risposta": "Quella definita nella fiche d'omologazione (solitamente la larghezza della vettura di serie).", "riferimento": "Art. 252.1.6"},
    {"domanda": "Le prese d'aria sul tetto sono permesse?", "risposta": "Sì, nei rally, per la ventilazione dell'abitacolo, a condizione che non superino le dimensioni omologate.", "riferimento": "Art. 252.7.3"},
    {"domanda": "Si possono aggiungere chiusure rapide (ganci) al cofano?", "risposta": "Sì, e i sistemi di chiusura originali devono essere resi inoperanti o rimossi.", "riferimento": "Art. 253.5 (richiamato da 252)"},

    # --- DEFINIZIONI OMOLOGATIVE (VF, VO, VP, VK) ---
    {"domanda": "Cosa significa la sigla 'VF'?", "risposta": "Variante di Fornitura (pezzo alternativo fornito dal costruttore per motivi commerciali).", "riferimento": "Art. 252.1.2"},
    {"domanda": "Cosa significa la sigla 'VO'?", "risposta": "Variante Opzione (pezzo destinato specificamente alle competizioni).", "riferimento": "Art. 252.1.2"},
    {"domanda": "Cosa significa la sigla 'VP'?", "risposta": "Variante di Produzione (modifica apportata alla produzione di serie).", "riferimento": "Art. 252.1.2"},
    {"domanda": "Cosa significa la sigla 'ET'?", "risposta": "Evoluzione del Tipo (modifica sostanziale che sostituisce la versione precedente).", "riferimento": "Art. 252.1.2"},
    {"domanda": "Le varianti 'ER' (Evoluzione del Regolamento) a cosa servono?", "risposta": "Ad adeguare una vettura già omologata a nuove norme FIA.", "riferimento": "Art. 252.1.2"},

    # --- FRENI E SOSPENSIONI (DETTAGLI) ---
    {"domanda": "Si possono sostituire i tubi freno d'origine?", "risposta": "Sì, con tubi di tipo aeronautico (treccia metallica).", "riferimento": "Art. 252.10"},
    {"domanda": "Il servofreno può essere rimosso?", "risposta": "Dipende dal gruppo; nel Gruppo N è vietato, nel Gruppo A è ammesso se omologato.", "riferimento": "Art. 252.10"},
    {"domanda": "Le molle delle sospensioni sono libere?", "risposta": "Sì, nel numero (se non diversamente specificato), nel materiale e nelle dimensioni, ma devono mantenere il tipo d'origine.", "riferimento": "Art. 252.5"},

    # --- PUNTI TECNICI VARI ---
    {"domanda": "Come deve essere il fondo della vettura (Underbody)?", "risposta": "Deve essere conforme alla fiche d'omologazione; protezioni supplementari sono ammesse solo per organi meccanici.", "riferimento": "Art. 252.7.4"},
    {"domanda": "Qual è il diametro massimo del foro per il sensore di giri ruota se non originale?", "risposta": "Il minimo necessario per il passaggio del sensore/cavo.", "riferimento": "Art. 252.1.8"},
    {"domanda": "I dadi ruota devono essere di materiale specifico?", "risposta": "Sì, devono essere in acciaio (materiale ferroso).", "riferimento": "Art. 252.1.3"},
    {"domanda": "Qual è il raggio di curvatura minimo per gli spigoli esterni?", "risposta": "Non devono essere taglienti; devono rispettare le norme di sicurezza stradale generali.", "riferimento": "Art. 252.7.4"},

    # --- ALIMENTAZIONE E FLUIDI ---
    {"domanda": "I radiatori dell'olio possono essere spostati?", "risposta": "No, devono rimanere nel perimetro della carrozzeria e non nell'abitacolo.", "riferimento": "Art. 252.12"},
    {"domanda": "Si può usare acqua pura nel sistema di raffreddamento?", "risposta": "Sì, ma è consigliato l'uso di additivi anticorrosione non infiammabili.", "riferimento": "Art. 252.12"},
    {"domanda": "Il serbatoio del liquido lavavetri è libero?", "risposta": "Sì, può essere sostituito o spostato nell'abitacolo (se ben fissato).", "riferimento": "Art. 252.7.3"},

    # --- REGOLE SUL PESO (FOCUS) ---
    {"domanda": "Il peso della zavorra può essere cambiato durante la gara?", "risposta": "No, deve rimanere fisso e sigillato per tutta la durata dell'evento.", "riferimento": "Art. 252.2.2"},
    {"domanda": "Cosa si intende per 'Errore di pesatura' ammesso?", "risposta": "Non esiste una tolleranza fissa; fa fede la bilancia ufficiale dei commissari.", "riferimento": "Art. 252.2.1"},

    # --- ILLUMINAZIONE ---
    {"domanda": "I fari a LED sono ammessi?", "risposta": "Sì, purché conformi alle norme di circolazione stradale e al regolamento specifico.", "riferimento": "Art. 252.8.2"},
    {"domanda": "È possibile rimuovere i motorini di regolazione dei fari?", "risposta": "Sì, è consentito.", "riferimento": "Art. 252.8.2"},

    # --- DEFINIZIONI MECCANICHE ---
    {"domanda": "Si può modificare l'ordine di accensione dei cilindri?", "risposta": "No, deve rimanere quello originale del motore omologato.", "riferimento": "Art. 252.3.1"},
    {"domanda": "I pistoni possono essere alleggeriti?", "risposta": "Solo se esplicitamente autorizzato dal regolamento di gruppo (es. Gr. A per bilanciamento).", "riferimento": "Art. 252.3.1"},
    {"domanda": "L'albero motore può essere equilibrato?", "risposta": "Sì, tramite asportazione di materiale nei punti previsti.", "riferimento": "Art. 252.3.1"},
    {"domanda": "La pompa dell'olio può essere modificata?", "risposta": "Nel Gruppo N solo le parti interne; nel Gruppo A è più libera se omologata.", "riferimento": "Art. 252.3.1"},
    
    # --- CONCLUSIONE ART. 252 ---
    {"domanda": "Qual è l'Articolo che prevale in caso di conflitto sulla sicurezza?", "risposta": "L'Articolo 253 (Equipaggiamento di sicurezza).", "riferimento": "Art. 252.1.2"},
    {"domanda": "Le estensioni 'VK' (Variant Kit) sono valide per tutti i gruppi?", "risposta": "No, sono valide solo per il gruppo specifico per cui sono state create (es. S1600 o Kit-Car).", "riferimento": "Art. 252.1.2"},
    {"domanda": "In quale anno è entrata in vigore la restrizione dei 1800mm di larghezza per le Gr.A?", "risposta": "1999.", "riferimento": "Art. 252.1.6"},
    {"domanda": "Qual è il diametro massimo del tubo di scarico?", "risposta": "Quello definito nella fiche d'omologazione o nel regolamento specifico di gruppo.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Le guarnizioni della testata sono libere?", "risposta": "Sì, sono considerate pezzi liberi.", "riferimento": "Art. 252.1.8"},
    {"domanda": "Si possono usare viti in titanio?", "risposta": "Solo se la vettura di serie le monta in quel punto specifico, altrimenti è vietato.", "riferimento": "Art. 252.1.3"},
    {"domanda": "Il numero di marce può essere aumentato?", "risposta": "No, deve rimanere quello omologato nella fiche.", "riferimento": "Art. 252.4"},
    {"domanda": "La centralina elettronica (ECU) è libera?", "risposta": "Nel Gruppo A sì, nel Gruppo N deve mantenere il contenitore originale e alcune funzioni.", "riferimento": "Art. 252.3.1 / 254 / 255"},
    {"domanda": "Si può aggiungere un radiatore per il cambio?", "risposta": "Solo se previsto dalla fiche d'omologazione (VO).", "riferimento": "Art. 252.12"},
    {"domanda": "Qual è lo scopo del sigillo sulla zavorra?", "risposta": "Evitare che il peso venga rimosso o sostituito durante la gara.", "riferimento": "Art. 252.2.2"},
    {"domanda": "Le cinture di sicurezza devono essere ancorate dove?", "risposta": "Sui punti omologati o sull'armatura di sicurezza secondo l'Art. 253.", "riferimento": "Art. 252.7.3"},
    {"domanda": "È possibile cambiare il materiale dei bracci sospensione?", "risposta": "No, devono rimanere del materiale originale.", "riferimento": "Art. 252.5"},
    {"domanda": "Qual è la sanzione per un'altezza dal suolo non conforme?", "risposta": "In genere l'esclusione (non conformità tecnica).", "riferimento": "Art. 252.2.1"},
    {"domanda": "Il catalizzatore deve avere una marchiatura?", "risposta": "Sì, deve essere identificabile tramite il numero di omologazione FIA.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Cosa succede se un pezzo omologato non è più reperibile?", "risposta": "Il costruttore deve omologare una Variante di Fornitura (VF) o si deve usare un pezzo equivalente autorizzato.", "riferimento": "Art. 252.1.2"},
    {"domanda": "Le protezioni sottoscocca possono fungere da aerodinamica?", "risposta": "No, devono avere solo funzione protettiva e non generare deportanza.", "riferimento": "Art. 252.7.4"}
]

# DATABASE COMPLETO ART. 252
domande_db_252 = domande_252_parte1 + domande_252_parte2 + domande_252_parte3

# domande.py - Sezione Articolo 253 (Parte 1 di 3)

domande_253_parte1 = [
    # --- DISPOSIZIONI GENERALI ---
    {"domanda": "Qual è il potere dei Commissari Sportivi riguardo alla sicurezza (Art. 1)?", "risposta": "Possono escludere una vettura la cui costruzione sia ritenuta pericolosa.", "riferimento": "Art. 253.1"},
    {"domanda": "Se un dispositivo di sicurezza è facoltativo, come deve essere installato?", "risposta": "Deve essere comunque installato in modalità conforme al regolamento.", "riferimento": "Art. 253.2"},
    {"domanda": "Quali sono i requisiti di fissaggio per le telecamere nei rally?", "risposta": "Esclusivamente viti, morsetti metallici o a chiusura rapida; vietati colla, ventose o biadesivo.", "riferimento": "Art. 253.3.1"},
    {"domanda": "A quale decelerazione minima devono resistere i fissaggi delle telecamere?", "risposta": "25 g.", "riferimento": "Art. 253.3.1"},

    # --- CINTURE DI SICUREZZA ---
    {"domanda": "Quanti punti di ancoraggio devono avere le cinture nei rally?", "risposta": "Almeno due bretelle pettorali e due cinghie addominali (6 punti totali sono obbligatori).", "riferimento": "Art. 253.6.1"},
    {"domanda": "Qual è lo standard FIA richiesto per le cinture di sicurezza?", "risposta": "Standard FIA 8853-2016.", "riferimento": "Art. 253.6.1"},
    {"domanda": "È permesso l'uso di cinture con regolatori sulle cinghie addominali?", "risposta": "Sì, ma devono essere conformi allo standard 8853-2016.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Dove devono essere fissate le bretelle delle spalle?", "risposta": "Indietro verso il basso, con un angolo tra 10° e 45° rispetto all'orizzontale.", "riferimento": "Art. 253.6.2"},
    {"domanda": "Cosa si deve fare se le cinture sono state utilizzate durante un grave incidente?", "risposta": "Devono essere obbligatoriamente sostituite.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Le cinture possono essere modificate tagliandole o cucendole?", "risposta": "No, è severamente vietato qualsiasi intervento che alteri la struttura originale.", "riferimento": "Art. 253.6.1"},

    # --- SEDILI ---
    {"domanda": "Qual è lo standard FIA per i sedili nei rally (eccetto Gruppo N)?", "risposta": "Standard FIA 8855-1999, 8855-2021 o 8862-2009.", "riferimento": "Art. 253.16"},
    {"domanda": "Qual è la validità temporale massima di un sedile FIA 8855-1999?", "risposta": "5 anni dalla data di fabbricazione indicata sull'etichetta (salvo estensioni del costruttore).", "riferimento": "Art. 253.16"},
    {"domanda": "Cosa è vietato fare tra lo schienale del sedile e l'armatura di sicurezza?", "risposta": "Inserire oggetti (es. ruote di scorta) che riducano lo spazio necessario alla deformazione.", "riferimento": "Art. 253.16"},
    {"domanda": "I supporti dei sedili devono essere omologati?", "risposta": "Sì, devono essere quelli forniti con il sedile o conformi alle specifiche FIA dell'Art. 253.", "riferimento": "Art. 253.16"},

    # --- ESTINTORI E SISTEMI ANTINCENDIO ---
    {"domanda": "Quali tipi di estinguenti sono proibiti?", "risposta": "BCF e NAF.", "riferimento": "Art. 253.7.1"},
    {"domanda": "Qual è lo standard minimo per i sistemi di estinzione fissi?", "risposta": "Standard FIA 8865-2015 (obbligatorio per alcune classi) o Lista Tecnica n. 16.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Ogni quanto tempo deve essere revisionato un estintore?", "risposta": "Al massimo ogni 2 anni (o secondo la data indicata dal produttore).", "riferimento": "Art. 253.7.2"},
    {"domanda": "Dove devono essere diretti gli ugelli dell'estinzione fissa nel vano motore?", "risposta": "Verso le fonti di rischio (carburatore/iniezione, scarico) e non direttamente sul motore.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Cosa deve essere visibile dall'esterno riguardo al sistema di estinzione?", "risposta": "Un interruttore di attivazione esterno segnalato da una 'E' rossa in un cerchio bianco con bordo rosso.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Qual è la capacità minima richiesta per l'estintore manuale?", "risposta": "Minimo 2 kg di polvere (o equivalente indicato nella Lista Tecnica n. 16).", "riferimento": "Art. 253.7.3"},
    {"domanda": "Come devono essere fissati gli estintori manuali?", "risposta": "Con almeno due attacchi metallici a chiusura rapida resistenti a 25 g.", "riferimento": "Art. 253.7.3"},
    {"domanda": "Il pilota deve poter attivare l'estinzione stando seduto?", "risposta": "Sì, deve essere azionabile dal pilota (e dal copilota) con le cinture allacciate.", "riferimento": "Art. 253.7.2"},

    # --- INTERRUTTORE GENERALE (STACCABATTERIA) ---
    {"domanda": "Qual è la funzione dell'interruttore generale?", "risposta": "Tagliare tutti i circuiti elettrici (batteria, alternatore, luci, ecc.) e spegnere il motore.", "riferimento": "Art. 253.13"},
    {"domanda": "Dove deve essere posizionato il comando esterno dello staccabatteria?", "risposta": "Alla base del montante del parabrezza (lato pilota o navigatore secondo le fiches).", "riferimento": "Art. 253.13"},
    {"domanda": "Con quale simbolo si identifica lo staccabatteria?", "risposta": "Un fulmine rosso in un triangolo blu con bordo bianco.", "riferimento": "Art. 253.13"},

    # --- FINESTRINI E RETI ---
    {"domanda": "Cosa sono le 'Reti di protezione' (Safety Nets)?", "risposta": "Reti fissate all'armatura per trattenere le braccia del pilota all'interno in caso di ribaltamento.", "riferimento": "Art. 253.11"},
    {"domanda": "In quali gare è obbligatoria la rete di protezione?", "risposta": "Obbligatoria nelle gare in circuito e consigliata/obbligatoria in alcuni rally internazionali.", "riferimento": "Art. 253.11"},
    {"domanda": "Qual è lo spessore minimo del policarbonato per i vetri laterali?", "risposta": "3.8 mm.", "riferimento": "Art. 253.8.2"},
    {"domanda": "È possibile usare il vetro temperato per i vetri laterali?", "risposta": "Sì, ma solo se ricoperto da una pellicola di sicurezza trasparente (max 100 micron).", "riferimento": "Art. 253.8.2"},

    # --- GANCI E TRAINO ---
    {"domanda": "Quanti occhielli di traino devono essere presenti?", "risposta": "Almeno uno anteriore e uno posteriore.", "riferimento": "Art. 253.10"},
    {"domanda": "Come devono essere segnalati i ganci di traino?", "risposta": "Con una freccia di colore giallo, rosso o arancione.", "riferimento": "Art. 253.10"},

    # --- PROTEZIONI E PARATIE ---
    {"domanda": "Cosa deve proteggere la paratia antifiamma?", "risposta": "Deve impedire il passaggio di fiamme, fumo e liquidi dal motore/serbatoio all'abitacolo.", "riferimento": "Art. 253.15"},
    {"domanda": "I tubi dell'olio possono passare nell'abitacolo?", "risposta": "Solo se sono protetti da una blindatura metallica o conforme alle norme aeronautiche (no raccordi).", "riferimento": "Art. 253.9"},

    # --- VARIE SICUREZZA ---
    {"domanda": "È permesso l'uso di fari allo Xenon supplementari?", "risposta": "Sì, ma devono essere installati in modo sicuro e conformi al codice della strada.", "riferimento": "Art. 253.2"},
    {"domanda": "Cosa si intende per 'Sistema di ritenzione della testa' (FHR)?", "risposta": "Dispositivo (tipo HANS o Hybrid) per limitare il movimento della testa in caso di urto.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Qual è il diametro minimo del segnale della 'E' dell'estintore?", "risposta": "Almeno 10 cm.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Si possono usare estintori a schiuma (AFFF)?", "risposta": "Sì, se omologati FIA e inclusi nella Lista Tecnica n. 16.", "riferimento": "Art. 253.7.1"},
    {"domanda": "Qual è la sanzione se l'estintore è scarico o senza pressione?", "risposta": "Non conformità tecnica; può portare alla non partenza della vettura.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Le cinture devono avere un sistema di sblocco unico?", "risposta": "Sì, tutte le fibbie devono aprirsi con un unico movimento della mano.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Dove va posizionato il manometro dell'estintore?", "risposta": "In una posizione facilmente leggibile durante le verifiche tecniche.", "riferimento": "Art. 253.7.2"},
    {"domanda": "I fissaggi del sedile possono essere saldati alla scocca?", "risposta": "Sì, ma i supporti del sedile devono essere imbullonati a tali fissaggi.", "riferimento": "Art. 253.16"},
    {"domanda": "Qual è la forza minima che deve sopportare l'ancoraggio della cintura?", "risposta": "14.7 kN (circa 1500 kg).", "riferimento": "Art. 253.6.2"},
    {"domanda": "È obbligatorio il taglia-cinture a bordo?", "risposta": "Sì, due taglia-cinture devono essere a bordo, facilmente accessibili a pilota e copilota.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Lo staccabatteria deve spegnere il motore diesel?", "risposta": "Sì, deve tagliare l'alimentazione della pompa o il solenoide di arresto.", "riferimento": "Art. 253.13"},
    {"domanda": "Il cric può essere trasportato nell'abitacolo?", "risposta": "Sì, ma deve essere fissato solidamente per resistere a forti decelerazioni.", "riferimento": "Art. 253.2"},
    {"domanda": "Cosa deve essere applicato sulle parti metalliche dei sedili?", "risposta": "Nessuna modifica non autorizzata (fori, tagli) che ne comprometta la resistenza.", "riferimento": "Art. 253.16"},
    {"domanda": "Il sistema di estinzione automatico è obbligatorio in Gruppo N?", "risposta": "Dipende dal regolamento di campionato, ma l'Art. 253 ne definisce l'installazione se presente.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Si possono usare tubi freno in gomma originali?", "risposta": "L'Art. 253 raccomanda la sostituzione con tubi in treccia metallica per sicurezza.", "riferimento": "Art. 253.9"},
    {"domanda": "Qual è il colore obbligatorio per la 'E' sul segnale estintore?", "risposta": "Rosso.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Cosa succede se un sedile ha l'etichetta di omologazione illeggibile?", "risposta": "Il sedile viene considerato non conforme.", "riferimento": "Art. 253.16"}
]

# domande.py - Sezione Articolo 253 (Parte 2 di 3)

domande_253_parte2 = [
    # --- DEFINIZIONI E COSTRUZIONE ARMATURA ---
    {"domanda": "Quali sono i due modi in cui un'armatura di sicurezza può essere approvata?", "risposta": "Costruita secondo i disegni FIA dell'Art. 253-8 oppure Omologata/Certificata da una ASN o dalla FIA.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Cosa deve essere presentato ai commissari se l'armatura è omologata?", "risposta": "La copia autentica del documento di omologazione o del certificato approvato dalla ASN.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Definizione di 'Arco Principale' (Main Rollbar):", "risposta": "Struttura trasversale e verticale situata immediatamente dietro i sedili anteriori.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Definizione di 'Arco Anteriore' (Front Rollbar):", "risposta": "Struttura che segue i montanti del parabrezza e la parte superiore del parabrezza stesso.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Cosa si intende per 'Longherone Longitudinale'?", "risposta": "Tubo che unisce la parte superiore dell'arco anteriore a quella dell'arco principale.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Definizione di 'Rinforzo Posteriore' (Backstay):", "risposta": "Tubo che collega la parte superiore dell'arco principale verso la parte posteriore del telaio.", "riferimento": "Art. 253.8.2"},

    # --- MATERIALI E DIMENSIONI TUBI ---
    {"domanda": "Qual è il materiale obbligatorio per i tubi (se non omologata FIA)?", "risposta": "Acciaio al carbonio trafilato a freddo senza saldatura.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Resistenza minima alla trazione richiesta per l'acciaio:", "risposta": "350 N/mm².", "riferimento": "Art. 253.8.3"},
    {"domanda": "Dimensioni minime del tubo per l'Arco Principale (vetture < 2000cc omologate prima 2015):", "risposta": "45 x 2.5 mm o 50 x 2.0 mm.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Dimensioni minime del tubo per le altre parti dell'armatura (vetture < 2000cc):", "risposta": "38 x 2.5 mm o 40 x 2.0 mm.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Si possono usare tubi a sezione quadrata per l'armatura?", "risposta": "No, i tubi devono avere sezione circolare.", "riferimento": "Art. 253.8.3"},

    # --- GEOMETRIA E SALDATURE ---
    {"domanda": "Qual è il raggio minimo di curvatura per i tubi dell'armatura?", "risposta": "Almeno 3 volte il diametro del tubo.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Dove è vietato posizionare le saldature?", "risposta": "Nelle curve dei tubi (devono essere solo sui tratti rettilinei o nelle giunzioni).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Che tipo di saldatura è raccomandata?", "risposta": "Saldatura ad arco sotto gas inerte (MIG, MAG o TIG).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Le saldature devono essere continue?", "risposta": "Sì, devono essere eseguite su tutto il perimetro della giunzione del tubo.", "riferimento": "Art. 253.8.3"},

    # --- ELEMENTI DI RINFORZO OBBLIGATORI ---
    {"domanda": "Quanti rinforzi posteriori (Backstays) sono obbligatori?", "risposta": "Almeno due, collegati alla parte superiore dell'arco principale.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è l'angolo massimo ammesso tra il backstay e la verticale?", "risposta": "Almeno 30° rispetto alla verticale.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Il rinforzo diagonale è obbligatorio?", "risposta": "Sì, almeno uno nell'arco principale o tra i backstays.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è l'obbligo per i rinforzi delle porte (barre anti-intrusione)?", "risposta": "Almeno una barra longitudinale per lato (o due a X), secondo il tipo di gara.", "riferimento": "Art. 253.8.3"},
    {"domanda": "I rinforzi del tetto sono obbligatori?", "risposta": "Sì, per le vetture omologate dal 01.01.2005 (secondo disegni specifici).", "riferimento": "Art. 253.8.3"},

    # --- PIASTRE DI MONTAGGIO ---
    {"domanda": "Qual è la superficie minima delle piastre di rinforzo sulla scocca?", "risposta": "120 cm².", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è lo spessore minimo delle piastre di rinforzo?", "risposta": "3 mm.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Quanti bulloni sono necessari se l'armatura è smontabile?", "risposta": "Almeno 3 bulloni (minimo M8, qualità 8.8) per ogni piastra di fissaggio.", "riferimento": "Art. 253.8.3"},

    # --- IMBOTTITURE (IMPORTANTE) ---
    {"domanda": "Dove è obbligatoria l'imbottitura FIA 8857-2001 Tipo A?", "risposta": "In tutti i punti dove il casco del pilota/navigatore potrebbe urtare l'armatura.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Come deve essere fissata l'imbottitura di sicurezza?", "risposta": "In modo permanente, in modo che non si possa muovere rispetto al tubo.", "riferimento": "Art. 253.8.3"},

    # --- FORI E ISPEZIONI ---
    {"domanda": "È permesso forare i tubi dell'armatura?", "risposta": "Solo fori di ispezione (diametro max 5 mm) per permettere la verifica dello spessore.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Si possono far passare cavi elettrici dentro i tubi dell'armatura?", "risposta": "No, è vietato.", "riferimento": "Art. 253.8.3"},

    # --- COMPATIBILITÀ HANS / FHR ---
    {"domanda": "Qual è la larghezza richiesta per il tubo di fissaggio delle bretelle (HANS bar)?", "risposta": "Deve essere posizionato in modo che le bretelle abbiano l'angolo corretto (0° a -20°).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Il tubo trasversale per le cinture può essere smontabile?", "risposta": "Sì, se fissato con giunzioni omologate o conformi ai disegni FIA.", "riferimento": "Art. 253.8.3"},

    # --- PUNTI CRITICI DI VERIFICA ---
    {"domanda": "Cosa si controlla in una giunzione smontabile dell'armatura?", "risposta": "Che non ci siano deformazioni e che i bulloni siano serrati e di classe 8.8 o superiore.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Un'armatura con ruggine passante è accettabile?", "risposta": "No, compromette l'integrità strutturale e deve essere rifiutata.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Le piastre di rinforzo possono essere saldate?", "risposta": "Sì, la saldatura della piastra alla scocca è caldamente raccomandata.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è la distanza massima tra il tubo e la scocca (montante A)?", "risposta": "Deve seguire il più vicino possibile la carrozzeria (max 100 mm in punti specifici).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Si possono usare giunzioni a 'manicotto'?", "risposta": "Sì, ma devono essere conformi ai disegni FIA (es. Disegno 253-37 a 40).", "riferimento": "Art. 253.8.3"},
    {"domanda": "L'armatura può attraversare la paratia anteriore?", "risposta": "Sì, per collegarsi ai duomi delle sospensioni anteriori (se permesso dal gruppo).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Quanti rinforzi diagonali sono richiesti per le gare internazionali?", "risposta": "Due, a formare una X nell'arco principale o tra i backstays.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è lo spessore minimo richiesto per il materiale protettivo anti-intrusione sulle porte?", "risposta": "Dipende dal disegno, solitamente lo stesso diametro/spessore dei tubi secondari.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Si possono cromare i tubi dell'armatura?", "risposta": "No, è sconsigliato perché può innescare fragilità da idrogeno nell'acciaio.", "riferimento": "Art. 253.8.3"},
    {"domanda": "La placca di identificazione dell'armatura può essere un adesivo?", "risposta": "Solo se è di tipo auto-distruttibile (non asportabile).", "riferimento": "Art. 253.8.1"},
    {"domanda": "Un arco principale 'inclinato' è ammesso?", "risposta": "Sì, ma entro i limiti definiti dai disegni (vicino alla verticale).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è la funzione del 'fazzoletto di rinforzo' (Gusset)?", "risposta": "Aumentare la resistenza delle giunzioni tra i tubi (obbligatorio in alcuni punti).", "riferimento": "Art. 253.8.2"},
    {"domanda": "Dimensioni massime del fazzoletto di rinforzo:", "risposta": "Lati di lunghezza pari a 2-4 volte il diametro del tubo.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Quale deve essere lo spessore del fazzoletto di rinforzo?", "risposta": "Non inferiore allo spessore del tubo più sottile collegato.", "riferimento": "Art. 253.8.3"},
    {"domanda": "I sedili possono essere fissati direttamente all'armatura?", "risposta": "Sì, se previsto dal disegno dell'armatura omologata FIA.", "riferimento": "Art. 253.16"},
    {"domanda": "Cosa si intende per 'Semi-armatura'?", "risposta": "Struttura parziale (es. solo arco posteriore), non ammessa nei rally internazionali.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Qual è il diametro del foro per il bullone nelle giunzioni a forcella?", "risposta": "Minimo 12 mm.", "riferimento": "Art. 253.8.3"},
    {"domanda": "L'arco principale può avere delle giunzioni?", "risposta": "L'arco principale deve essere preferibilmente un pezzo unico senza giunzioni nei tratti critici.", "riferimento": "Art. 253.8.3"},
    {"domanda": "È ammesso l'uso di 'alluminio' per l'armatura di sicurezza?", "risposta": "Assolutamente NO, è vietato dagli anni '80.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Cosa deve fare il commissario se vede una crepa in una saldatura?", "risposta": "Dichiarare la vettura non conforme e pericolosa.", "riferimento": "Art. 253.1 / 253.8"}
]

# domande.py - Sezione Articolo 253 (Parte 3 di 3 - Completamento 150 domande)

domande_253_parte3 = [
    # --- SERBATOI DI SICUREZZA (FT3-1999, FT3.5-1999, FT5-1999) ---
    {"domanda": "Qual è la validità di un serbatoio di sicurezza FIA?", "risposta": "5 anni dalla data di fabbricazione.", "riferimento": "Art. 253.14.1"},
    {"domanda": "Di quanto può essere estesa la validità di un serbatoio FIA?", "risposta": "Di ulteriori 2 anni, esclusivamente dal costruttore del serbatoio.", "riferimento": "Art. 253.14.1"},
    {"domanda": "Cosa deve essere presente all'interno dei serbatoi per evitare lo sciacquio?", "risposta": "Spugna di sicurezza (foam) conforme alle specifiche FIA.", "riferimento": "Art. 253.14.2"},
    {"domanda": "Il serbatoio originale può essere mantenuto nei rally?", "risposta": "Sì, a meno che il regolamento specifico di gruppo non imponga un serbatoio FT3.", "riferimento": "Art. 253.14"},
    {"domanda": "Qual è il requisito per lo sfiato del serbatoio?", "risposta": "Deve essere dotato di una valvola di ribaltamento (roll-over valve) a chiusura automatica.", "riferimento": "Art. 253.14.2"},

    # --- SISTEMI A IDROGENO (NOVITÀ 2025) ---
    {"domanda": "Come devono essere segnalate le vetture a Idrogeno?", "risposta": "Con un adesivo specifico (rombo con bordo bianco e scritta 'H2') sui vetri laterali posteriori e sul tetto.", "riferimento": "Art. 253.19"},
    {"domanda": "Cosa deve fare il sistema in caso di rilevamento perdita di Idrogeno?", "risposta": "Attivare un allarme visivo e sonoro per il pilota e interrompere l'alimentazione.", "riferimento": "Art. 253.19.4"},
    {"domanda": "Qual è la funzione del TPRD nei sistemi a Idrogeno?", "risposta": "Dispositivo di scarico della pressione termica che rilascia il gas in modo sicuro in caso di incendio.", "riferimento": "Art. 253.19.3"},

    # --- VETRI E PROTEZIONI TRASPARENTI ---
    {"domanda": "È permesso l'uso del plexiglass per i vetri?", "risposta": "No, è ammesso solo il policarbonato (min. 3.8 mm) o il vetro stratificato.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Qual è l'obbligo per i vetri laterali anteriori se non sono in policarbonato?", "risposta": "Devono essere rivestiti internamente con pellicola anti-frantumazione trasparente.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Le reti per i finestrini (Window Nets) come devono essere fissate?", "risposta": "All'armatura di sicurezza, con sgancio rapido azionabile anche con i guanti.", "riferimento": "Art. 253.11"},

    # --- SISTEMI DI RITENUTA DELLA TESTA (FHR/HANS) ---
    {"domanda": "L'uso del sistema FHR (HANS/Hybrid) è obbligatorio?", "risposta": "Sì, per tutti i piloti e co-piloti nelle competizioni FIA e nazionali.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Quali standard FIA sono ammessi per il sistema FHR?", "risposta": "Standard FIA 8858-2002 e 8858-2010.", "riferimento": "Art. 253.6.1"},
    {"domanda": "È possibile usare il sistema FHR con cinture non omologate per esso?", "risposta": "No, le cinture devono essere esplicitamente conformi all'uso con FHR (8853-2016).", "riferimento": "Art. 253.6.1"},

    # --- PROTEZIONE SOTTOSCOCCA ---
    {"domanda": "È permessa la protezione del sottoscocca nei rally?", "risposta": "Sì, per proteggere il serbatoio, il motore e la trasmissione, ma non deve avere scopi aerodinamici.", "riferimento": "Art. 253.10"},
    {"domanda": "Di che materiale può essere la protezione sottoscocca?", "risposta": "Acciaio, alluminio o materiali compositi (se autorizzati dal gruppo).", "riferimento": "Art. 253.10"},

    # --- ABITACCOLO E SICUREZZA PASSEGGERI ---
    {"domanda": "Cosa deve coprire l'imbottitura FIA 8857-2001 Tipo A?", "risposta": "Tutti i tubi dell'armatura che possono essere urtati dal casco (zona tetto e montanti).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è il limite di tempo per l'evacuazione della vettura?", "risposta": "Il pilota e il navigatore devono poter uscire dai rispettivi lati in meno di 7 secondi.", "riferimento": "Art. 253.11 (Raccomandazione sicurezza)"},
    {"domanda": "I pannelli porta originali possono essere rimossi?", "risposta": "Sì, ma devono essere sostituiti con pannelli ininfiammabili e senza spigoli vivi.", "riferimento": "Art. 253.16"},

    # --- SPECIFICHE TECNICHE MINIME ---
    {"domanda": "Qual è la classe di resistenza dei bulloni di fissaggio delle cinture (se non d'origine)?", "risposta": "Grado 8.8 o superiore.", "riferimento": "Art. 253.6.2"},
    {"domanda": "Diametro minimo della vite di fissaggio dei sedili:", "risposta": "8 mm (solitamente M8 classe 8.8).", "riferimento": "Art. 253.16"},
    {"domanda": "Quante viti devono fissare ogni supporto del sedile alla scocca?", "risposta": "Almeno due per ogni supporto.", "riferimento": "Art. 253.16"},

    # --- ILLUMINAZIONE E SEGNALAZIONE ---
    {"domanda": "È obbligatoria la luce per la polvere (Dust Light) nei rally?", "risposta": "Sì, nei rally su terra, deve essere una luce rossa posteriore supplementare (min. 21W).", "riferimento": "Art. 253.10"},
    {"domanda": "Le luci di emergenza (Hazard) devono funzionare?", "risposta": "Sì, devono essere mantenute e funzionanti.", "riferimento": "Art. 253.2"},

    # --- FLUIDI E TUBAZIONI ---
    {"domanda": "Qual è la protezione richiesta per le tubazioni dei freni?", "risposta": "Devono essere protette contro i danni esterni (sassi, urti) se passano sotto la vettura.", "riferimento": "Art. 253.9"},
    {"domanda": "Il serbatoio dell'olio può stare nell'abitacolo?", "risposta": "Solo se è situato dietro i sedili e isolato da una paratia stagna.", "riferimento": "Art. 253.9"},

    # --- VERIFICHE E CONTROLLI ---
    {"domanda": "Cosa verifica un commissario sulla fibbia delle cinture?", "risposta": "Che non ci sia sporco, che il meccanismo di chiusura sia fluido e lo sblocco immediato.", "riferimento": "Art. 253.6.1"},
    {"domanda": "Cosa deve contenere il kit di primo soccorso?", "risposta": "Deve essere conforme alle prescrizioni della ASN o dell'Art. 253.", "riferimento": "Art. 253.10"},
    {"domanda": "Il triangolo di emergenza è obbligatorio nei rally?", "risposta": "Sì, devono essercene due a bordo.", "riferimento": "Art. 253.10"},

    # --- PUNTI EXTRA ---
    {"domanda": "Le staffe dei sedili possono avere fori di alleggerimento?", "risposta": "Solo se omologate dal costruttore del sedile.", "riferimento": "Art. 253.16"},
    {"domanda": "Si può usare il titanio per i fissaggi della sicurezza?", "risposta": "No, è generalmente vietato per viti e bulloni dell'armatura e dei sedili.", "riferimento": "Art. 253.1"},
    {"domanda": "Il sistema di estinzione può essere attivato via radio?", "risposta": "No, deve avere attivazione manuale meccanica o elettrica a bordo.", "riferimento": "Art. 253.7.2"},
    {"domanda": "Cosa succede se il piantone dello sterzo non ha il sistema di collassamento?", "risposta": "Deve essere conforme a quello originale di serie per garantire la sicurezza del pilota.", "riferimento": "Art. 253.10"},
    {"domanda": "L'abitacolo può avere parti in magnesio?", "risposta": "No, per l'alto rischio di incendio in caso di incidente.", "riferimento": "Art. 253.1"},
    {"domanda": "Il cronometro può essere fissato al roll-bar?", "risposta": "Sì, ma solo con fascette in plastica o velcro (niente fissaggi rigidi pericolosi).", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è il colore delle cinghie delle cinture?", "risposta": "Libero, ma l'omologazione FIA deve essere visibile e valida.", "riferimento": "Art. 253.6.1"},
    {"domanda": "I sedili possono essere montati su guide scorrevoli?", "risposta": "Solo se le guide sono quelle omologate FIA per quel sedile.", "riferimento": "Art. 253.16"},
    {"domanda": "È possibile usare l'estintore manuale per spegnere un principio d'incendio su un'altra vettura?", "risposta": "Sì, è un dovere sportivo e previsto dalle norme.", "riferimento": "Art. 253.7"},
    {"domanda": "Dove devono essere posizionate le etichette di omologazione dei sedili?", "risposta": "Sul lato esterno del sedile, facilmente accessibili per il controllo.", "riferimento": "Art. 253.16"},
    {"domanda": "Quanti punti di fissaggio deve avere il serbatoio FT3?", "risposta": "Tanti quanti ne prevede il costruttore del serbatoio per superare i test di decelerazione.", "riferimento": "Art. 253.14.3"},
    {"domanda": "Le imbottiture del roll-bar possono essere colorate?", "risposta": "Sì, solitamente sono nere o grigie, ma il colore non è regolamentato, la norma FIA sì.", "riferimento": "Art. 253.8.3"},
    {"domanda": "Qual è la sanzione per chi gareggia con cinture scadute?", "risposta": "Non superamento delle verifiche tecniche (mancata partenza).", "riferimento": "Art. 253.6"},
    {"domanda": "Lo staccabatteria esterno deve funzionare a motore acceso?", "risposta": "Sì, deve spegnere il motore immediatamente al momento dell'azionamento.", "riferimento": "Art. 253.13"},
    {"domanda": "Il parabrezza può essere sbeccato?", "risposta": "Se la sbeccatura compromette la visibilità o la resistenza, deve essere sostituito.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Le porte devono potersi aprire dall'esterno?", "risposta": "Sì, obbligatoriamente, sia la porta pilota che quella navigatore.", "riferimento": "Art. 253.11"},
    {"domanda": "Si possono usare 'falsi' tappi serbatoio per estetica?", "risposta": "No, ogni componente deve avere una funzione o essere rimosso.", "riferimento": "Art. 252.1.2 / 253"},
    {"domanda": "Cosa significa 'Omologazione scaduta' su un componente di sicurezza?", "risposta": "Che il pezzo non è più utilizzabile in gara, indipendentemente dalle sue condizioni estetiche.", "riferimento": "Art. 253.1"},
    {"domanda": "Il copilota deve avere lo stesso sedile del pilota?", "risposta": "Deve avere un sedile conforme allo stesso standard FIA del pilota.", "riferimento": "Art. 253.16"},
    {"domanda": "Il comando dell'estintore deve essere protetto?", "risposta": "Sì, contro l'azionamento accidentale (es. con una sicura o protezione).", "riferimento": "Art. 253.7.2"},
    {"domanda": "Qual è l'obbligo per il serbatoio carburante se spostato?", "risposta": "Deve essere isolato dall'abitacolo da una protezione stagna e ignifuga.", "riferimento": "Art. 253.14"}
]

# DATABASE COMPLETO ART. 253
domande_db_253 = domande_253_parte1 + domande_253_parte2 + domande_253_parte3

# domande.py - Sezione Specifica Articolo 253.8 (Versione 2016)

domande_253_8_2016 = [
    # --- GENERALITÀ E OMOLOGAZIONE ---
    {"domanda": "Secondo l'Art. 253.8.1, quali sono i due modi per approvare un'armatura di sicurezza?", "risposta": "Costruita secondo le esigenze FIA (Art. 253.8.2 e seguenti) oppure Omologata/Certificata da una ASN.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Quale documento deve essere presentato ai commissari se l'armatura è omologata?", "risposta": "Copia autentica del documento di omologazione o del certificato approvato dall'ASN.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Come deve essere identificata un'armatura omologata prodotta dal 01.01.2003?", "risposta": "Tramite una placca di identificazione non riproducibile né asportabile (incisione o adesivo auto-distruttibile).", "riferimento": "Art. 253.8.1"},
    {"domanda": "Cosa è vietato fare sull'armatura di sicurezza secondo le generalità?", "risposta": "È vietata qualsiasi modifica su un'armatura omologata o certificata.", "riferimento": "Art. 253.8.1"},

    # --- DEFINIZIONI GEOMETRICHE ---
    {"domanda": "Cos'è l'Arco Principale (Main Rollbar) secondo il 253.8.2?", "risposta": "Struttura trasversale e verticale situata immediatamente dietro i sedili anteriori.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Definizione di Arco Anteriore (Front Rollbar):", "risposta": "Struttura trasversale e verticale che segue i montanti del parabrezza e la parte superiore dello stesso.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Cosa si intende per 'Rinforzo Longitudinale'?", "risposta": "Tubo longitudinale che unisce la parte superiore dell'arco anteriore all'arco principale.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Cos'è un 'Rinforzo Posteriore' (Backstay)?", "risposta": "Tubo che collega la parte superiore dell'arco principale verso la parte posteriore della vettura.", "riferimento": "Art. 253.8.2"},
    {"domanda": "Cos'è il 'Fazzoletto di rinforzo' (Gusset)?", "risposta": "Rinforzo di una giunzione tra tubi tramite una piastra piegata in lamiera.", "riferimento": "Art. 253.8.2.m"},

    # --- SPECIFICHE DEI MATERIALI ---
    {"domanda": "Qual è il materiale richiesto per la costruzione dell'armatura?", "risposta": "Acciaio al carbonio trafilato a freddo senza saldatura (carbon steel).", "riferimento": "Art. 253.8.3.a"},
    {"domanda": "Qual è la resistenza minima alla trazione richiesta per l'acciaio?", "risposta": "350 N/mm².", "riferimento": "Art. 253.8.3.a"},
    {"domanda": "Perché si sconsiglia la cromatura dei tubi dell'armatura?", "risposta": "Perché può causare infragilimento da idrogeno nell'acciaio.", "riferimento": "Art. 253.8.3.a"},
    {"domanda": "Quali sono le dimensioni minime del tubo per l'Arco Principale (vetture <2000cc)?", "risposta": "45 x 2.5 mm o 50 x 2.0 mm.", "riferimento": "Art. 253.8.3.a"},
    {"domanda": "Quali sono le dimensioni minime per i tubi secondari (es. diagonali)?", "risposta": "38 x 2.5 mm o 40 x 2.0 mm.", "riferimento": "Art. 253.8.3.a"},

    # --- REGOLE DI COSTRUZIONE ---
    {"domanda": "Quante curve può avere un arco principale?", "risposta": "Deve essere realizzato con un numero minimo di curve (di solito 4).", "riferimento": "Art. 253.8.3.b"},
    {"domanda": "Qual è il raggio minimo di curvatura ammesso?", "risposta": "Almeno 3 volte il diametro esterno del tubo.", "riferimento": "Art. 253.8.3.b"},
    {"domanda": "Come devono essere le saldature?", "risposta": "Devono essere eseguite su tutto il perimetro del tubo e di buona qualità.", "riferimento": "Art. 253.8.3.b"},
    {"domanda": "È permesso l'uso di viteria di classe inferiore a 8.8?", "risposta": "No, tutti i bulloni devono essere di classe 8.8 o superiore e rispettare i diametri minimi.", "riferimento": "Art. 253.8.3.b"},

    # --- ELEMENTI STRUTTURALI SPECIFICI ---
    {"domanda": "Quanti rinforzi posteriori (Backstays) sono obbligatori?", "risposta": "Due, collegati alla sommità dell'arco principale.", "riferimento": "Art. 253.8.3.c"},
    {"domanda": "Qual è l'angolo minimo tra il backstay e la verticale?", "risposta": "Almeno 30°.", "riferimento": "Art. 253.8.3.c"},
    {"domanda": "Dove deve essere posizionato il rinforzo diagonale?", "risposta": "Nell'arco principale o tra i rinforzi posteriori (backstays).", "riferimento": "Art. 253.8.3.d"},
    {"domanda": "È obbligatorio il rinforzo del tetto per le vetture omologate dal 01.01.2005?", "risposta": "Sì, secondo i disegni 253-12, 13 o 14.", "riferimento": "Art. 253.8.3.g"},
    {"domanda": "Qual è lo spessore minimo richiesto per le piastre di rinforzo sulla scocca?", "risposta": "3 mm.", "riferimento": "Art. 253.8.3.k"},
    {"domanda": "Qual è la superficie minima delle piastre di rinforzo?", "risposta": "120 cm².", "riferimento": "Art. 253.8.3.k"},

    # --- IMBOTTITURA E SICUREZZA ---
    {"domanda": "Quale norma FIA deve rispettare l'imbottitura nelle zone di possibile contatto con il casco?", "risposta": "Norma FIA 8857-2001 tipo A (Lista Tecnica n. 23).", "riferimento": "Art. 253.8.3.5"},
    {"domanda": "Come deve essere fissata l'imbottitura al tubo?", "risposta": "In modo permanente, così che non possa muoversi sul tubo.", "riferimento": "Art. 253.8.3.5"},
    {"domanda": "Per i rinforzi del tetto, l'imbottitura 8857-2001 è obbligatoria?", "risposta": "Sì, secondo la modifica in vigore dal 01.01.2017.", "riferimento": "Art. 253.8.3.5"},

    # --- GIUNZIONI SMONTABILI E FORI ---
    {"domanda": "Si possono usare fori di ispezione nell'armatura?", "risposta": "Sì, un foro di diametro massimo 5 mm in un punto non critico per il controllo dello spessore.", "riferimento": "Art. 253.8.3.i"},
    {"domanda": "Le giunzioni smontabili sono ammesse nell'arco principale?", "risposta": "Sì, ma devono essere conformi ai disegni approvati (es. 253-37 a 253-40).", "riferimento": "Art. 253.8.3.j"},
    {"domanda": "Qual è il diametro minimo del bullone per una giunzione a manicotto (disegno 253-37)?", "risposta": "M8.", "riferimento": "Art. 253.8.3.j"},

    # --- PARTICOLARITÀ ---
    {"domanda": "Un'armatura può essere fissata ai punti di ancoraggio delle cinture?", "risposta": "No, non deve sostituire o interferire con i fissaggi originali delle cinture.", "riferimento": "Art. 253.8.1"},
    {"domanda": "Quanti bulloni minimi servono per fissare un'armatura smontabile alla scocca (per piastra)?", "risposta": "Almeno 3 bulloni.", "riferimento": "Art. 253.8.3.k"},
    {"domanda": "Le barre anti-intrusione delle porte sono obbligatorie in tutti i casi?", "risposta": "Sì, sono obbligatorie e devono rispettare i disegni specifici (es. X o barre parallele).", "riferimento": "Art. 253.8.3.e"},
    {"domanda": "Si possono far passare tubazioni all'interno dei tubi del roll-bar?", "risposta": "No, è assolutamente vietato far passare fluidi o cablaggi nell'armatura.", "riferimento": "Art. 253.8.3.i"},
    {"domanda": "Cosa indica il disegno 253-68 citato nel testo?", "risposta": "Le zone dell'armatura che richiedono obbligatoriamente l'imbottitura di protezione tipo A.", "riferimento": "Art. 253.8.3.5"}
]

# domande_254.py - Blocco 1 (1-50)

domande_254_blocco1 = [
    # --- 1. DEFINIZIONE E OMOLOGAZIONE ---
    {"domanda": "Qual è la definizione ufficiale di Gruppo N?", "risposta": "Vetture da turismo di grande produzione di serie.", "riferimento": "Art. 254.1"},
    {"domanda": "Quanti esemplari identici devono essere stati prodotti per l'omologazione?", "risposta": "Almeno 2500 esemplari in 12 mesi consecutivi.", "riferimento": "Art. 254.2"},
    {"domanda": "Le Varianti di Fornitura (VF) del Gruppo A sono valide per il Gruppo N?", "risposta": "Sì, sono ugualmente valide.", "riferimento": "Art. 254.2"},
    {"domanda": "Le Varianti di Produzione (VP) sono valide nel Gruppo N?", "risposta": "Sì, tutte le VP sono valide.", "riferimento": "Art. 254.2"},
    {"domanda": "Le Varianti Opzione (VO) del Gruppo A sono valide in Gruppo N?", "risposta": "No, salvo eccezioni specifiche come volano, cambio automatico, tetto apribile e sicurezza.", "riferimento": "Art. 254.2"},
    {"domanda": "Un volano VO del Gruppo A è ammesso in Gruppo N?", "risposta": "Solo se ha lo stesso diametro e peso dell'originale e se l'originale è in due parti.", "riferimento": "Art. 254.2"},
    {"domanda": "Le Varianti Kit (VK) sono ammesse nel Gruppo N?", "risposta": "No, non sono valide.", "riferimento": "Art. 254.2"},
    {"domanda": "Quanti posti deve avere minimamente la vettura omologata?", "risposta": "Almeno 4 posti.", "riferimento": "Art. 254.3"},

    # --- 2. PRESCRIZIONI GENERALI E PESI ---
    {"domanda": "Qual è il principio generale per le modifiche in Gruppo N?", "risposta": "Tutto ciò che non è espressamente autorizzato è vietato.", "riferimento": "Art. 254.4"},
    {"domanda": "È permesso aggiungere zavorra in Gruppo N?", "risposta": "No, l'aggiunta di zavorra è vietata.", "riferimento": "Art. 254.5.1"},
    {"domanda": "Cosa si intende per peso reale della vettura?", "risposta": "Peso a vuoto, senza equipaggio, attrezzi, cric o liquidi accessori, con max una ruota di scorta.", "riferimento": "Art. 254.5.1"},
    {"domanda": "Quali liquidi devono essere svuotati per la verifica del peso minimo?", "risposta": "Carburante, lavavetri, lavafari, raffreddamento freni e iniezione acqua.", "riferimento": "Art. 254.5.1"},
    {"domanda": "Nei rally, qual è il calcolo per il peso minimo totale?", "risposta": "Peso in fiche + 160 kg (corrispondente all'equipaggio).", "riferimento": "Art. 254.5.2"},

    # --- 3. MOTORE ---
    {"domanda": "Si possono rimuovere gli schermi in plastica nel vano motore?", "risposta": "Sì, se hanno solo funzione estetica.", "riferimento": "Art. 254.6.1.a"},
    {"domanda": "È permessa l'equilibratura delle parti in movimento del motore?", "risposta": "Sì, purché il pezzo originale rimanga identificabile.", "riferimento": "Art. 254.6.1.a"},
    {"domanda": "Si può modificare l'albero a camme?", "risposta": "No, deve essere originale e rispettare le alzate omologate.", "riferimento": "Art. 254.6.1.c"},
    {"domanda": "È permessa la rettifica della testata?", "risposta": "Sì, ma deve rispettare il rapporto di compressione e il volume minimo della camera di combustione.", "riferimento": "Art. 254.6.1.d"},
    {"domanda": "Il materiale della guarnizione della testata è libero?", "risposta": "Sì, materiale e spessore sono liberi.", "riferimento": "Art. 254.6.1.d"},
    {"domanda": "Si possono cambiare i pistoni?", "risposta": "No, devono essere quelli originali in tutto e per tutto.", "riferimento": "Art. 254.6.1.e"},
    {"domanda": "Si possono lucidare i condotti di aspirazione?", "risposta": "No, condotti di aspirazione e scarico devono rimanere originali.", "riferimento": "Art. 254.6.1.f"},
    {"domanda": "Il microprocessore della centralina (ECU) è libero?", "risposta": "Sì, ma deve mantenere il contenitore originale e i cablaggi originali.", "riferimento": "Art. 254.6.1.g"},
    {"domanda": "Si può aggiungere un sistema di acquisizione dati?", "risposta": "Sì, ma solo per monitoraggio; i sensori originali non possono essere sostituiti.", "riferimento": "Art. 254.6.1.g"},
    {"domanda": "Il sensore di giri può essere cambiato?", "risposta": "No, i sensori della centralina devono rimanere quelli originali.", "riferimento": "Art. 254.6.1.g"},
    {"domanda": "Si può cambiare l'elemento filtrante dell'aria?", "risposta": "Sì, ma la scatola filtro deve rimanere originale.", "riferimento": "Art. 254.6.1.h"},
    {"domanda": "Si può togliere il termostato del sistema di raffreddamento?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.1.i"},
    {"domanda": "I supporti motore sono liberi?", "risposta": "Il materiale è libero, ma la posizione e il numero dei supporti devono essere originali.", "riferimento": "Art. 254.6.1.m"},
    {"domanda": "Si può cambiare la puleggia dell'albero motore?", "risposta": "Solo se non è prevista una puleggia damper o se non aziona organi vitali.", "riferimento": "Art. 254.6.1"},
    {"domanda": "Si possono usare candele diverse?", "risposta": "Sì, marca e tipo sono liberi.", "riferimento": "Art. 254.6.1.l"},
    {"domanda": "La batteria è libera?", "risposta": "Sì, e può essere spostata nell'abitacolo secondo l'Art. 253.", "riferimento": "Art. 254.8.1"},

    # --- 4. SISTEMA DI SCARICO ---
    {"domanda": "Il collettore di scarico è libero?", "risposta": "No, deve rimanere originale.", "riferimento": "Art. 254.6.1.n"},
    {"domanda": "Cosa è libero nel sistema di scarico?", "risposta": "Tutto ciò che si trova dopo il primo componente di scarico (collettore).", "riferimento": "Art. 254.6.1.n"},
    {"domanda": "È permesso l'uso del catalizzatore?", "risposta": "Sì, e in molte gare è obbligatorio.", "riferimento": "Art. 254.6.1.n"},
    {"domanda": "Il diametro del tubo di scarico è libero dopo il collettore?", "risposta": "Sì, purché rispetti i limiti di rumore e le dimensioni del corpo vettura.", "riferimento": "Art. 254.6.1.n"},

    # --- 5. ALIMENTAZIONE E TURBO ---
    {"domanda": "Si può cambiare la pompa del carburante?", "risposta": "Sì, a condizione che la portata sia simile e non cambi il principio di funzionamento.", "riferimento": "Art. 254.6.1.p"},
    {"domanda": "Il regolatore di pressione carburante è libero?", "risposta": "Sì, è libero.", "riferimento": "Art. 254.6.1.p"},
    {"domanda": "Si può modificare la pressione di sovralimentazione del turbo?", "risposta": "Sì, agendo sulla centralina o sulla valvola wastegate originale.", "riferimento": "Art. 254.6.1.q"},
    {"domanda": "La flangia del turbo (restittore) è obbligatoria?", "risposta": "Sì, secondo il diametro previsto dal regolamento specifico per la classe.", "riferimento": "Art. 254.6.1.q"},
    {"domanda": "Si può cambiare l'intercooler?", "risposta": "No, deve rimanere originale (salvo VO omologata).", "riferimento": "Art. 254.6.1.q"},
    {"domanda": "Si può aggiungere un sistema di iniezione d'acqua sul turbo?", "risposta": "Solo se omologato dal costruttore sulla fiche.", "riferimento": "Art. 254.6.1.q"},
    {"domanda": "I manicotti del turbo possono essere sostituiti?", "risposta": "Sì, con manicotti di materiale diverso (es. silicone).", "riferimento": "Art. 254.6.1.q"},
    {"domanda": "La valvola Pop-Off può essere cambiata?", "risposta": "Solo se la vettura originale ne è dotata e se la nuova mantiene la stessa funzione.", "riferimento": "Art. 254.6.1.q"},

    # --- 6. VARIE MOTORE ---
    {"domanda": "Si può asportare il compressore dell'aria condizionata?", "risposta": "Sì, è permesso rimuoverlo.", "riferimento": "Art. 254.6.1.o"},
    {"domanda": "Le cinghie dei servizi sono libere?", "risposta": "Sì, marca e materiale sono liberi.", "riferimento": "Art. 254.6.1.o"},
    {"domanda": "È possibile spostare il radiatore dell'olio?", "risposta": "No, deve rimanere nella posizione originale.", "riferimento": "Art. 254.6.1.i"},
    {"domanda": "Si possono cambiare i radiatori del cambio?", "risposta": "No, a meno che non siano omologati come VO.", "riferimento": "Art. 254.6.2.e"},
    {"domanda": "L'albero motore può essere rettificato?", "risposta": "Sì, ma solo per ripristinare le tolleranze di serie.", "riferimento": "Art. 254.6.1.a"},
    {"domanda": "I cuscinetti di banco e biella sono liberi?", "risposta": "Sì, ma devono mantenere le dimensioni originali.", "riferimento": "Art. 254.6.1.a"},
    {"domanda": "Si possono lucidare le bielle?", "risposta": "Solo per l'equilibratura, ma non devono essere alleggerite strutturalmente.", "riferimento": "Art. 254.6.1.a"},
    {"domanda": "Si può rimuovere il sistema di ricircolo gas di scarico (EGR)?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.1.g"},
    {"domanda": "Si può rimuovere il motorino d'avviamento?", "risposta": "No, deve essere presente e funzionante.", "riferimento": "Art. 254.8.1"}
]

# domande_254.py - Blocco 2 (51-100)

domande_254_blocco2 = [
    # --- 7. FRIZIONE E TRASMISSIONE ---
    {"domanda": "Il disco della frizione è libero in Gruppo N?", "risposta": "Sì, a condizione che il numero dei dischi rimanga quello originale.", "riferimento": "Art. 254.6.2.a"},
    {"domanda": "Si può sostituire il meccanismo dello spingidisco della frizione?", "risposta": "No, deve essere il pezzo d'origine (o un pezzo identico).", "riferimento": "Art. 254.6.2.a"},
    {"domanda": "È permesso l'uso di una frizione in carbonio?", "risposta": "No, se non è quella prevista d'origine.", "riferimento": "Art. 254.6.2.a"},
    {"domanda": "Si possono cambiare i rapporti del cambio di velocità?", "risposta": "No, i rapporti e il numero di marce devono restare quelli omologati.", "riferimento": "Art. 254.6.2.b"},
    {"domanda": "È possibile modificare la griglia di selezione delle marce?", "risposta": "No, deve rimanere quella originale.", "riferimento": "Art. 254.6.2.b"},
    {"domanda": "Si possono usare ingranaggi a innesti frontali?", "risposta": "Solo se omologati esplicitamente in una variante VO.", "riferimento": "Art. 254.6.2.b"},
    {"domanda": "Il sistema di lubrificazione interna del cambio può essere modificato?", "risposta": "No, deve rimanere originale.", "riferimento": "Art. 254.6.2.b"},
    {"domanda": "Si può cambiare il rapporto finale (coppia conica)?", "risposta": "No, deve essere quello indicato nella fiche di omologazione.", "riferimento": "Art. 254.6.2.b"},
    {"domanda": "È ammesso l'uso di differenziali autobloccanti?", "risposta": "Sì, a condizione che siano di tipo meccanico a dischi o a ingranaggi e alloggiati nella scatola originale.", "riferimento": "Art. 254.6.2.c"},
    {"domanda": "Si può aggiungere un sistema di raffreddamento per il differenziale?", "risposta": "Solo se omologato come variante VO.", "riferimento": "Art. 254.6.2.e"},
    {"domanda": "I semiassi possono essere sostituiti con altri più resistenti?", "risposta": "No, devono essere originali (o identici all'origine).", "riferimento": "Art. 254.6.2.d"},

    # --- 8. SOSPENSIONI ---
    {"domanda": "Le molle delle sospensioni possono essere sostituite?", "risposta": "Sì, il materiale e la durezza sono liberi, ma devono essere del tipo originale (es. elicoidale).", "riferimento": "Art. 254.6.3.a"},
    {"domanda": "Si può modificare l'altezza da terra della vettura?", "risposta": "Sì, tramite la sostituzione delle molle.", "riferimento": "Art. 254.6.3.a"},
    {"domanda": "L'ammortizzatore deve mantenere gli attacchi originali?", "risposta": "Sì, i punti di fissaggio alla scocca e al mozzo devono restare originali.", "riferimento": "Art. 254.6.3.b"},
    {"domanda": "È ammesso un ammortizzatore con serbatoio di gas separato?", "risposta": "Sì, a condizione che non sia a controllo elettronico.", "riferimento": "Art. 254.6.3.b"},
    {"domanda": "Quante regolazioni esterne può avere al massimo un ammortizzatore?", "risposta": "Al massimo due regolazioni (estensione e compressione).", "riferimento": "Art. 254.6.3.b"},
    {"domanda": "Si possono usare ammortizzatori a stelo rovesciato?", "risposta": "Sì, se non modificano i punti di ancoraggio.", "riferimento": "Art. 254.6.3.b"},
    {"domanda": "Si può cambiare la barra antirollio?", "risposta": "Solo se omologata in una variante o se originale; non può essere scollegata se non previsto.", "riferimento": "Art. 254.6.3"},
    {"domanda": "I giunti elastici (silent-block) delle sospensioni sono liberi?", "risposta": "Il materiale è libero (es. Teflon, Powerflex), ma devono mantenere la forma e la posizione originale.", "riferimento": "Art. 254.6.3.c"},
    {"domanda": "È permesso l'uso di giunti Uniball nelle sospensioni?", "risposta": "No, a meno che non siano omologati o presenti d'origine.", "riferimento": "Art. 254.6.3.c"},
    {"domanda": "Si può modificare il braccio della sospensione per regolare il camber?", "risposta": "No, il braccio deve restare originale; la regolazione è permessa solo se prevista d'origine.", "riferimento": "Art. 254.6.3"},

    # --- 9. FRENI ---
    {"domanda": "Le pastiglie dei freni sono libere?", "risposta": "Sì, materiale e marca sono liberi.", "riferimento": "Art. 254.6.4.a"},
    {"domanda": "Si possono sostituire i dischi freno con altri di diametro maggiore?", "risposta": "No, il diametro e lo spessore devono essere quelli omologati.", "riferimento": "Art. 254.6.4"},
    {"domanda": "È permesso l'uso di dischi freno in materiale composito (ceramici)?", "risposta": "No, sono vietati (Art. 252.10).", "riferimento": "Art. 254.6.4"},
    {"domanda": "Si possono forare o baffare i dischi freno?", "risposta": "Solo se sono omologati con tali lavorazioni.", "riferimento": "Art. 254.6.4"},
    {"domanda": "I tubi dei freni possono essere sostituiti?", "risposta": "Sì, con tubi di tipo aeronautico (treccia metallica).", "riferimento": "Art. 254.6.4.b"},
    {"domanda": "Si può installare un correttore di frenata nell'abitacolo?", "risposta": "Solo se la vettura non ha l'ABS funzionante e se omologato.", "riferimento": "Art. 254.6.4"},
    {"domanda": "È possibile rimuovere l'ABS?", "risposta": "Sì, è permesso disattivarlo o rimuoverlo.", "riferimento": "Art. 254.6.4.c"},
    {"domanda": "Si possono aggiungere delle prese d'aria per il raffreddamento dei freni?", "risposta": "Sì, ma solo se si utilizzano le aperture esistenti nel paraurti originale (es. fori fendinebbia).", "riferimento": "Art. 254.6.4.d"},
    {"domanda": "I carter di protezione dei dischi (parapolvere) possono essere rimossi?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.4.d"},
    {"domanda": "Il freno a mano può essere modificato in idraulico?", "risposta": "Sì, ma deve essere mantenuto il sistema di bloccaggio meccanico per lo stazionamento (se richiesto).", "riferimento": "Art. 254.6.4"},

    # --- 10. STERZO ---
    {"domanda": "Il rapporto della scatola dello sterzo può essere cambiato?", "risposta": "No, deve rimanere quello originale.", "riferimento": "Art. 254.6.5"},
    {"domanda": "Si può aggiungere un radiatore per l'olio del servosterzo?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.5"},
    {"domanda": "Il bloccasterzo deve essere rimosso?", "risposta": "Sì, deve essere reso inefficiente per motivi di sicurezza.", "riferimento": "Art. 254.6.5"},

    # --- 11. RUOTE E PNEUMATICI ---
    {"domanda": "I bulloni delle ruote possono essere sostituiti con prigionieri e dadi?", "risposta": "Sì, è esplicitamente permesso.", "riferimento": "Art. 254.7.4"},
    {"domanda": "Qual è la dimensione massima dei cerchi per rally su terra?", "risposta": "7 pollici x 15 pollici.", "riferimento": "Art. 254.7.4"},
    {"domanda": "Qual è il peso minimo di un cerchio 7x15 non in alluminio fuso?", "risposta": "8.6 kg.", "riferimento": "Art. 254.7.4"},
    {"domanda": "Qual è la dimensione massima dei cerchi per rally su asfalto?", "risposta": "8 pollici x 18 pollici.", "riferimento": "Art. 254.7.4"},
    {"domanda": "Qual è il peso minimo di un cerchio 8x18 per asfalto?", "risposta": "8.9 kg.", "riferimento": "Art. 254.7.4"},
    {"domanda": "Si possono aggiungere estrattori d'aria (ventoline) sulle ruote?", "risposta": "No, sono vietati.", "riferimento": "Art. 254.7.4"},
    {"domanda": "La ruota di scorta può essere fissata nell'abitacolo?", "risposta": "Sì, purché sia fissata solidamente e non nell'area di sicurezza dell'equipaggio.", "riferimento": "Art. 254.7.4"},

    # --- 12. CARROZZERIA ESTERNA ---
    {"domanda": "Si possono montare dei paraspruzzi alle ruote?", "risposta": "Sì, e nei rally su terra sono spesso obbligatori.", "riferimento": "Art. 254.7.1.a"},
    {"domanda": "Si può rinforzare la scocca tramite saldatura?", "risposta": "Sì, è permesso risaldare le giunzioni della scocca d'origine.", "riferimento": "Art. 254.7.1.b"},
    {"domanda": "È possibile aggiungere piastre di rinforzo alla scocca?", "risposta": "Sì, a condizione che seguano la forma originale e non creino scatolati chiusi.", "riferimento": "Art. 254.7.1.b"},
    {"domanda": "Il cofano può essere fissato con ganci esterni?", "risposta": "Sì, e il sistema di chiusura originale deve essere rimosso o reso inefficiente.", "riferimento": "Art. 254.7.1.c"},
    {"domanda": "Si possono sostituire i parafanghi con altri in vetroresina?", "risposta": "No, devono restare del materiale originale (metallo).", "riferimento": "Art. 254.7.1"},
    {"domanda": "I paraurti possono essere tagliati per favorire il passaggio dello scarico?", "risposta": "Sì, ma solo per lo stretto necessario al passaggio del tubo.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Le protezioni sottoscocca (paracoppa) sono permesse?", "risposta": "Sì, sono permesse per proteggere gli organi meccanici.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Si possono installare specchietti retrovisori non originali?", "risposta": "Sì, purché garantiscano la visibilità prevista e siano sicuri.", "riferimento": "Art. 254.7.1"}
]

# domande_254.py - Blocco 3 (101-150)

domande_254_blocco3 = [
    # --- 13. CARROZZERIA INTERNA E ABITACCOLO ---
    {"domanda": "I sedili anteriori possono essere sostituiti?", "risposta": "Sì, devono essere sostituiti con sedili omologati FIA (Art. 253.16).", "riferimento": "Art. 254.7.3"},
    {"domanda": "Cosa è obbligatorio fare con i sedili posteriori?", "risposta": "Devono essere rimossi, insieme ai loro supporti e accessori.", "riferimento": "Art. 254.7.3"},
    {"domanda": "I pannelli delle porte possono essere rimossi?", "risposta": "Sì, ma devono essere sostituiti con pannelli ininfiammabili (metallo, policarbonato, carbonio/kevlar).", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si può rimuovere il materiale insonorizzante dall'abitacolo?", "risposta": "Sì, è permesso rimuovere il materiale isolante e insonorizzante interno.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Il cruscotto (dashboard) deve essere mantenuto?", "risposta": "Sì, la forma originale deve essere mantenuta, ma può essere modificata per il passaggio del roll-bar.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si possono aggiungere strumenti di misura supplementari?", "risposta": "Sì, a condizione che la loro installazione non sia pericolosa.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Il sistema di riscaldamento deve essere mantenuto?", "risposta": "Sì, deve essere mantenuto e funzionante (per lo sbrinamento del parabrezza).", "riferimento": "Art. 254.7.3"},
    {"domanda": "È permesso rimuovere il meccanismo alzacristalli?", "risposta": "No, i vetri devono poter essere aperti e chiusi normalmente, salvo specifiche diverse.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si può sostituire la consolle centrale?", "risposta": "Sì, a condizione che non contenga elementi meccanici vitali non spostabili.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si può rimuovere la moquette e il cielo del tetto?", "risposta": "Sì, è permesso rimuoverli.", "riferimento": "Art. 254.7.3"},
    {"domanda": "La cappelliera posteriore può essere rimossa?", "risposta": "Sì, è permesso rimuoverla.", "riferimento": "Art. 254.7.3"},
    {"domanda": "È possibile sostituire le cinture di sicurezza originali?", "risposta": "Sì, devono essere sostituite con cinture omologate FIA 8853-2016.", "riferimento": "Art. 254.7.3"},

    # --- 14. IMPIANTO ELETTRICO ---
    {"domanda": "Si può cambiare il cablaggio elettrico della vettura?", "risposta": "No, il cablaggio deve rimanere sostanzialmente quello originale (salvo modifiche per ECU).", "riferimento": "Art. 254.8.1"},
    {"domanda": "La batteria può essere spostata?", "risposta": "Sì, e se spostata nell'abitacolo deve essere in un contenitore stagno.", "riferimento": "Art. 254.8.1"},
    {"domanda": "È possibile utilizzare una batteria più leggera (es. Litio)?", "risposta": "Sì, tipo e capacità della batteria sono liberi.", "riferimento": "Art. 254.8.1"},
    {"domanda": "Si può sostituire l'alternatore con uno di marca diversa?", "risposta": "Sì, ma deve mantenere la posizione e il sistema di azionamento originale.", "riferimento": "Art. 254.8.1"},
    {"domanda": "Si possono aggiungere dei relè supplementari all'impianto?", "risposta": "Sì, per proteggere circuiti aggiuntivi (es. fari supplementari).", "riferimento": "Art. 254.8.1"},
    {"domanda": "I fusibili possono essere sostituiti con interruttori magnetotermici?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.8.1"},

    # --- 15. ILLUMINAZIONE ---
    {"domanda": "È permesso sostituire i proiettori principali?", "risposta": "No, i fari originali devono essere mantenuti e funzionanti.", "riferimento": "Art. 254.8.2"},
    {"domanda": "Quanti fari supplementari si possono montare nei rally?", "risposta": "Massimo 8 fari in totale (inclusi quelli di serie), salvo regolamenti di gara.", "riferimento": "Art. 254.8.2"},
    {"domanda": "Si può cambiare il colore della luce dei fari anteriori?", "risposta": "Solo se conforme al codice della strada (bianco o giallo).", "riferimento": "Art. 254.8.2"},
    {"domanda": "Le luci posteriori devono essere originali?", "risposta": "Sì, devono essere mantenute e funzionanti.", "riferimento": "Art. 254.8.2"},

    # --- 16. DETTAGLI TECNICI MINUZIOSI ---
    {"domanda": "Si può rimuovere il sistema di chiusura centralizzata?", "risposta": "Sì, è permesso rimuoverlo o disattivarlo.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si possono sostituire le spazzole tergicristallo?", "risposta": "Sì, sono libere.", "riferimento": "Art. 254.8.3"},
    {"domanda": "Il serbatoio lavavetri può essere spostato?", "risposta": "Sì, all'interno dell'abitacolo o nel vano bagagli.", "riferimento": "Art. 254.8.3"},
    {"domanda": "Si può cambiare il clacson?", "risposta": "Sì, ma deve essere presente e udibile.", "riferimento": "Art. 254.8.4"},
    {"domanda": "Le boccole della leva del cambio possono essere cambiate?", "risposta": "Sì, con boccole di materiale più rigido.", "riferimento": "Art. 254.6.2"},
    {"domanda": "Si può aggiungere un supporto per il piede del navigatore?", "risposta": "Sì, è permesso e raccomandato.", "riferimento": "Art. 254.7.3"},
    {"domanda": "I tubi dell'acqua possono essere sostituiti con tubi in silicone?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.1.i"},
    {"domanda": "Si può asportare il cric originale?", "risposta": "Sì, e può essere sostituito con uno da competizione fissato a bordo.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Si possono aggiungere dei fori per il cavalletto (tripod jack) nel sottoporta?", "risposta": "Sì, se omologati o necessari per il sollevamento rapido.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Le protezioni dei passaruota in plastica possono essere rimosse?", "risposta": "Sì, è permesso rimuovere i parasassi interni in plastica.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Si può cambiare il tappo del serbatoio?", "risposta": "No, deve rimanere quello originale (salvo serbatoio FT3).", "riferimento": "Art. 254.6.1.p"},
    {"domanda": "È permesso l'uso di un serbatoio supplementare?", "risposta": "No, in Gruppo N è vietato aggiungerne.", "riferimento": "Art. 254.6.1.p"},
    {"domanda": "Si può verniciare l'interno dell'abitacolo?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.7.3"},
    {"domanda": "Il materiale del pomello del cambio è libero?", "risposta": "Sì, è libero.", "riferimento": "Art. 254.6.2"},
    {"domanda": "Si può forare il pedale del freno per alleggerirlo?", "risposta": "No, è vietato modificare strutturalmente i pedali.", "riferimento": "Art. 254.6.4"},
    {"domanda": "Si possono installare vetri in policarbonato (Lexan)?", "risposta": "Solo i vetri laterali e posteriori, a condizione che abbiano lo spessore minimo richiesto.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Il parabrezza può essere in policarbonato?", "risposta": "No, deve essere obbligatoriamente in vetro stratificato.", "riferimento": "Art. 254.7.1"},
    {"domanda": "Si può rimuovere la ruota di scorta durante una PS?", "risposta": "No, deve essere sempre presente se dichiarata alla pesata.", "riferimento": "Art. 254.5.1"},
    {"domanda": "I tubi dell'olio possono passare nell'abitacolo?", "risposta": "Solo se protetti da una blindatura metallica o conforme aeronautica.", "riferimento": "Art. 254.6.1.i"},
    {"domanda": "Si può cambiare la bobina d'accensione?", "risposta": "No, deve essere originale (salvo VO).", "riferimento": "Art. 254.6.1.g"},
    {"domanda": "Si possono sostituire i bulloni del motore con bulloni in titanio?", "risposta": "No, il materiale deve rimanere quello ferroso originale.", "riferimento": "Art. 254.4"},
    {"domanda": "Si può modificare il leveraggio dello sterzo?", "risposta": "No, deve rimanere originale.", "riferimento": "Art. 254.6.5"},
    {"domanda": "Il sistema di iniezione deve essere quello originale?", "risposta": "Sì, inclusi iniettori e corpo farfallato.", "riferimento": "Art. 254.6.1.p"},
    {"domanda": "Si può montare una barra duomi anteriore?", "risposta": "Sì, è permesso montarla tra i duomi delle sospensioni.", "riferimento": "Art. 254.6.3"},
    {"domanda": "Si può montare una barra duomi posteriore?", "risposta": "Sì, è permesso.", "riferimento": "Art. 254.6.3"},
    {"domanda": "Il radiatore dell'aria condizionata può essere rimosso?", "risposta": "Sì, insieme a tutto il sistema AC.", "riferimento": "Art. 254.6.1.o"},
    {"domanda": "I supporti della marmitta sono liberi?", "risposta": "Sì, sono liberi.", "riferimento": "Art. 254.6.1.n"},
    {"domanda": "Qual è la sanzione per una modifica non autorizzata in Gruppo N?", "risposta": "Squalifica o non conformità tecnica ai sensi del RSN.", "riferimento": "Art. 254.4"}
]

# Unione finale
domande_db_254 = domande_254_blocco1 + domande_254_blocco2 + domande_254_blocco3

# domande_255.py - Blocco 1 (1-50)

domande_255_blocco1 = [
    # --- 1. DEFINIZIONE E OMOLOGAZIONE ---
    {"domanda": "Qual è la definizione di vettura di Gruppo A?", "risposta": "Vetture da turismo di grande produzione.", "riferimento": "Art. 255.1"},
    {"domanda": "Quanti esemplari devono essere stati prodotti per l'omologazione in Gruppo A?", "risposta": "Almeno 2500 esemplari identici in 12 mesi consecutivi.", "riferimento": "Art. 255.2"},
    {"domanda": "Le omologazioni del Gruppo N sono valide per il Gruppo A?", "risposta": "Sì, tutte le omologazioni valide per il Gruppo N lo sono anche per il Gruppo A.", "riferimento": "Art. 255.2"},
    {"domanda": "Qual è il limite superiore per le caratteristiche di una Gruppo A nei rally?", "risposta": "Devono avere dimensioni o caratteristiche inferiori o uguali a quelle di una World Rally Car (WRC).", "riferimento": "Art. 255.2"},
    {"domanda": "Quanti posti minimi deve avere una vettura di Gruppo A?", "risposta": "Almeno 4 posti.", "riferimento": "Art. 255.3"},

    # --- 2. PESI ---
    {"domanda": "Come viene determinato il peso minimo in Gruppo A?", "risposta": "In funzione della cilindrata reale della vettura (con coefficiente 1.7 per i motori sovralimentati).", "riferimento": "Art. 255.4.1"},
    {"domanda": "Qual è il peso minimo per una vettura con cilindrata corretta fino a 1600cc?", "risposta": "920 kg.", "riferimento": "Art. 255.4.1"},
    {"domanda": "Qual è il peso minimo per una vettura con cilindrata corretta fino a 2000cc?", "risposta": "1080 kg.", "riferimento": "Art. 255.4.1"},
    {"domanda": "È ammesso l'uso della zavorra in Gruppo A?", "risposta": "Sì, per raggiungere il peso minimo, purché sia fissata con attrezzi e visibile (piastre solide).", "riferimento": "Art. 255.4.2"},
    {"domanda": "Dove deve essere fissata la zavorra?", "risposta": "Sul pavimento dell'abitacolo, in posizione visibile ai commissari.", "riferimento": "Art. 255.4.2"},

    # --- 3. MOTORE: MECCANICA ---
    {"domanda": "Il blocco motore (basamento) può essere sostituito?", "risposta": "No, deve essere quello originale omologato.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "È permesso l'alesaggio dei cilindri?", "risposta": "Sì, fino al limite della classe di cilindrata, ma senza superare il limite indicato in fiche.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Si possono camiciare i cilindri?", "risposta": "Sì, è permesso l'inserimento di camicie riportate.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "L'albero motore è libero?", "risposta": "No, deve essere originale o omologato come variante (VO).", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Si può alleggerire l'albero motore?", "risposta": "Sì, tramite lavorazione meccanica, ma deve rimanere identificabile come l'originale.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Le bielle sono libere?", "risposta": "No, devono essere originali o omologate (VO), ma l'equilibratura e la lucidatura sono libere.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "I pistoni sono liberi?", "risposta": "Sì, in Gruppo A i pistoni sono liberi (forma, materiale, numero di segmenti).", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "La testata può essere lavorata?", "risposta": "Sì, i condotti possono essere modificati tramite asportazione di materiale (lucidatura e allargamento).", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "È permesso l'apporto di materiale (saldatura) nei condotti della testata?", "risposta": "No, è permessa solo l'asportazione di materiale.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Le valvole sono libere?", "risposta": "Sì, sono libere, ma devono mantenere il numero originale.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Si può cambiare l'angolo tra le valvole?", "risposta": "No, la disposizione originale delle valvole deve essere mantenuta.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Le molle delle valvole e i piattelli sono liberi?", "risposta": "Sì, sono liberi.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "L'albero a camme è libero?", "risposta": "Sì, in Gruppo A l'alzata e il profilo delle camme sono liberi.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Il sistema di azionamento delle valvole (es. bicchierini) è libero?", "risposta": "Sì, ma deve essere mantenuto il principio di funzionamento originale (es. da idraulico a meccanico è permesso).", "riferimento": "Art. 255.5.1.a"},

    # --- 4. ASPIRAZIONE E SCARICO ---
    {"domanda": "Il collettore di aspirazione è libero?", "risposta": "No, deve essere originale o omologato come VO.", "riferimento": "Art. 255.5.1.b"},
    {"domanda": "Il corpo farfallato è libero?", "risposta": "No, deve essere originale o omologato.", "riferimento": "Art. 255.5.1.b"},
    {"domanda": "È permesso modificare la scatola filtro aria?", "risposta": "Sì, l'intero sistema di aspirazione a monte del collettore/corpo farfallato è libero.", "riferimento": "Art. 255.5.1.b"},
    {"domanda": "Il collettore di scarico è libero?", "risposta": "Sì, in Gruppo A il collettore di scarico è libero.", "riferimento": "Art. 255.5.1.c"},
    {"domanda": "La linea di scarico è libera?", "risposta": "Sì, ma deve rispettare i limiti fonometrici e l'uscita deve essere nella posizione originale.", "riferimento": "Art. 255.5.1.c"},

    # --- 5. SOVRALIMENTAZIONE (TURBO) ---
    {"domanda": "Il turbocompressore è libero?", "risposta": "No, deve essere quello originale o omologato (VO).", "riferimento": "Art. 255.5.1.d"},
    {"domanda": "Si può lavorare la carcassa del turbo?", "risposta": "Solo per l'installazione della flangia (restrittore).", "riferimento": "Art. 255.5.1.d"},
    {"domanda": "L'intercooler è libero?", "risposta": "Sì, a patto che non richieda modifiche alla carrozzeria esterna non autorizzate.", "riferimento": "Art. 255.5.1.d"},
    {"domanda": "Il restrittore (flangia) deve essere piombabile?", "risposta": "Sì, deve permettere l'apposizione di sigilli da parte dei commissari.", "riferimento": "Art. 255.5.1.d"},

    # --- 6. ALIMENTAZIONE E ACCENSIONE ---
    {"domanda": "Il sistema di iniezione è libero?", "risposta": "I componenti (pompe, iniettori, regolatori) sono liberi, ma il principio (es. elettronico/meccanico) deve restare originale.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "La centralina elettronica (ECU) è libera?", "risposta": "Sì, in Gruppo A è totalmente libera.", "riferimento": "Art. 255.5.1.h"},
    {"domanda": "Si possono aggiungere iniettori supplementari?", "risposta": "No, a meno che non siano omologati.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "Il serbatoio carburante può essere sostituito?", "risposta": "Sì, con un serbatoio di sicurezza FT3 omologato FIA.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "Si possono cambiare le candele e le bobine?", "risposta": "Sì, sono libere.", "riferimento": "Art. 255.5.1.h"},

    # --- 7. LUBRIFICAZIONE E RAFFREDDAMENTO ---
    {"domanda": "Il radiatore dell'acqua è libero?", "risposta": "Sì, a condizione di non modificare la carrozzeria esterna.", "riferimento": "Art. 255.5.1.f"},
    {"domanda": "È permesso il carter secco (dry sump)?", "risposta": "Solo se omologato come variante VO.", "riferimento": "Art. 255.5.1.g"},
    {"domanda": "Si può aggiungere un radiatore dell'olio?", "risposta": "Sì, è libero.", "riferimento": "Art. 255.5.1.g"},
    {"domanda": "Si può modificare la coppa dell'olio?", "risposta": "Sì, è libera.", "riferimento": "Art. 255.5.1.g"},

    # --- 8. ACCESSORI MOTORE ---
    {"domanda": "I supporti motore sono liberi?", "risposta": "Sì, ma devono mantenere la posizione e l'inclinazione originale del motore.", "riferimento": "Art. 255.5.1.i"},
    {"domanda": "Il volano motore è libero?", "risposta": "Sì, materiale e peso sono liberi.", "riferimento": "Art. 255.5.1.i"},
    {"domanda": "Si può asportare il compressore dell'aria condizionata?", "risposta": "Sì, è permesso.", "riferimento": "Art. 255.5.1.i"},
    {"domanda": "Le pulegge dei servizi sono libere?", "risposta": "Sì, sono libere.", "riferimento": "Art. 255.5.1.i"},
    {"domanda": "Si può cambiare la posizione dell'alternatore?", "risposta": "Sì, è libero.", "riferimento": "Art. 255.5.1.h"},
    {"domanda": "Il motorino di avviamento è libero?", "risposta": "Sì, ma deve essere presente e funzionante.", "riferimento": "Art. 255.5.1.h"},
    {"domanda": "Il cablaggio elettrico è libero?", "risposta": "Sì, è totalmente libero.", "riferimento": "Art. 255.5.1.h"},
    {"domanda": "Si può aggiungere una barra duomi?", "risposta": "Sì, è libera.", "riferimento": "Art. 255.5.7"}
]

# domande_255.py - Blocco 2 (51-100)

domande_255_blocco2 = [
    # --- 9. TRASMISSIONE ---
    {"domanda": "La scatola del cambio deve essere quella originale?", "risposta": "Sì, la scatola deve essere quella omologata, ma i componenti interni sono liberi se omologati in VO.", "riferimento": "Art. 255.5.2.a"},
    {"domanda": "Si può cambiare il numero di rapporti del cambio?", "risposta": "Solo se è stata omologata una variante (VO) che preveda un numero di marce differente.", "riferimento": "Art. 255.5.2.a"},
    {"domanda": "È permesso il cambio sequenziale?", "risposta": "Sì, a condizione che sia omologato dal costruttore per quel modello.", "riferimento": "Art. 255.5.2.a"},
    {"domanda": "La frizione è libera?", "risposta": "Sì, in Gruppo A il sistema di frizione (disco e meccanismo) è libero.", "riferimento": "Art. 255.5.2.b"},
    {"domanda": "Si possono usare differenziali autobloccanti diversi dall'originale?", "risposta": "Sì, sono liberi purché alloggiati nella scatola originale o omologata.", "riferimento": "Art. 255.5.2.c"},
    {"domanda": "Il rapporto finale (coppia conica) è libero?", "risposta": "No, deve essere scelto tra quelli omologati sulla fiche della vettura.", "riferimento": "Art. 255.5.2.a"},
    {"domanda": "I semiassi sono liberi?", "risposta": "Sì, in Gruppo A i semiassi possono essere sostituiti con pezzi di rinforzo liberi.", "riferimento": "Art. 255.5.2.d"},
    {"domanda": "Si può aggiungere un sistema di raffreddamento dell'olio del cambio?", "risposta": "Sì, è permesso aggiungere radiatori e pompe per il lubrificante della trasmissione.", "riferimento": "Art. 255.5.2.e"},

    # --- 10. SOSPENSIONI ---
    {"domanda": "I punti di attacco delle sospensioni alla scocca possono essere modificati?", "risposta": "Sì, ma solo entro un raggio di 20 mm dal punto originale, se omologato o autorizzato per rinforzi.", "riferimento": "Art. 255.5.7"},
    {"domanda": "Le molle delle sospensioni sono libere?", "risposta": "Sì, forma, materiale e dimensioni sono liberi.", "riferimento": "Art. 255.5.3.a"},
    {"domanda": "Si possono aggiungere molle supplementari (helper springs)?", "risposta": "Sì, è permesso.", "riferimento": "Art. 255.5.3.a"},
    {"domanda": "Gli ammortizzatori sono liberi?", "risposta": "Sì, il principio di funzionamento e la marca sono liberi.", "riferimento": "Art. 255.5.3.b"},
    {"domanda": "È permesso modificare i bracci delle sospensioni?", "risposta": "No, devono mantenere la forma originale a meno di omologazione VO (es. kit bracci su Uniball).", "riferimento": "Art. 255.5.3.c"},
    {"domanda": "Si possono sostituire i silent-block con giunti sferici (Uniball)?", "risposta": "Sì, in Gruppo A l'uso degli Uniball è generalmente permesso per le articolazioni delle sospensioni.", "riferimento": "Art. 255.5.3.c"},
    {"domanda": "Le barre antirollio sono libere?", "risposta": "Sì, marca, diametro e materiale sono liberi, ma devono essere collegate ai bracci originali o omologati.", "riferimento": "Art. 255.5.3.d"},
    {"domanda": "Si può regolare il camber tramite piastre superiori (Camber Plates)?", "risposta": "Sì, se l'armatura di sicurezza o i rinforzi lo prevedono, è permesso modificare il duomo.", "riferimento": "Art. 255.5.3"},

    # --- 11. FRENI ---
    {"domanda": "Si possono sostituire le pinze freno?", "risposta": "Sì, ma devono essere omologate come variante (VO) dal costruttore.", "riferimento": "Art. 255.5.4"},
    {"domanda": "I dischi freno possono avere dimensioni maggiori dell'originale?", "risposta": "Sì, se omologati in VO, indicando diametro e spessore massimo.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Il pedale del freno può essere modificato (Pedaliera)?", "risposta": "Sì, è possibile installare una pedaliera con doppia pompa e ripartitore, se omologata o autorizzata.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Il servofreno può essere rimosso?", "risposta": "Sì, è permesso rimuoverlo.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Il correttore di frenata regolabile dal pilota è ammesso?", "risposta": "Sì, è permesso.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Si possono aggiungere schermi di raffreddamento o condotti per i freni?", "risposta": "Sì, e i condotti possono passare all'interno dei passaruota.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Il freno a mano idraulico è permesso?", "risposta": "Sì, è ammesso in Gruppo A.", "riferimento": "Art. 255.5.4"},

    # --- 12. RUOTE E STERZO ---
    {"domanda": "Il rapporto della scatola sterzo può essere cambiato?", "risposta": "Solo se omologata una scatola guida più diretta (VO).", "riferimento": "Art. 255.5.5"},
    {"domanda": "La servoassistenza dello sterzo può essere modificata?", "risposta": "Sì, si può passare da idraulica a elettrica se omologato.", "riferimento": "Art. 255.5.5"},
    {"domanda": "Il diametro dei cerchi è libero?", "risposta": "Sì, entro i limiti della carrozzeria e di quanto riportato in fiche per la classe.", "riferimento": "Art. 255.5.6"},
    {"domanda": "Si possono usare distanziali per le ruote?", "risposta": "Sì, sono permessi per regolare la carreggiata massima omologata.", "riferimento": "Art. 255.5.6"},

    # --- 13. CARROZZERIA E AERODINAMICA ---
    {"domanda": "Si possono allargare i parafanghi?", "risposta": "Solo se previsto da un'omologazione specifica (es. kit car o estensioni VO).", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Il materiale del cofano può essere cambiato?", "risposta": "In Gruppo A deve restare originale, a meno di varianti in alluminio o compositi omologate.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può tagliare la calandra per migliorare il raffreddamento?", "risposta": "Sì, ma solo per le zone necessarie al passaggio dell'aria per i radiatori.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Gli spoiler anteriori e posteriori sono liberi?", "risposta": "No, devono essere quelli omologati sulla fiche (originali o VO).", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si possono rimuovere i paraurti?", "risposta": "No, devono essere presenti, ma il loro fissaggio può essere modificato.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Sotto la vettura si possono montare carenature aerodinamiche?", "risposta": "No, salvo le protezioni meccaniche (paracoppa) che non devono avere funzione aerodinamica.", "riferimento": "Art. 255.5.7.1"},

    # --- 14. SICUREZZA E RINFORZI ---
    {"domanda": "Si può risaldare interamente la scocca?", "risposta": "Sì, in Gruppo A è prassi comune rinforzare tutte le giunture dei lamierati.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si possono aggiungere tubi di rinforzo tra i duomi e il roll-bar?", "risposta": "Sì, sono permessi e caldamente raccomandati.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Il cruscotto può essere sostituito?", "risposta": "Deve mantenere l'aspetto originale, ma può essere alleggerito o rivestito (es. floccato).", "riferimento": "Art. 255.5.7.3"},
    {"domanda": "I vetri laterali possono essere sostituiti con policarbonato?", "risposta": "Sì, tranne il parabrezza che deve restare in vetro stratificato.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può spostare la posizione di guida (sedile)?", "risposta": "Sì, verso il retro, ma entro i limiti definiti dall'Art. 253 e dalla visibilità.", "riferimento": "Art. 255.5.7.3"},
    {"domanda": "Il serbatoio dell'olio può essere messo nell'abitacolo?", "risposta": "Sì (se a carter secco), ma deve essere isolato in un contenitore o dietro una paratia stagna.", "riferimento": "Art. 255.5.1.g"},
    {"domanda": "Si possono rimuovere i fari retrattili per alleggerimento?", "risposta": "No, se la vettura li prevede devono restare, ma il meccanismo può essere fisso.", "riferimento": "Art. 255.5.8"},

    # --- 15. ALTRI DETTAGLI ---
    {"domanda": "Si può usare il magnesio per i cerchi?", "risposta": "Sì, in Gruppo A il materiale dei cerchi è libero (fuso).", "riferimento": "Art. 255.5.6"},
    {"domanda": "I mozzi ruota possono essere sostituiti?", "risposta": "Sì, sono liberi (spesso convertiti a monodado o con prigionieri rinforzati).", "riferimento": "Art. 255.5.6"},
    {"domanda": "È permesso il sistema di sollevamento rapido (Air Jacks)?", "risposta": "Sì, in Gruppo A è ammesso l'uso di martinetti idraulici o pneumatici a bordo.", "riferimento": "Art. 255.5.7"},
    {"domanda": "Si possono cambiare le cerniere delle porte?", "risposta": "No, ma il loro fissaggio può essere rinforzato.", "riferimento": "Art. 255.5.7"},
    {"domanda": "L'impianto di estinzione deve essere conforme a quale norma?", "risposta": "Deve essere conforme all'Articolo 253.7.", "riferimento": "Art. 255.5.7"},
    {"domanda": "È possibile usare batterie a secco?", "risposta": "Sì, la batteria è libera.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Il cablaggio elettrico può passare nell'abitacolo?", "risposta": "Sì, purché protetto e fissato correttamente.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Si possono installare fari allo Xenon o LED?", "risposta": "Sì, per i fari supplementari e anche per i principali se conformi.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Si possono rimuovere le maniglie interne delle porte?", "risposta": "Sì, se sostituite con cinghie o sistemi di apertura semplificati sicuri.", "riferimento": "Art. 255.5.7.3"},
    {"domanda": "Si può modificare il tunnel centrale?", "risposta": "Solo per permettere il passaggio del cambio o dello scarico, se omologato.", "riferimento": "Art. 255.5.7"}
]

# domande_255.py - Blocco 3 (101-150)

domande_255_blocco3 = [
    # --- 16. VARIANTI KIT (VK) E SUPER 1600 ---
    {"domanda": "Cosa si intende per variante VK-S1600?", "risposta": "Un'estensione d'omologazione specifica per vetture con motore aspirato fino a 1600cc.", "riferimento": "Art. 255.6.3"},
    {"domanda": "Qual è il regime massimo di rotazione per una VK-S1600 (4 valvole)?", "risposta": "9000 giri/minuto.", "riferimento": "Art. 255.6.3"},
    {"domanda": "Nelle VK-S1600, il collettore di aspirazione è libero?", "risposta": "No, deve essere quello omologato nell'estensione VK.", "riferimento": "Art. 255.6.3"},
    {"domanda": "È permesso l'uso del titanio nelle VK-S1600?", "risposta": "Solo per i raccordi rapidi dei freni o se presente di serie sul modello base.", "riferimento": "Art. 255.6.3.8"},
    {"domanda": "Qual è il peso minimo della scocca nuda di un sedile in una VK?", "risposta": "Superiore a 4 kg.", "riferimento": "Art. 255.6.3.8"},

    # --- 17. CARROZZERIA INTERNA ED ESTERNA (DETTAGLI) ---
    {"domanda": "Si possono rimuovere i rinforzi interni delle portiere?", "risposta": "Sì, se viene installata una protezione laterale conforme nell'armatura di sicurezza (barre a X).", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "I vetri delle portiere anteriori devono essere funzionanti?", "risposta": "Sì, devono poter essere abbassati, a meno che non siano sostituiti da policarbonato con finestrino scorrevole.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Lo spessore minimo del policarbonato per i vetri laterali è?", "risposta": "3 mm.", "riferimento": "Art. 253.11"},
    {"domanda": "Si può modificare il pavimento della vettura?", "risposta": "Sì, per alloggiare lo scarico, la trazione integrale o i sedili, ma solo se omologato VO.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "È possibile tagliare i passaruota interni?", "risposta": "Sì, per permettere l'escursione di ruote più grandi, se omologato VO.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si possono usare materiali compositi per i pannelli interni?", "risposta": "Sì, carbonio e kevlar sono ammessi per pannelli porta e protezioni.", "riferimento": "Art. 255.5.7.3"},

    # --- 18. IMPIANTO ELETTRICO E ILLUMINAZIONE ---
    {"domanda": "Il cruscotto può essere sostituito da un display digitale (Data Logger)?", "risposta": "Sì, è totalmente libero.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Il sistema di illuminazione supplementare è limitato?", "risposta": "Sì, a un massimo di 8 proiettori totali, compresi quelli di serie.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Si può installare un interruttore generale (staccabatteria)?", "risposta": "Sì, è obbligatorio e deve essere azionabile sia dall'interno che dall'esterno.", "riferimento": "Art. 255.5.8"},
    {"domanda": "È permesso lo spostamento della scatola fusibili?", "risposta": "Sì, la posizione è libera.", "riferimento": "Art. 255.5.8"},

    # --- 19. SISTEMA DI ALIMENTAZIONE ---
    {"domanda": "Quante pompe benzina si possono montare?", "risposta": "Il numero è libero, purché non superi quanto previsto per la sicurezza.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "I tubi del carburante possono passare nell'abitacolo?", "risposta": "Sì, ma non devono avere giunzioni (salvo sulle paratie) e devono essere protetti.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "La ventilazione del serbatoio deve avere una valvola di sicurezza?", "risposta": "Sì, una valvola anti-ribaltamento (roll-over valve).", "riferimento": "Art. 253.3"},

    # --- 20. TRASMISSIONE E DIFFERENZIALI ---
    {"domanda": "Il sistema di comando del cambio può essere modificato?", "risposta": "Sì, si può passare da cavi a aste o viceversa, se omologato.", "riferimento": "Art. 255.5.2.a"},
    {"domanda": "È ammesso il differenziale centrale attivo (elettronico)?", "risposta": "Solo se la vettura originale lo prevede o se omologato in una variante specifica (WRC/Kit).", "riferimento": "Art. 255.5.2.c"},

    # --- 21. MISCELLANEA E VERIFICHE ---
    {"domanda": "Si può aggiungere un sistema di iniezione d'aria allo scarico (Anti-lag)?", "risposta": "Sì, è libero se gestito dalla centralina.", "riferimento": "Art. 255.5.1.h"},
    {"domanda": "Il materiale del radiatore è libero?", "risposta": "Sì, solitamente si usa l'alluminio.", "riferimento": "Art. 255.5.1.f"},
    {"domanda": "Le ventole di raffreddamento sono libere?", "risposta": "Sì, numero e tipo sono liberi.", "riferimento": "Art. 255.5.1.f"},
    {"domanda": "Si può modificare il pedale dell'acceleratore (Fly-by-wire)?", "risposta": "Sì, se il sistema originale è elettronico o se omologato il kit di conversione.", "riferimento": "Art. 255.5.1.g"},
    {"domanda": "Si può usare il ghiaccio secco per raffreddare l'aria di aspirazione?", "risposta": "No, è vietato.", "riferimento": "Art. 255.5.1.b"},
    {"domanda": "Le vetture Gruppo A possono usare benzine speciali?", "risposta": "Sì, ma devono essere conformi alle specifiche FIA (Allegato J, Art. 252.9).", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "Si può montare una protezione per il serbatoio?", "risposta": "Sì, è obbligatoria se il serbatoio è esposto a urti sotto la scocca.", "riferimento": "Art. 255.5.1.e"},
    {"domanda": "È ammesso il volante estraibile?", "risposta": "Sì, è permesso per facilitare l'uscita dall'abitacolo.", "riferimento": "Art. 253.10"},
    {"domanda": "Si possono installare telecamere di bordo?", "risposta": "Sì, secondo le prescrizioni dell'Art. 253.3 (fissaggio meccanico).", "riferimento": "Art. 253.3"},
    {"domanda": "Il numero di tergicristalli può essere ridotto?", "risposta": "Sì, se ne può lasciare uno solo centrale, a patto che pulisca una zona sufficiente.", "riferimento": "Art. 255.5.8"},
    {"domanda": "Si può forare il paraurti per il gancio traino?", "risposta": "Sì, e il gancio traino deve essere chiaramente segnalato in giallo o rosso.", "riferimento": "Art. 253.10"},
    {"domanda": "I passaruota possono essere in plastica?", "risposta": "No, devono mantenere il materiale d'origine a meno di varianti omologate.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può asportare il sistema airbag?", "risposta": "Sì, deve essere rimosso obbligatoriamente.", "riferimento": "Art. 253.16"},
    {"domanda": "Si può usare un sistema di estinzione automatico?", "risposta": "Sì, è obbligatorio nei rally.", "riferimento": "Art. 253.7"},
    {"domanda": "Si può modificare l'inclinazione del piantone dello sterzo?", "risposta": "Sì, ma deve essere solidamente fissato all'armatura di sicurezza o alla scocca.", "riferimento": "Art. 255.5.5"},
    {"domanda": "I sedili devono avere i supporti omologati?", "risposta": "Sì, i supporti devono essere conformi all'Art. 253.16.", "riferimento": "Art. 255.5.7.3"},
    {"domanda": "Si può cambiare la posizione del freno a mano?", "risposta": "Sì, per facilitarne l'uso da parte del pilota.", "riferimento": "Art. 255.5.4"},
    {"domanda": "Il coperchio punterie può essere cambiato?", "risposta": "No, deve rimanere originale.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Il rapporto di compressione è libero?", "risposta": "Sì, in Gruppo A è libero tramite lavorazione della testa o pistoni.", "riferimento": "Art. 255.5.1.a"},
    {"domanda": "Si può usare un sistema di lubrificazione separato per le turbine?", "risposta": "Sì, è permesso.", "riferimento": "Art. 255.5.1.d"},
    {"domanda": "La larghezza massima della vettura è fissa?", "risposta": "Sì, è quella riportata sulla fiche d'omologazione (incluse estensioni VO).", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può usare la fibra di carbonio per l'albero di trasmissione?", "risposta": "Solo se omologato VO.", "riferimento": "Art. 255.5.2.d"},
    {"domanda": "Il serbatoio dell'acqua per l'intercooler è libero?", "risposta": "Sì, se il sistema è omologato.", "riferimento": "Art. 255.5.1.d"},
    {"domanda": "Le porte posteriori possono essere saldate?", "risposta": "Sì, ma devono mantenere l'aspetto esterno originale.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può aggiungere un'ala posteriore non originale?", "risposta": "No, solo quella omologata dal costruttore.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "Si può cambiare la forma dei fanali?", "risposta": "No, la forma deve rimanere quella di serie.", "riferimento": "Art. 255.5.8"},
    {"domanda": "I cuscinetti delle ruote possono essere sostituiti?", "risposta": "Sì, sono liberi.", "riferimento": "Art. 255.5.6"},
    {"domanda": "Si può modificare la paratia tra abitacolo e motore?", "risposta": "Sì, ma deve restare stagna alle fiamme e ai liquidi.", "riferimento": "Art. 255.5.7.1"},
    {"domanda": "L'uso di componenti in magnesio è permesso per i bracci sospensione?", "risposta": "No, a meno che non siano presenti di serie.", "riferimento": "Art. 255.5.3.c"},
    {"domanda": "In caso di contestazione tecnica, quale testo prevale?", "risposta": "Prevale sempre il testo originale FIA in francese o inglese.", "riferimento": "Art. 255 (Premessa)"}
]

# Database totale 150 domande Gruppo A
domande_db_255 = domande_255_blocco1 + domande_255_blocco2 + domande_255_blocco3

# domande_260.py - Blocco 1 (1-50)

domande_260_blocco1 = [
    # --- 1. GENERALITÀ E CLASSIFICAZIONE ---
    {"domanda": "A quali gruppi si applica l'Articolo 260?", "risposta": "Si applica alle vetture dei Gruppi Rally5, Rally4 e Rally3.", "riferimento": "Art. 260.1"},
    {"domanda": "Quali articoli dell'Allegato J devono essere usati insieme al 260?", "risposta": "Gli Articoli 251, 252 e 253.", "riferimento": "Art. 260.1"},
    {"domanda": "Qual è la cilindrata massima per una Rally5 (Ra5)?", "risposta": "Fino a 1600cc (atmosferico) o 1333cc (turbo con coefficiente 1.5).", "riferimento": "Art. 260.1 - Tabella"},
    {"domanda": "Una Rally3 è a due o quattro ruote motrici?", "risposta": "Quattro ruote motrici (4WD).", "riferimento": "Art. 260.1"},
    {"domanda": "Qual è il peso minimo per una Rally4?", "risposta": "1080 kg.", "riferimento": "Art. 260.1 - Tabella"},
    {"domanda": "Qual è il peso minimo per una Rally3?", "risposta": "1210 kg.", "riferimento": "Art. 260.1 - Tabella"},
    {"domanda": "Le Rally5 e Rally4 sono a trazione anteriore o posteriore?", "risposta": "Sono esclusivamente a due ruote motrici (2WD).", "riferimento": "Art. 260.1"},

    # --- 2. MOTORE ---
    {"domanda": "È permesso modificare il blocco motore (basamento)?", "risposta": "No, deve essere quello originale della vettura di serie utilizzata per l'omologazione.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Si possono sostituire i pistoni nelle Rally4 e Rally3?", "risposta": "Sì, ma devono essere omologati in VR (Variante Rally).", "riferimento": "Art. 260.2.1.e"},
    {"domanda": "L'albero a camme è libero?", "risposta": "No, deve essere quello omologato in VR.", "riferimento": "Art. 260.2.1.c"},
    {"domanda": "Si può lavorare la testata nelle Rally5?", "risposta": "No, nelle Rally5 la testata deve rimanere strettamente di serie.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Il rapporto di compressione può essere variato?", "risposta": "Sì, ma solo entro i limiti definiti dalla fiche VR tramite lo spessore della guarnizione o la lavorazione dei pistoni omologati.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Il volano è libero?", "risposta": "No, deve essere quello omologato in VR.", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "Si può eliminare il sistema di bilanciamento (contralberi) del motore?", "risposta": "Sì, se previsto nell'omologazione VR.", "riferimento": "Art. 260.2.1"},

    # --- 3. SOVRALIMENTAZIONE (TURBO) ---
    {"domanda": "Il turbocompressore è libero?", "risposta": "No, deve essere il modello specifico omologato in VR.", "riferimento": "Art. 260.2.1.q"},
    {"domanda": "Qual è il diametro del restrittore per una Rally4?", "risposta": "È definito nella fiche d'omologazione specifica per quel modello.", "riferimento": "Art. 260.2.1.q"},
    {"domanda": "Si può cambiare la valvola wastegate?", "risposta": "Deve essere quella omologata e non può essere regolata dall'abitacolo.", "riferimento": "Art. 260.2.1.q"},
    {"domanda": "L'intercooler è libero?", "risposta": "No, deve essere quello omologato in VR.", "riferimento": "Art. 260.2.1.q"},

    # --- 4. ASPIRAZIONE E SCARICO ---
    {"domanda": "Il collettore di aspirazione deve essere originale?", "risposta": "Sì, nelle Rally5. Nelle Rally4/3 può essere omologato in VR.", "riferimento": "Art. 260.2.1.h"},
    {"domanda": "Il corpo farfallato può essere modificato?", "risposta": "No, deve essere quello di serie o quello omologato VR.", "riferimento": "Art. 260.2.1.h"},
    {"domanda": "Il collettore di scarico è libero?", "risposta": "No, deve essere quello omologato in VR.", "riferimento": "Art. 260.2.1.n"},
    {"domanda": "È obbligatorio l'uso del catalizzatore?", "risposta": "Sì, deve essere un modello omologato FIA e situato nella posizione definita.", "riferimento": "Art. 260.2.1.n"},

    # --- 5. ELETTRONICA (ECU) ---
    {"domanda": "La centralina elettronica (ECU) è libera?", "risposta": "No, deve essere quella definita in omologazione (spesso una centralina di controllo unica per la classe).", "riferimento": "Art. 260.2.1.g"},
    {"domanda": "Si può modificare la mappatura?", "risposta": "Solo entro i limiti del software fornito dal costruttore della vettura e certificato FIA.", "riferimento": "Art. 260.2.1.g"},
    {"domanda": "Il sistema Bang-Bang (ALS) è permesso?", "risposta": "Sì, se previsto dal software omologato.", "riferimento": "Art. 260.2.1.g"},
    {"domanda": "Il sistema di acquisizione dati è libero?", "risposta": "Solo se non interferisce con i sensori di controllo del motore.", "riferimento": "Art. 260.2.1.g"},

    # --- 6. ALIMENTAZIONE CARBURANTE ---
    {"domanda": "Il serbatoio carburante deve essere quello di serie?", "risposta": "In Rally5 può essere quello di serie. In Rally4/3 è obbligatorio il serbatoio di sicurezza FT3-1999.", "riferimento": "Art. 260.2.1.p"},
    {"domanda": "Qual è la validità di un serbatoio FT3-1999?", "risposta": "5 anni dalla data di fabbricazione, estendibili di altri 2 anni dal produttore.", "riferimento": "Art. 252.9"},
    {"domanda": "La pompa benzina è libera?", "risposta": "Deve essere quella omologata in VR.", "riferimento": "Art. 260.2.1.p"},

    # --- 7. LUBRIFICAZIONE E RAFFREDDAMENTO ---
    {"domanda": "Il radiatore dell'acqua è libero?", "risposta": "Nelle Rally5 deve essere originale. Nelle Rally4/3 è omologato in VR.", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "Si può aggiungere un radiatore dell'olio?", "risposta": "Sì, se omologato in VR.", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "La ventola di raffreddamento è libera?", "risposta": "Sì, marca e tipo sono liberi, ma il supporto deve essere conforme.", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "Si può usare il carter secco?", "risposta": "No, il sistema di lubrificazione deve rimanere a carter umido come l'originale.", "riferimento": "Art. 260.2.1"},

    # --- 8. SUPPORTI E TRASMISSIONE (PARTE MOTORE) ---
    {"domanda": "I supporti motore sono liberi?", "risposta": "No, devono essere quelli omologati in VR.", "riferimento": "Art. 260.2.1.m"},
    {"domanda": "Si può modificare la posizione del motore?", "risposta": "No, deve rimanere nella posizione originale definita dal costruttore.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Le candele sono libere?", "risposta": "Sì, sono libere.", "riferimento": "Art. 260.2.1.l"},
    {"domanda": "Il cablaggio motore è libero?", "risposta": "No, deve essere quello omologato VR.", "riferimento": "Art. 260.2.1.g"},

    # --- 9. CLASSIFICAZIONE VETTURE (CILINDRATA REALE) ---
    {"domanda": "Qual è il coefficiente per i motori turbo in Rally3?", "risposta": "1.7 (es. un 1500cc turbo equivale a un 2550cc atmosferico).", "riferimento": "Art. 260.1"},
    {"domanda": "Le vetture Diesel sono ammesse?", "risposta": "Sì, se omologate dal costruttore.", "riferimento": "Art. 260.1"},
    {"domanda": "Si può usare un motore a 3 cilindri?", "risposta": "Sì, è molto comune nelle attuali Rally4 e Rally3 (es. Ford Fiesta).", "riferimento": "Art. 260.2.1"},

    # --- 10. REQUISITI DI PRODUZIONE ---
    {"domanda": "Quanti esemplari devono essere stati prodotti per la vettura base di una Rally4?", "risposta": "Almeno 2500 esemplari identici.", "riferimento": "Art. 260.1 (tramite richiamo al Gruppo A)"},
    {"domanda": "È possibile usare componenti in magnesio nel motore?", "risposta": "No, a meno che non siano presenti sul pezzo di serie.", "riferimento": "Art. 252.2"},
    {"domanda": "Si possono asportare i sistemi anti-inquinamento (EGR)?", "risposta": "Sì, se previsto dalla fiche VR.", "riferimento": "Art. 260.2.1"},
    {"domanda": "I bulloni del motore possono essere sostituiti?", "risposta": "Solo con bulloni di materiale ferroso identico o superiore, ma non in materiali esotici (titanio).", "riferimento": "Art. 252.2"},
    {"domanda": "Si può lucidare l'interno del collettore di aspirazione?", "risposta": "No, nelle classi Rally5/4/3 è vietato se non omologato.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Il coperchio punterie può essere in carbonio?", "risposta": "No, deve rimanere quello originale.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Si può modificare la coppa dell'olio?", "risposta": "Sì, se omologata VR (per evitare pescaggi a secco in curva).", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "La pompa dell'acqua è libera?", "risposta": "No, deve essere quella di serie o omologata VR.", "riferimento": "Art. 260.2.1.i"},
    {"domanda": "È ammesso il sistema Stop&Start?", "risposta": "No, deve essere disattivato.", "riferimento": "Art. 260.2.1.g"}
]

# domande_260.py - Blocco 2 (51-100)

domande_260_blocco2 = [
    # --- 11. TRASMISSIONE ---
    {"domanda": "Nelle Rally5, il cambio può essere sostituito?", "risposta": "No, deve essere utilizzato il cambio di serie o un kit di rinforzo omologato in VRa5 che mantenga i rapporti originali.", "riferimento": "Art. 260.2.2"},
    {"domanda": "Le Rally4 e Rally3 possono montare un cambio sequenziale?", "risposta": "Sì, devono utilizzare il cambio sequenziale specifico omologato in VR.", "riferimento": "Art. 260.2.2"},
    {"domanda": "Quanti rapporti ha solitamente il cambio sequenziale di una Rally4/Rally3?", "risposta": "5 o 6 rapporti, come definito nella fiche d'omologazione.", "riferimento": "Art. 260.2.2"},
    {"domanda": "È permesso il cambio marcia assistito (paddle shift)?", "risposta": "No, il comando deve essere meccanico tramite leva sequenziale.", "riferimento": "Art. 260.2.2"},
    {"domanda": "Il differenziale autobloccante è obbligatorio?", "risposta": "Sì, deve essere del tipo meccanico a dischi omologato in VR.", "riferimento": "Art. 260.2.2.c"},
    {"domanda": "Nelle Rally3, come viene gestita la ripartizione della coppia tra i due assi?", "risposta": "Tramite un sistema di trasmissione 4WD omologato che include un differenziale centrale o un sistema di rinvio specifico.", "riferimento": "Art. 260.2.2"},
    {"domanda": "La frizione è libera?", "risposta": "No, deve essere il modello omologato in VR (solitamente monodisco per Rally5, bidisco per Rally4/3).", "riferimento": "Art. 260.2.2.a"},
    {"domanda": "I semiassi possono essere sostituiti?", "risposta": "Sì, devono essere utilizzati i semiassi rinforzati omologati in VR.", "riferimento": "Art. 260.2.2.d"},

    # --- 12. SOSPENSIONI ---
    {"domanda": "Si possono modificare i punti di attacco delle sospensioni sulla scocca?", "risposta": "Sì, ma solo tramite i rinforzi omologati in VR e nei limiti previsti per il montaggio del roll-bar.", "riferimento": "Art. 260.2.3"},
    {"domanda": "Gli ammortizzatori sono liberi?", "risposta": "No, devono essere quelli omologati in VR per lo specifico modello.", "riferimento": "Art. 260.2.3.b"},
    {"domanda": "Quante regolazioni possono avere gli ammortizzatori?", "risposta": "Solitamente fino a 3 vie (compressione alte/basse velocità ed estensione), se omologati.", "riferimento": "Art. 260.2.3.b"},
    {"domanda": "Le molle sono libere?", "risposta": "Sì, la costante elastica (K) è libera, ma devono rispettare il catalogo del costruttore omologato.", "riferimento": "Art. 260.2.3.a"},
    {"domanda": "Si possono usare giunti Uniball?", "risposta": "Sì, ma solo se previsti nei bracci sospensione omologati in VR.", "riferimento": "Art. 260.2.3.c"},
    {"domanda": "Le barre antirollio sono regolabili?", "risposta": "Sì, se omologate come tali in VR.", "riferimento": "Art. 260.2.3"},
    {"domanda": "È permesso modificare il fuso a snodo (montante)?", "risposta": "Sì, deve essere utilizzato quello specifico omologato in VR.", "riferimento": "Art. 260.2.3"},
    {"domanda": "Si può regolare il camber?", "risposta": "Sì, tramite i sistemi (asole o spessori) previsti nell'omologazione VR.", "riferimento": "Art. 260.2.3"},

    # --- 13. FRENI ---
    {"domanda": "Le pinze freno possono essere sostituite?", "risposta": "Sì, devono essere usate le pinze da competizione (es. Alcon, Brembo) omologate in VR.", "riferimento": "Art. 260.2.4"},
    {"domanda": "Qual è il diametro massimo dei dischi freno anteriori per asfalto (Rally4/3)?", "risposta": "Generalmente 330 mm, ma fa fede la fiche VR.", "riferimento": "Art. 260.2.4"},
    {"domanda": "Si possono usare dischi freno diversi tra terra e asfalto?", "risposta": "Sì, sono previsti due kit distinti omologati (solitamente 280-300mm per terra).", "riferimento": "Art. 260.2.4"},
    {"domanda": "Il ripartitore di frenata è regolabile dal pilota?", "risposta": "Sì, tramite un pomello o una leva situata nell'abitacolo, se omologato.", "riferimento": "Art. 260.2.4"},
    {"domanda": "Il freno a mano idraulico è obbligatorio?", "risposta": "Sì, è parte integrante del kit VR.", "riferimento": "Art. 260.2.4"},
    {"domanda": "Nelle Rally3 (4WD), il freno a mano scollega la trazione posteriore?", "risposta": "Sì, deve essere presente un sistema di sgancio (disconnection) omologato.", "riferimento": "Art. 260.2.4"},
    {"domanda": "Il servofreno deve essere mantenuto?", "risposta": "Solitamente viene rimosso a favore di una pedaliera racing con doppia pompa (box pedalier).", "riferimento": "Art. 260.2.4"},

    # --- 14. STERZO ---
    {"domanda": "La scatola dello sterzo può essere più diretta?", "risposta": "Sì, deve essere utilizzata quella omologata in VR.", "riferimento": "Art. 260.2.5"},
    {"domanda": "La servoassistenza può essere modificata?", "risposta": "Sì, solitamente si passa a un sistema elettroidraulico o elettrico omologato.", "riferimento": "Art. 260.2.5"},

    # --- 15. RUOTE E PNEUMATICI ---
    {"domanda": "Che dimensione di cerchi usa una Rally4 su asfalto?", "risposta": "7x17 pollici.", "riferimento": "Art. 260.2.6"},
    {"domanda": "Che dimensione di cerchi usa una Rally4 su terra?", "risposta": "6x15 pollici.", "riferimento": "Art. 260.2.6"},
    {"domanda": "Nelle Rally5, i cerchi possono essere quelli di serie?", "risposta": "Sì, o quelli omologati in VRa5 (solitamente 6x16 o 6.5x16).", "riferimento": "Art. 260.2.6"},
    {"domanda": "Si possono usare i dadi ruota in alluminio?", "risposta": "No, devono essere in materiale ferroso (acciaio).", "riferimento": "Art. 252.2"},

    # --- 16. CARROZZERIA ED ESTERNI ---
    {"domanda": "Si possono montare prese d'aria sul tetto?", "risposta": "Sì, è obbligatorio il modello omologato in VR per la ventilazione dell'abitacolo.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Gli specchietti retrovisori possono essere sostituiti?", "risposta": "Sì, con modelli più piccoli e aerodinamici omologati.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Il paraurti anteriore può essere tagliato?", "risposta": "Solo nelle zone previste per il raffreddamento e per i ganci traino, come da fiche.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Si possono aggiungere appendici aerodinamiche (spoiler)?", "risposta": "Solo se previste dall'omologazione VR (es. l'alettone posteriore delle Rally4/3).", "riferimento": "Art. 260.2.7"},
    {"domanda": "Le protezioni sottoscocca sono libere?", "risposta": "Sì, ma devono seguire le prescrizioni di sicurezza per coprire motore e serbatoio.", "riferimento": "Art. 260.2.7"},

    # --- 17. SICUREZZA SPECIFICA ---
    {"domanda": "Il roll-bar può essere imbullonato?", "risposta": "No, nelle classi Rally5/4/3 deve essere integralmente saldato alla scocca e omologato FIA.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Dove devono essere posizionati gli estintori?", "risposta": "Secondo l'Art. 253.7, solitamente uno fisso nel vano posteriore/abitacolo e uno brandeggiabile.", "riferimento": "Art. 260.2.7"},
    {"domanda": "È obbligatorio il sistema di protezione laterale per i sedili?", "risposta": "Sì, la scocca deve integrare protezioni per limitare l'intrusione laterale.", "riferimento": "Art. 260.2.7"},

    # --- 18. DETTAGLI TECNICI AGGIUNTIVI ---
    {"domanda": "Il peso minimo include l'equipaggio?", "risposta": "No, il peso minimo è riferito alla vettura senza equipaggio e con un solo pneumatico di scorta.", "riferimento": "Art. 260.1"},
    {"domanda": "Si può spostare il radiatore in posizione posteriore?", "risposta": "No, deve rimanere nella posizione originale.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Il sistema di scarico deve uscire lateralmente?", "risposta": "Solo se previsto dall'omologazione VR, altrimenti segue il percorso di serie.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Si possono usare vetri in policarbonato?", "risposta": "Sì, per i finestrini laterali e posteriori, spessore min. 3mm.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Il cruscotto deve essere floccato (rivestimento antiriflesso)?", "risposta": "È permesso e consigliato, ma non obbligatorio per regolamento tecnico.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Si può rimuovere il sistema di riscaldamento?", "risposta": "Nelle Rally4/3 viene solitamente sostituito con un'unità più leggera omologata.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Le portiere possono essere alleggerite?", "risposta": "Sì, rimuovendo i rivestimenti e i motorini alzacristalli, come da omologazione VR.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Si può montare una batteria ai polimeri di litio?", "risposta": "Sì, se conforme alle norme di sicurezza FIA.", "riferimento": "Art. 260.2.8"},
    {"domanda": "I sensori motore sono liberi?", "risposta": "No, devono essere quelli previsti dalla ECU omologata.", "riferimento": "Art. 260.2.1.g"},
    {"domanda": "È possibile usare il launch control?", "risposta": "Sì, se previsto dal software della centralina omologata.", "riferimento": "Art. 260.2.1.g"},
    {"domanda": "Il cablaggio elettrico può essere di tipo militare (Raychem)?", "risposta": "Sì, nelle Rally4/3 è lo standard omologato.", "riferimento": "Art. 260.2.8"},
    {"domanda": "Si può cambiare la marca degli pneumatici?", "risposta": "Sì, purché siano omologati per l'uso nei rally e rispettino le misure.", "riferimento": "Art. 260.2.6"}
]

# domande_260.py - Blocco 3 (101-150)

domande_260_blocco3 = [
    # --- 16. CARROZZERIA INTERNA E ABITACCOLO ---
    {"domanda": "I pannelli delle portiere originali possono essere mantenuti?", "risposta": "Nelle Rally5 sì, ma nelle Rally4/3 vengono solitamente sostituiti con pannelli in carbonio omologati per far spazio alle protezioni laterali.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Si può rimuovere il cruscotto originale?", "risposta": "No, deve essere mantenuta la parte superiore originale (la 'pelle'), ma può essere tagliata per il roll-bar e rivestita.", "riferimento": "Art. 260.2.7"},
    {"domanda": "È permesso rimuovere il sistema di condizionamento dell'aria?", "risposta": "Sì, è permesso rimuoverlo in tutte le classi del Gruppo Rally.", "riferimento": "Art. 260.2.1"},
    {"domanda": "Il sedile del pilota può essere fissato direttamente al pavimento?", "risposta": "No, deve essere fissato tramite supporti omologati conformi all'Articolo 253.16.", "riferimento": "Art. 253.16"},
    {"domanda": "Si possono aggiungere dei poggiapiedi per pilota e navigatore?", "risposta": "Sì, sono liberi purché non ostacolino l'accesso ai comandi o l'uscita.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Il volante deve essere quello di serie?", "risposta": "No, è libero, e solitamente viene installato un mozzo a sgancio rapido.", "riferimento": "Art. 260.2.5"},
    {"domanda": "È possibile installare vetri laterali fissi (non apribili)?", "risposta": "Sì, se in policarbonato e dotati di finestrino scorrevole (sliding window) conforme.", "riferimento": "Art. 260.2.7"},

    # --- 17. IMPIANTO ELETTRICO E BATTERIA ---
    {"domanda": "Dove può essere posizionata la batteria se spostata dall'originale?", "risposta": "Deve essere installata dietro i sedili, in una posizione omologata in VR.", "riferimento": "Art. 260.2.8"},
    {"domanda": "Che tipo di batteria è obbligatoria se installata nell'abitacolo?", "risposta": "Deve essere obbligatoriamente del tipo 'a secco' (dry cell).", "riferimento": "Art. 260.2.8"},
    {"domanda": "Come deve essere fissata la batteria se spostata?", "risposta": "Tramite una sede metallica e due staffe isolate con bulloni da almeno 10mm.", "riferimento": "Art. 260.2.8"},
    {"domanda": "È obbligatorio un display per il pilota?", "risposta": "Sì, solitamente è integrato nel kit omologato VR e fornisce i dati vitali del motore.", "riferimento": "Art. 260.2.8"},
    {"domanda": "Si possono aggiungere sensori di pressione pneumatici (TPMS)?", "risposta": "Sì, se non trasmettono dati in tempo reale vietati dal regolamento di gara.", "riferimento": "Art. 252.1.g"},

    # --- 18. SICUREZZA (ESTINZIONE E ROLL-BAR) ---
    {"domanda": "Il sistema di estinzione può essere a comando manuale?", "risposta": "Deve essere presente sia un sistema fisso automatico/manuale che un estintore brandeggiabile.", "riferimento": "Art. 253.7"},
    {"domanda": "È permesso modificare il roll-bar omologato dal costruttore?", "risposta": "Assolutamente no. Qualsiasi modifica invalida l'omologazione della vettura.", "riferimento": "Art. 260.1"},
    {"domanda": "Cosa indica la placca di identificazione sul roll-bar?", "risposta": "Il costruttore, il numero di serie e l'omologazione specifica FIA/ASN.", "riferimento": "Art. 253.8"},
    {"domanda": "Le protezioni per le gambe (leg protections) sono obbligatorie?", "risposta": "Sì, nelle classi superiori del Gruppo Rally sono spesso integrate nei pannelli porta omologati.", "riferimento": "Art. 260.2.7"},

    # --- 19. REGOLE AMMINISTRATIVE E PESI ---
    {"domanda": "Cosa succede se una vettura Rally4 pesa meno di 1080 kg alle verifiche?", "risposta": "Viene squalificata o deve aggiungere zavorra sigillata per rientrare nel peso.", "riferimento": "Art. 260.1"},
    {"domanda": "Il peso minimo viene verificato con o senza carburante?", "risposta": "Viene verificato nelle condizioni in cui si trova al termine della prova (solitamente con pochissimo carburante).", "riferimento": "Art. 252.2.1"},
    {"domanda": "La fiche d'omologazione deve essere presente a bordo?", "risposta": "Sì, l'originale o una copia autenticata deve essere esibita ad ogni verifica.", "riferimento": "Art. 251.2.1"},

    # --- 20. DETTAGLI MECCANICI FINALI ---
    {"domanda": "Si può usare il magnesio per la scatola del cambio?", "risposta": "Solo se il pezzo omologato dal costruttore in VR lo prevede.", "riferimento": "Art. 260.2.2"},
    {"domanda": "Le vetture Rally3 possono avere il ripartitore di coppia regolabile?", "risposta": "No, la ripartizione è fissa secondo quanto omologato.", "riferimento": "Art. 260.2.2"},
    {"domanda": "Il sistema di scarico deve avere un'uscita singola?", "risposta": "Sì, a meno che l'omologazione VR non preveda diversamente.", "riferimento": "Art. 260.2.1.n"},
    {"domanda": "Si possono usare cuscinetti ruota in ceramica?", "risposta": "No, sono vietati (Art. 252.10).", "riferimento": "Art. 260.2.6"},
    {"domanda": "È possibile modificare la geometria dello sterzo?", "risposta": "No, è definita dai componenti (bracci e montanti) omologati VR.", "riferimento": "Art. 260.2.5"},
    {"domanda": "Si può aggiungere un serbatoio per il lavavetri più grande?", "risposta": "Sì, la capacità e la posizione sono libere (spesso spostato nell'abitacolo).", "riferimento": "Art. 260.2.7"},
    {"domanda": "I paraspruzzi sono obbligatori su asfalto?", "risposta": "Dipende dal regolamento particolare della gara, ma la vettura deve avere gli attacchi.", "riferimento": "Art. 252.7.7"},
    {"domanda": "Si può cambiare il fornitore del catalizzatore?", "risposta": "No, deve essere quello indicato nella fiche d'omologazione o un modello FIA equivalente autorizzato.", "riferimento": "Art. 260.2.1.n"},
    {"domanda": "Qual è il limite fonometrico per queste vetture?", "risposta": "103 dB(A) a 3500 giri/min, salvo diverse norme locali più restrittive.", "riferimento": "Art. 252.3.6"},
    {"domanda": "Nelle Rally5, si può montare una scatola guida più corta?", "risposta": "Solo se è stata omologata come Variante Rally (VRa5).", "riferimento": "Art. 260.2.5"},
    {"domanda": "Le cinture di sicurezza devono essere a quanti punti?", "risposta": "Almeno a 6 punti, omologate FIA 8853-2016.", "riferimento": "Art. 253.6"},
    {"domanda": "Si può installare un sistema di riscaldamento supplementare per il parabrezza?", "risposta": "Sì, tramite resistenze elettriche nel vetro (se omologato) o soffiatori specifici.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Il tappo del serbatoio deve essere a prova di perdite?", "risposta": "Sì, deve essere un modello a chiusura ermetica e spesso dotato di protezione stagna.", "riferimento": "Art. 252.9.8"},
    {"domanda": "Si possono asportare le cerniere delle porte?", "risposta": "No, devono restare funzionali e originali.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Qual è il materiale ammesso per i tubi freno?", "risposta": "Tubi flessibili con treccia metallica (tipo aeronautico).", "riferimento": "Art. 260.2.4"},
    {"domanda": "Si può modificare il tunnel della scocca per far passare lo scarico?", "risposta": "Solo se la modifica è parte dell'omologazione VR della vettura.", "riferimento": "Art. 260.2.7"},
    {"domanda": "Le vetture Rally4 e Rally3 hanno la telemetria?", "risposta": "No, la trasmissione dati in tempo reale dalla vettura ai box è vietata.", "riferimento": "Art. 252.1.g"},
    {"domanda": "Si possono forare i componenti delle sospensioni per alleggerirli?", "risposta": "Assolutamente no, è vietata qualsiasi manomissione dei pezzi omologati.", "riferimento": "Art. 260.1"},
    {"domanda": "Il cric a bordo è obbligatorio?", "risposta": "Sì, deve essere fissato solidamente e capace di sollevare la vettura in sicurezza.", "riferimento": "Art. 253.10"},
    {"domanda": "Si può usare il sistema idraulico del cambio per sollevare la macchina?", "risposta": "No, i martinetti idraulici di bordo sono indipendenti (se presenti e omologati).", "riferimento": "Art. 260.2.7"},
    {"domanda": "È possibile usare benzina del distributore stradale?", "risposta": "Sì, purché rispetti i parametri FIA (Art. 252.9), ma solitamente si usano benzine racing Panta/Magigas.", "riferimento": "Art. 252.9"},
    {"domanda": "Si può cambiare la posizione del comando estintore esterno?", "risposta": "Deve essere situato vicino alla base del montante del parabrezza ed essere segnalato dalla lettera 'E'.", "riferimento": "Art. 253.7.2"},
    {"domanda": "I sedili hanno una data di scadenza?", "risposta": "Sì, solitamente 5 anni dalla data di produzione (estendibili a 10 se omologazione 8862-2009).", "riferimento": "Art. 253.16"},
    {"domanda": "Le protezioni in schiuma sulle barre del roll-bar sono libere?", "risposta": "No, devono essere conformi alla norma FIA 8857-2001 Tipo A.", "riferimento": "Art. 253.8.3.5"},
    {"domanda": "Si può rimuovere lo specchietto retrovisore interno?", "risposta": "No, deve essere presente.", "riferimento": "Art. 260.2.7"},
    {"domanda": "I fari supplementari devono essere coperti di giorno?", "risposta": "Non è obbligatorio per regolamento tecnico, ma consigliato per protezione.", "riferimento": "Art. 260.2.8"},
    {"domanda": "Si può usare un sistema di navigazione GPS?", "risposta": "Sì, purché non riceva dati vietati o assistenza esterna illegale.", "riferimento": "Art. 252.1"},
    {"domanda": "Le portiere devono aprirsi dall'esterno?", "risposta": "Sì, sempre e senza attrezzi.", "riferimento": "Art. 253.10"},
    {"domanda": "È possibile cambiare il colore della carrozzeria?", "risposta": "Sì, la livrea è libera.", "riferimento": "Art. 260.1"},
    {"domanda": "Chi è responsabile della conformità della vettura?", "risposta": "Il concorrente (iscritto).", "riferimento": "Art. 251.1.2"},
    {"domanda": "In caso di incidente grave, il roll-bar può essere riparato?", "risposta": "No, deve essere sostituito e la scocca ricontrollata o sostituita.", "riferimento": "Art. 253.8"}
]

# Database totale 150 domande Articolo 260
domande_db_260 = domande_260_blocco1 + domande_260_blocco2 + domande_260_blocco3

# art_260d_database.py

domande_db_260d = [
    # --- GENERALITÀ E DEFINIZIONI ---
    {"domanda": "A quale gruppo di vetture si applica l'Articolo 260-D?", "risposta": "Alle vetture del Gruppo R3T sovralimentate a benzina.", "riferimento": "Art. 260-D [cite: 3, 13]"},
    {"domanda": "In caso di divergenze sulla traduzione del testo R3T, quale versione prevale?", "risposta": "Prevale esclusivamente il testo originale FIA in francese o inglese.", "riferimento": "Art. 260-D [cite: 5]"},
    {"domanda": "Quali sono le caratteristiche tecniche base delle vetture R3T?", "risposta": "Vetture da Turismo o Grande Produzione di Serie, motore sovralimentato, 2 ruote motrici.", "riferimento": "Art. 260-D Art. 01-2 [cite: 11]"},
    {"domanda": "Quale fiche di omologazione deve essere utilizzata per le R3T?", "risposta": "La fiche di base Gruppo A e Gruppo N completata dalla fiche VR R3T.", "riferimento": "Art. 260-D Art. 02-10 [cite: 11]"},
    {"domanda": "Qual è il limite di cilindrata per la classe R3T?", "risposta": "Fino a 1.620 cm³.", "riferimento": "Art. 260-D Art. 103-1 [cite: 16, 36]"},
    {"domanda": "Viene applicato un coefficiente per il calcolo della cilindrata nelle R3T?", "risposta": "No, non è previsto alcun coefficiente per il calcolo della cilindrata.", "riferimento": "Art. 260-D [cite: 17]"},
    
    # --- MATERIALI E COSTRUZIONE ---
    {"domanda": "Qual è il limite del modulo di elasticità specifico per i pezzi liberi?", "risposta": "È vietato l'uso di materiali con modulo superiore a 40Gpa/g/cm³, salvo specifiche eccezioni.", "riferimento": "Art. 260-D Art. 03-1 [cite: 11]"},
    {"domanda": "Quali componenti possono eccedere il limite del modulo di elasticità di 40Gpa/g/cm³?", "risposta": "Candele, rivestimento scarico, turbina pompa acqua, pastiglie freni, rivestimento cilindri pinze, cuscinetti e sensori.", "riferimento": "Art. 260-D Art. 03-1/03-5 [cite: 11]"},
    {"domanda": "Qual è il limite UTS per le leghe non a base di ferro nei pezzi liberi?", "risposta": "Il punto di rottura specifico massimo (UTS) non deve superare 0,24 Mpa/kg/m³.", "riferimento": "Art. 260-D Art. 03-5 [cite: 11]"},
    
    # --- PESO E DIMENSIONI ---
    {"domanda": "Qual è il peso minimo di una vettura R3T per gare su asfalto o sterrato?", "risposta": "1080 kg.", "riferimento": "Art. 260-D Art. 201-1 [cite: 38]"},
    
    # --- MOTORE E SOVRALIMENTAZIONE ---
    {"domanda": "Qual è il rialesaggio massimo permesso per il blocco cilindri?", "risposta": "0,6 mm rispetto all'alesaggio d'origine, senza superare la classe di cilindrata.", "riferimento": "Art. 260-D Art. 300-5 [cite: 39]"},
    {"domanda": "È permessa la spianatura della testata e del blocco cilindri?", "risposta": "Sì, la spianatura di entrambi è autorizzata.", "riferimento": "Art. 260-D Art. 300-5 [cite: 39]"},
    {"domanda": "Qual è il diametro interno massimo della flangia per il turbocompressore?", "risposta": "29 mm.", "riferimento": "Art. 260-D Art. 304-2 [cite: 39]"},
    {"domanda": "Qual è il diametro esterno massimo della flangia del turbo?", "risposta": "35 mm.", "riferimento": "Art. 260-D Art. 304-2 [cite: 39]"},
    {"domanda": "In caso di sovralimentazione a doppio stadio, dove va montata la flangia?", "risposta": "A monte del primo turbo attraversato dall'aria.", "riferimento": "Art. 260-D Art. 304-2 [cite: 39]"},
    {"domanda": "Quali sono le dimensioni della flangia per un motore con due compressori in parallelo?", "risposta": "Diametro interno max 20,5 mm e diametro esterno max 26,5 mm per ogni compressore.", "riferimento": "Art. 260-D Art. 304-2 [cite: 39]"},
    {"domanda": "È permesso l'uso di un sistema di polverizzazione dell'acqua sull'intercooler?", "risposta": "Sì, se il sistema è omologato in VR.", "riferimento": "Art. 260-D Art. 304-2-bis [cite: 39]"},
    {"domanda": "Qual è il numero massimo di cilindri ammesso per le R3T?", "risposta": "Il numero è limitato a 4.", "riferimento": "Art. 260-D Art. 305-2 [cite: 39]"},
    
    # --- ELETTRONICA E INIEZIONE ---
    {"domanda": "Qual è la pressione massima per il circuito carburante ad alta pressione (iniezione diretta)?", "risposta": "200 bar medi su un ciclo.", "riferimento": "Art. 260-D Art. 324-a1 [cite: 39]"},
    {"domanda": "Qual è la pressione massima per il circuito carburante a bassa pressione?", "risposta": "8 bar.", "riferimento": "Art. 260-D Art. 324-a1 [cite: 39]"},
    {"domanda": "Quali sensori o attuatori possono essere utilizzati sull'ECU?", "risposta": "Solo quelli espressamente omologati in VR.", "riferimento": "Art. 260-D Art. 324-a3 [cite: 39]"},
    {"domanda": "È permesso modificare i cablaggi elettrici nelle R3T?", "risposta": "Sì, i cablaggi sono liberi.", "riferimento": "Art. 260-D Art. 324-a3 [cite: 39]"},
    {"domanda": "Sistemi di iniezione supplementari (es. acqua) sono ammessi?", "risposta": "No, tutti i sistemi di iniezione supplementari sono vietati.", "riferimento": "Art. 260-D Art. 324-a0 [cite: 39]"},
    
    # --- MECCANICA E SCARICO ---
    {"domanda": "Qual è l'alzata massima consentita per gli alberi a camme?", "risposta": "11 mm.", "riferimento": "Art. 260-D Art. 325-1 [cite: 43]"},
    {"domanda": "I sistemi VVT o Valvetronic sono ammessi?", "risposta": "Sì, se sono originali; possono anche essere resi inoperanti.", "riferimento": "Art. 260-D Art. 325-1 [cite: 43]"},
    {"domanda": "Qual è lo spessore minimo dei tubi dello scarico?", "risposta": "0,9 mm (misurato in una parte non curva).", "riferimento": "Art. 260-D Art. 328-p2 [cite: 43]"},
    {"domanda": "Qual è il diametro interno equivalente massimo per la sezione dello scarico?", "risposta": "70 mm.", "riferimento": "Art. 260-D Art. 328-p2 [cite: 43]"},
    {"domanda": "Dove deve essere posizionato il nucleo del convertitore catalitico?", "risposta": "A meno di 150 mm davanti all'estremità del tubo di scarico.", "riferimento": "Art. 260-D Art. 328-p7b [cite: 43]"},
    {"domanda": "Quali requisiti deve avere il catalizzatore se non è quello di serie?", "risposta": "Deve essere inserito nella Lista Tecnica n. 8.", "riferimento": "Art. 260-D Art. 328-p7 [cite: 43]"},
    {"domanda": "È obbligatorio che tutto il flusso dell'olio passi per il filtro?", "risposta": "Sì, il montaggio di un filtro funzionante è obbligatorio e tutto il flusso deve attraversarlo.", "riferimento": "Art. 260-D Art. 333-a3 [cite: 43]"},
    
    # --- CIRCUITO CARBURANTE ---
    {"domanda": "Quali specifiche FIA deve rispettare il serbatoio del carburante?", "risposta": "FT3-1999, FT3.5-1999 o FT5-1999.", "riferimento": "Art. 260-D Art. 401-a1b [cite: 47]"},
    {"domanda": "Qual è la capacità minima e massima del serbatoio carburante nei rally?", "risposta": "Minimo 65 litri, massimo 100 litri.", "riferimento": "Art. 260-D Art. 401-a1b [cite: 47]"},
    {"domanda": "È permessa una pompa della benzina di soccorso?", "risposta": "Sì, ma deve funzionare solo come soccorso e non in aggiunta alla principale.", "riferimento": "Art. 260-D Art. 402-a1 [cite: 47]"},
    {"domanda": "Qual è la capacità massima ammessa per un radiatore nel circuito carburante?", "risposta": "1 litro.", "riferimento": "Art. 260-D Art. 402-a1 [cite: 47]"},
    {"domanda": "Cosa è richiesto per separare l'abitacolo dal serbatoio nelle vetture a tre volumi?", "risposta": "Una chiusura o una scatola resistente al fuoco, stagna alle fiamme ed ai liquidi.", "riferimento": "Art. 260-D Art. 401-a1b [cite: 47]"}
]

# domande_261.py - Blocco 1 (1-50)

domande_261_blocco1 = [
    # --- 1. GENERALITÀ E DEFINIZIONE ---
    {"domanda": "A quale categoria si applica l'Articolo 261?", "risposta": "Alle vetture del Gruppo Rally2 (precedentemente note come R5).", "riferimento": "Art. 261.1"},
    {"domanda": "Qual è il limite di cilindrata per le Rally2?", "risposta": "Fino a 1600cc con sovralimentazione (Turbo).", "riferimento": "Art. 261.1"},
    {"domanda": "Quante ruote motrici hanno le Rally2?", "risposta": "Quattro ruote motrici (4WD).", "riferimento": "Art. 261.1"},
    {"domanda": "Qual è il peso minimo regolamentare per una Rally2?", "risposta": "1230 kg (senza equipaggio, con una ruota di scorta).", "riferimento": "Art. 261.1"},
    {"domanda": "Cosa si intende per 'VRa2' nel testo del regolamento?", "risposta": "È l'abbreviazione per la Variante Rally specifica per il Gruppo Rally2.", "riferimento": "Art. 261.2"},
    {"domanda": "Qual è la produzione minima richiesta per il modello base?", "risposta": "2500 esemplari identici in 12 mesi consecutivi.", "riferimento": "Art. 261.1"},

    # --- 2. MOTORE: MECCANICA ---
    {"domanda": "Il blocco motore deve essere quello di serie?", "risposta": "Sì, ma può essere lavorato secondo le prescrizioni della fiche VRa2.", "riferimento": "Art. 261.2.1"},
    {"domanda": "Si può cambiare la testata?", "risposta": "No, deve essere quella originale del motore di serie, sebbene sia permessa la lavorazione dei condotti.", "riferimento": "Art. 261.2.1"},
    {"domanda": "I pistoni sono liberi?", "risposta": "No, devono essere quelli omologati dal costruttore nella variante VRa2.", "riferimento": "Art. 261.2.1.e"},
    {"domanda": "L'albero motore è libero?", "risposta": "No, deve essere quello omologato in VRa2.", "riferimento": "Art. 261.2.1.a"},
    {"domanda": "Si può modificare la corsa del motore?", "risposta": "No, la corsa deve rimanere quella del motore di serie utilizzato per l'omologazione.", "riferimento": "Art. 261.2.1"},
    {"domanda": "L'albero a camme è libero?", "risposta": "No, alzate e profili devono essere quelli omologati in VRa2.", "riferimento": "Art. 261.2.1.c"},
    {"domanda": "Si può eliminare il sistema di distribuzione variabile (VVT)?", "risposta": "Sì, se previsto nell'omologazione VRa2, solitamente bloccandolo o sostituendolo.", "riferimento": "Art. 261.2.1"},
    {"domanda": "Il volano è libero?", "risposta": "No, deve essere il pezzo specifico omologato VRa2.", "riferimento": "Art. 261.2.1.i"},

    # --- 3. SOVRALIMENTAZIONE (TURBO) ---
    {"domanda": "Il turbocompressore è libero?", "risposta": "No, deve essere il modello specifico (spesso un modulo standard) omologato in VRa2.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "Qual è il diametro del restrittore d'aria (flangia) per le Rally2?", "risposta": "32 mm.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "Si può regolare la pressione turbo dall'abitacolo?", "risposta": "Assolutamente no.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "L'intercooler è libero?", "risposta": "No, deve essere quello omologato in VRa2.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "Il sistema di iniezione d'acqua per l'intercooler è ammesso?", "risposta": "No, è vietato.", "riferimento": "Art. 261.2.1.q"},

    # --- 4. ASPIRAZIONE E SCARICO ---
    {"domanda": "Il collettore di aspirazione è libero?", "risposta": "No, deve essere quello specifico omologato in VRa2.", "riferimento": "Art. 261.2.1.h"},
    {"domanda": "Il corpo farfallato deve essere quello di serie?", "risposta": "Deve essere quello omologato, con diametro massimo definito in fiche.", "riferimento": "Art. 261.2.1.h"},
    {"domanda": "Il collettore di scarico è libero?", "risposta": "No, deve essere quello omologato VRa2.", "riferimento": "Art. 261.2.1.n"},
    {"domanda": "È obbligatorio il catalizzatore?", "risposta": "Sì, deve essere un modello omologato FIA.", "riferimento": "Art. 261.2.1.n"},
    {"domanda": "Il terminale di scarico può uscire lateralmente?", "risposta": "Sì, se previsto dall'omologazione VRa2.", "riferimento": "Art. 261.2.1.n"},

    # --- 5. ELETTRONICA E ACCENSIONE ---
    {"domanda": "La centralina (ECU) è libera?", "risposta": "No, deve essere la centralina omologata specifica per quel modello (spesso prodotta da Magneti Marelli o Bosch).", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Il sistema di acquisizione dati è integrato?", "risposta": "Sì, e i dati devono essere accessibili ai commissari tecnici FIA.", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Si possono aggiungere sensori supplementari?", "risposta": "Solo quelli autorizzati e definiti in fiche.", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Le bobine di accensione sono libere?", "risposta": "No, devono essere quelle omologate.", "riferimento": "Art. 261.2.1.l"},

    # --- 6. ALIMENTAZIONE E LUBRIFICAZIONE ---
    {"domanda": "Il serbatoio carburante è quello di serie?", "risposta": "No, è obbligatorio un serbatoio di sicurezza FT3-1999 (o superiore) in posizione specifica.", "riferimento": "Art. 261.2.1.p"},
    {"domanda": "È permesso il carter secco (dry sump)?", "risposta": "No, il sistema deve rimanere a carter umido.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Si può modificare la coppa dell'olio?", "risposta": "Sì, deve essere quella omologata in VRa2.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Il radiatore dell'olio è libero?", "risposta": "No, deve essere quello omologato VRa2.", "riferimento": "Art. 261.2.1.i"},

    # --- 7. RAFFREDDAMENTO ---
    {"domanda": "Il radiatore dell'acqua può essere spostato?", "risposta": "Deve rimanere nel vano motore, ma il modello è quello omologato VRa2.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Si possono asportare le ventole di serie?", "risposta": "Sì, vengono sostituite da ventole racing omologate.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Il serbatoio di espansione è libero?", "risposta": "No, deve essere quello omologato.", "riferimento": "Art. 261.2.1.i"},

    # --- 8. SUPPORTI E ACCESSORI ---
    {"domanda": "I supporti motore sono liberi?", "risposta": "No, devono essere quelli omologati in VRa2.", "riferimento": "Art. 261.2.1.m"},
    {"domanda": "Si può asportare l'alternatore?", "risposta": "No, deve essere presente ma può essere un modello specifico omologato.", "riferimento": "Art. 261.2.1.l"},
    {"domanda": "Le pulegge dei servizi sono libere?", "risposta": "No, devono essere quelle omologate.", "riferimento": "Art. 261.2.1.i"},

    # --- 9. DIMENSIONI E CARROZZERIA ESTERNA ---
    {"domanda": "La larghezza massima della vettura può essere aumentata?", "risposta": "Sì, fino a un massimo di 1820 mm (estensioni dei parafanghi).", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si può modificare il paraurti anteriore?", "risposta": "Sì, per alloggiare l'intercooler e i condotti freni, come da omologazione VRa2.", "riferimento": "Art. 261.2.7"},
    {"domanda": "L'alettone posteriore è libero?", "risposta": "No, deve essere il modello specifico omologato in VRa2.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si possono usare materiali compositi per i parafanghi?", "risposta": "Sì, se previsto dall'omologazione VRa2.", "riferimento": "Art. 261.2.7"},

    # --- 10. REGOLE GENERALI ---
    {"domanda": "Il motore può essere sostituito durante una gara?", "risposta": "Dipende dal regolamento sportivo, ma tecnicamente il blocco è punzonato e deve corrispondere alla fiche.", "riferimento": "Art. 261.2.1"},
    {"domanda": "Si può modificare il rapporto di compressione?", "risposta": "Sì, ma solo entro il valore massimo dichiarato in fiche.", "riferimento": "Art. 261.2.1"},
    {"domanda": "È ammesso l'uso del titanio nel motore?", "risposta": "No, è vietato salvo se presente sul pezzo di serie originale.", "riferimento": "Art. 252.2"},
    {"domanda": "Il basamento può essere risaldato?", "risposta": "Solo per riparazioni che non modifichino le prestazioni o la struttura.", "riferimento": "Art. 252.2"},
    {"domanda": "La velocità massima delle Rally2 è limitata?", "risposta": "Non elettronicamente, ma è limitata dai rapporti del cambio omologati.", "riferimento": "Art. 261.2.2"},
    {"domanda": "Si può usare il sistema anti-lag (ALS)?", "risposta": "Sì, è una caratteristica standard gestita dalla ECU omologata.", "riferimento": "Art. 261.2.1.g"}
]

# domande_261.py - Blocco 2 (51-100)

domande_261_blocco2 = [
    # --- 11. TRASMISSIONE (4WD) ---
    {"domanda": "Quanti rapporti deve avere il cambio di una Rally2?", "risposta": "Il cambio deve essere sequenziale a 5 rapporti più retromarcia.", "riferimento": "Art. 261.2.2.a"},
    {"domanda": "È permesso il cambio al volante (paddle shift)?", "risposta": "No, è obbligatorio l'azionamento manuale tramite leva meccanica.", "riferimento": "Art. 261.2.2.a"},
    {"domanda": "Quanti differenziali autobloccanti sono ammessi?", "risposta": "Due: uno per l'asse anteriore e uno per l'asse posteriore.", "riferimento": "Art. 261.2.2.c"},
    {"domanda": "È ammesso un differenziale centrale regolabile?", "risposta": "No, non è ammesso il differenziale centrale; la ripartizione è gestita da un sistema di rinvio meccanico senza differenziale intermedio.", "riferimento": "Art. 261.2.2.c"},
    {"domanda": "Il sistema di sgancio della trazione posteriore è obbligatorio?", "risposta": "Sì, quando si aziona il freno a mano idraulico, la trazione posteriore deve essere disconnessa automaticamente.", "riferimento": "Art. 261.2.2.c"},
    {"domanda": "Si possono usare differenziali a controllo elettronico?", "risposta": "No, sono ammessi solo differenziali meccanici a dischi (tipo LSD).", "riferimento": "Art. 261.2.2.c"},
    {"domanda": "La frizione è libera?", "risposta": "No, deve essere un modello specifico omologato in VRa2 (solitamente bidisco cerametallica).", "riferimento": "Art. 261.2.2.b"},
    {"domanda": "Gli alberi di trasmissione sono liberi?", "risposta": "No, devono essere quelli omologati in VRa2.", "riferimento": "Art. 261.2.2.d"},

    # --- 12. SOSPENSIONI ---
    {"domanda": "È permesso modificare la geometria delle sospensioni?", "risposta": "Sì, ma solo entro i limiti dei componenti (bracci e montanti) omologati in VRa2.", "riferimento": "Art. 261.2.3"},
    {"domanda": "Qual è il numero massimo di regolazioni per gli ammortizzatori?", "risposta": "Sono permessi ammortizzatori a 3 vie regolabili.", "riferimento": "Art. 261.2.3.b"},
    {"domanda": "È ammesso il sistema di raffreddamento degli ammortizzatori?", "risposta": "No, è vietato.", "riferimento": "Art. 261.2.3.b"},
    {"domanda": "Si possono aggiungere bombolette di gas esterne agli ammortizzatori?", "risposta": "Sì, se fanno parte del modello omologato VRa2.", "riferimento": "Art. 261.2.3.b"},
    {"domanda": "Le molle delle sospensioni sono libere?", "risposta": "Sì, nel senso che il costruttore fornisce un catalogo di molle (K variabile) omologate.", "riferimento": "Art. 261.2.3.a"},
    {"domanda": "Si possono asportare le barre antirollio?", "risposta": "Sì, o sostituirle con quelle omologate di diverso diametro.", "riferimento": "Art. 261.2.3.d"},
    {"domanda": "I bracci delle sospensioni possono essere in alluminio?", "risposta": "Solo se il pezzo omologato VRa2 è in tale materiale (solitamente acciaio o alluminio forgiato).", "riferimento": "Art. 261.2.3.c"},
    {"domanda": "Si possono usare cuscinetti a snodo sferico (Uniball)?", "risposta": "Sì, sono lo standard per tutti i punti di articolazione omologati.", "riferimento": "Art. 261.2.3.c"},

    # --- 13. FRENI ---
    {"domanda": "Qual è il diametro massimo dei dischi freno per l'asfalto?", "risposta": "355 mm (anteriore e posteriore).", "riferimento": "Art. 261.2.4"},
    {"domanda": "Qual è il diametro massimo dei dischi freno per la terra?", "risposta": "300 mm.", "riferimento": "Art. 261.2.4"},
    {"domanda": "Le pinze freno sono uguali per tutti i modelli Rally2?", "risposta": "No, ma sono spesso modelli standard di fornitori come Alcon o Brembo, omologati in VRa2.", "riferimento": "Art. 261.2.4"},
    {"domanda": "Il pedale del freno può essere regolato dal pilota?", "risposta": "Sì, la pedaliera (box pedalier) è regolabile per posizione e bilanciamento.", "riferimento": "Art. 261.2.4"},
    {"domanda": "Il raffreddamento dei freni ad acqua è permesso?", "risposta": "No, è vietato.", "riferimento": "Art. 261.2.4"},
    {"domanda": "È permesso il raffreddamento tramite ventole elettriche?", "risposta": "No, è permesso solo tramite condotti d'aria passivi omologati.", "riferimento": "Art. 261.2.4"},
    {"domanda": "Il freno a mano deve essere idraulico?", "risposta": "Sì, con leva verticale specifica omologata.", "riferimento": "Art. 261.2.4"},

    # --- 14. RUOTE E PNEUMATICI ---
    {"domanda": "Qual è la dimensione dei cerchi per asfalto?", "risposta": "8 x 18 pollici.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Qual è la dimensione dei cerchi per terra?", "risposta": "7 x 15 pollici.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Qual è il peso minimo di un cerchio da 18 pollici?", "risposta": "8.9 kg.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Si possono usare cerchi in magnesio?", "risposta": "Sì, il materiale dei cerchi da 18\" è libero purché fuso.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Quante ruote di scorta si possono portare a bordo?", "risposta": "Massimo due.", "riferimento": "Art. 261.1"},

    # --- 15. CARROZZERIA E AERODINAMICA ---
    {"domanda": "Si può modificare il fondo della vettura (piatto)?", "risposta": "No, è vietato rendere il fondo piatto tra l'asse anteriore e posteriore.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Le prese d'aria sul paraurti possono essere chiuse con nastro?", "risposta": "Solo parzialmente e per motivi di gestione termica documentati.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Il lunotto posteriore può essere in policarbonato?", "risposta": "Sì, minimo 3 mm di spessore.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si possono aggiungere appendici aerodinamiche alle ruote (estrattori)?", "risposta": "No, è vietato.", "riferimento": "Art. 261.2.6"},

    # --- 16. STERZO ---
    {"domanda": "La scatola sterzo è quella di serie?", "risposta": "No, è un'unità da competizione omologata con rapporto corto.", "riferimento": "Art. 261.2.5"},
    {"domanda": "Si può cambiare il servosterzo da idraulico a elettrico?", "risposta": "Sì, se l'unità è quella omologata dal costruttore in VRa2.", "riferimento": "Art. 261.2.5"},

    # --- 17. SICUREZZA SPECIFICA ---
    {"domanda": "Il roll-bar deve rinforzare i punti di attacco delle sospensioni?", "risposta": "Sì, la struttura deve collegarsi ai duomi anteriori e posteriori per aumentare la rigidezza torsionale.", "riferimento": "Art. 261.2.7"},
    {"domanda": "È obbligatorio l'uso di pannelli anti-intrusione nelle porte?", "risposta": "Sì, solitamente integrati nei pannelli porta in carbonio omologati.", "riferimento": "Art. 261.2.7"},

    # --- 18. DETTAGLI TECNICI ---
    {"domanda": "Qual è la capacità massima del serbatoio carburante?", "risposta": "Solitamente tra 80 e 85 litri, come definito in fiche d'omologazione.", "riferimento": "Art. 261.2.1.p"},
    {"domanda": "Si può usare il titanio per i componenti delle sospensioni?", "risposta": "Assolutamente no.", "riferimento": "Art. 252.2"},
    {"domanda": "Il sistema di lubrificazione della turbina è separato?", "risposta": "No, utilizza l'olio motore.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "È possibile usare un cruscotto digitale?", "risposta": "Sì, è lo standard omologato per visualizzare i dati della ECU.", "riferimento": "Art. 261.2.8"},
    {"domanda": "I mozzi ruota possono essere a dado singolo (monodado)?", "risposta": "No, devono avere 5 prigionieri e dadi come il modello di serie.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Si può regolare l'altezza da terra dall'abitacolo?", "risposta": "No, è vietato qualsiasi sistema di regolazione attiva delle sospensioni.", "riferimento": "Art. 261.2.3"},
    {"domanda": "Le protezioni dei passaruota (paraspruzzi) sono obbligatorie?", "risposta": "Sì, devono coprire l'intera larghezza dello pneumatico.", "riferimento": "Art. 252.7.7"},
    {"domanda": "Si può usare un sistema di monitoraggio della temperatura freni?", "risposta": "Sì, tramite sensori a infrarossi collegati al sistema di acquisizione dati omologato.", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Il coperchio del serbatoio deve essere all'interno di una paratia?", "risposta": "Sì, se è alloggiato nell'abitacolo deve essere isolato da un contenitore stagno.", "riferimento": "Art. 252.9.8"},
    {"domanda": "Si possono sostituire i giunti CV (omocinetici)?", "risposta": "Sì, con quelli rinforzati omologati in VRa2.", "riferimento": "Art. 261.2.2.d"},
    {"domanda": "È ammesso il comando del cambio sequenziale pneumatico?", "risposta": "No, solo meccanico.", "riferimento": "Art. 261.2.2.a"},
    {"domanda": "Si può cambiare la posizione del radiatore intercooler?", "risposta": "No, deve rispettare la posizione definita in fiche VRa2.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "L'uso di fibra di carbonio è permesso per i bracci sospensione?", "risposta": "No, è vietato per i componenti strutturali della sospensione.", "riferimento": "Art. 252.2"},
    {"domanda": "Si può modificare il passo della vettura?", "risposta": "Solo entro la tolleranza ammessa rispetto alla fiche d'omologazione base.", "riferimento": "Art. 261.1"}
]

# domande_261.py - Blocco 3 (101-150)

domande_261_blocco3 = [
    # --- 16. ABITACOLO E CARROZZERIA INTERNA ---
    {"domanda": "Si può rimuovere il cruscotto originale in una Rally2?", "risposta": "No, la parte superiore del cruscotto deve essere quella originale (la pelle esterna), ma può essere adattata per il roll-bar.", "riferimento": "Art. 261.2.7"},
    {"domanda": "I pannelli delle portiere devono essere quelli di serie?", "risposta": "No, devono essere sostituiti con pannelli in composito (carbonio/kevlar) omologati in VRa2 per alloggiare le protezioni laterali.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si può spostare il sedile del pilota oltre il montante centrale (B)?", "risposta": "Sì, la posizione dei sedili è definita nell'omologazione VRa2, spesso arretrata per il bilanciamento pesi.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Il tunnel centrale della scocca può essere modificato?", "risposta": "Sì, è permesso modificarlo per far passare l'albero di trasmissione e lo scarico, come da fiche VRa2.", "riferimento": "Art. 261.2.7"},
    {"domanda": "È permesso l'uso del policarbonato per il parabrezza?", "risposta": "No, il parabrezza deve essere obbligatoriamente in vetro stratificato.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si possono installare vetri laterali fissi?", "risposta": "Sì, se in policarbonato con spessore minimo 3 mm e dotati di finestrino scorrevole omologato.", "riferimento": "Art. 261.2.7"},

    # --- 17. IMPIANTO ELETTRICO E BATTERIA ---
    {"domanda": "Dove deve essere posizionata la batteria nelle Rally2?", "risposta": "Nella posizione specifica definita dall'estensione VRa2 (solitamente dietro i sedili).", "riferimento": "Art. 261.2.8"},
    {"domanda": "La batteria deve essere di un tipo particolare?", "risposta": "Sì, deve essere del tipo 'a secco' (dry cell).", "riferimento": "Art. 261.2.8"},
    {"domanda": "Come deve essere fissata la batteria?", "risposta": "Tramite una sede metallica e due staffe isolate con bulloni da 10 mm e contropiastre da 20 cm².", "riferimento": "Art. 261.2.8"},
    {"domanda": "È obbligatorio un Power Distribution Module (PDM)?", "risposta": "Sì, le Rally2 utilizzano solitamente un sistema a stato solido per gestire i carichi elettrici senza fusibili tradizionali.", "riferimento": "Art. 261.2.8"},

    # --- 18. SICUREZZA (ESTINZIONE E PROTEZIONI) ---
    {"domanda": "Qual è il requisito per l'estinzione fissa?", "risposta": "Deve essere conforme all'Art. 253.7, con ugelli che coprono sia il vano motore che l'abitacolo.", "riferimento": "Art. 253.7"},
    {"domanda": "Le barre anti-intrusione laterali del roll-bar sono libere?", "risposta": "No, devono seguire lo schema specifico omologato FIA per le Rally2.", "riferimento": "Art. 261.2.7"},
    {"domanda": "È obbligatorio il sistema di segnalazione SOS/OK (Tracking)?", "risposta": "Sì, deve esserci spazio e cablaggio per il sistema GPS/Tracking fornito dall'organizzatore.", "riferimento": "Art. 253.18"},
    {"domanda": "Si può modificare l'imbottitura del roll-bar?", "risposta": "No, deve essere quella conforme alla norma FIA 8857-2001 Tipo A.", "riferimento": "Art. 253.8.3.5"},

    # --- 19. REGOLE AMMINISTRATIVE E VERIFICHE ---
    {"domanda": "I commissari tecnici possono scaricare i dati della ECU?", "risposta": "Sì, il concorrente deve fornire i mezzi per scaricare i dati e il software di analisi se richiesto.", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Cosa succede se la vettura non rispetta il peso minimo di 1230 kg?", "risposta": "Viene applicata una penalità o l'esclusione, come previsto dal codice sportivo.", "riferimento": "Art. 261.1"},
    {"domanda": "È possibile usare zavorre?", "risposta": "Sì, ma devono essere blocchi unici, fissati con bulloni e sigillati dai commissari.", "riferimento": "Art. 252.2.2"},
    {"domanda": "La fiche d'omologazione deve essere originale?", "risposta": "Sì, o una copia autenticata dall'ASN o scaricata ufficialmente con ologramma.", "riferimento": "Art. 251.2.1"},

    # --- 20. MISCELLANEA TECNICA ---
    {"domanda": "Qual è la pressione massima consentita nel sistema di alimentazione?", "risposta": "È definita nella fiche VRa2 (solitamente legata all'iniezione diretta, circa 200 bar).", "riferimento": "Art. 261.2.1.p"},
    {"domanda": "Si possono aggiungere radiatori per il cambio?", "risposta": "Sì, se omologati come parte del kit VRa2.", "riferimento": "Art. 261.2.2"},
    {"domanda": "È ammesso il sistema di gonfiaggio pneumatici automatico?", "risposta": "No, assolutamente vietato.", "riferimento": "Art. 261.2.6"},
    {"domanda": "Si può usare il magnesio per la scatola del differenziale?", "risposta": "Sì, se il componente omologato in VRa2 lo prevede.", "riferimento": "Art. 261.2.2.c"},
    {"domanda": "Il volante deve avere i pulsanti di controllo (Paddles)?", "risposta": "Il volante può avere pulsanti per funzioni come ALS, Launch, tergicristalli, ma non per il cambio.", "riferimento": "Art. 261.2.8"},
    {"domanda": "È possibile usare un sistema di visione notturna?", "risposta": "No, solo i fari supplementari omologati.", "riferimento": "Art. 261.2.8"},
    {"domanda": "Si può rimuovere lo specchietto interno se c'è una telecamera?", "risposta": "No, lo specchietto fisico deve essere presente e funzionale.", "riferimento": "Art. 261.2.7"},
    {"domanda": "La valvola pop-off del turbo deve essere piombata?", "risposta": "Sì, la FIA può richiedere la piombatura di componenti critici del sistema di sovralimentazione.", "riferimento": "Art. 261.2.1.q"},
    {"domanda": "Il numero di telaio deve essere visibile?", "risposta": "Sì, deve essere quello originale e facilmente accessibile per il controllo.", "riferimento": "Art. 261.1"},
    {"domanda": "Si possono asportare i fari retrattili per fari fissi?", "risposta": "Solo se previsto da una variante specifica omologata.", "riferimento": "Art. 261.2.8"},
    {"domanda": "Qual è la distanza minima da terra?", "risposta": "Non c'è un valore fisso, ma nessuna parte meccanica deve toccare terra con le gomme sgonfie.", "riferimento": "Art. 252.2"},
    {"domanda": "Si può usare benzina con etanolo (E85)?", "risposta": "Solo se la vettura è omologata per tale carburante e conforme all'Art. 252.9.", "riferimento": "Art. 252.9"},
    {"domanda": "Quanti kit di fari supplementari si possono montare?", "risposta": "Solitamente una 'fariera' principale più due 'corner lights' laterali.", "riferimento": "Art. 261.2.8"},
    {"domanda": "Si possono forare i cerchi per raffreddare i freni?", "risposta": "Assolutamente no.", "riferimento": "Art. 261.2.6"},
    {"domanda": "È ammesso il sistema di sollevamento pneumatico?", "risposta": "Sì, è uno standard sulle Rally2 per facilitare il cambio gomme.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si può modificare la forma delle maniglie esterne?", "risposta": "No, devono rimanere quelle di serie.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Il serbatoio dell'olio può essere spostato nell'abitacolo?", "risposta": "Solo se contenuto in una paratia stagna e omologato VRa2.", "riferimento": "Art. 261.2.1.i"},
    {"domanda": "Si può usare un sistema di riscaldamento elettrico per il parabrezza?", "risposta": "Sì, se omologato.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Il pedale dell'acceleratore può essere cambiato?", "risposta": "Sì, solitamente si usa un'unità fly-by-wire omologata.", "riferimento": "Art. 261.2.1.g"},
    {"domanda": "Le cinture di sicurezza devono essere cambiate dopo un urto?", "risposta": "Sì, è obbligatorio se l'urto è stato di forte entità.", "riferimento": "Art. 253.6"},
    {"domanda": "Si possono verniciare i componenti della sospensione?", "risposta": "Sì, ma non deve impedire il rilevamento di eventuali crepe.", "riferimento": "Art. 252.2"},
    {"domanda": "È permesso l'uso di telecamere per la retromarcia?", "risposta": "Sì, se installate in modo sicuro.", "riferimento": "Art. 261.2.8"},
    {"domanda": "I cuscinetti della trasmissione sono liberi?", "risposta": "No, devono essere quelli previsti dal costruttore.", "riferimento": "Art. 261.2.2"},
    {"domanda": "Si può aggiungere un sistema di raffreddamento per il pilota?", "risposta": "Sì, tipo 'cool-shirt' o ventilatori, purché installati in sicurezza.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Qual è lo spessore minimo della piastra paracoppa?", "risposta": "Non definito univocamente, ma deve resistere alle sollecitazioni della categoria.", "riferimento": "Art. 261.2.7"},
    {"domanda": "Si possono asportare le guarnizioni delle porte?", "risposta": "No, devono essere presenti.", "riferimento": "Art. 261.2.7"},
    {"domanda": "È possibile usare un freno a mano a pulsante?", "risposta": "No, deve essere a leva meccanica che agisce sull'impianto idraulico.", "riferimento": "Art. 261.2.4"},
    {"domanda": "Il catalizzatore deve essere posizionato dove?", "risposta": "Nella linea di scarico, in conformità con il disegno omologato in VRa2.", "riferimento": "Art. 261.2.1.n"},
    {"domanda": "Si possono cambiare i rapporti del cambio per ogni gara?", "risposta": "No, si possono usare solo i rapporti omologati (solitamente c'è un'unica cascata di marce).", "riferimento": "Art. 261.2.2.a"},
    {"domanda": "La larghezza dei pneumatici è fissa?", "risposta": "Sì, è definita dal regolamento per asfalto (8\") e terra (7\").", "riferimento": "Art. 261.2.6"},
    {"domanda": "È permesso l'uso di dati biometrici del pilota?", "risposta": "Sì, se per fini medici o di sicurezza, ma non per la gestione della vettura.", "riferimento": "Art. 252.1"},
    {"domanda": "Chi decide l'interpretazione finale del regolamento?", "risposta": "La FIA, tramite le sue decisioni tecniche o il WMSC.", "riferimento": "Art. 261 (Premessa)"}
]

# Database totale 150 domande Rally2
domande_db_261 = domande_261_blocco1 + domande_261_blocco2 + domande_261_blocco3

# domande_262.py - Blocco 1 (1-50)

domande_262_blocco1 = [
    # --- 1. DEFINIZIONE E AMMISSIBILITÀ ---
    {"domanda": "Cosa identifica la sigla TCN nell'Articolo 262?", "risposta": "Vetture da Turismo Nazionale (Touring Car National).", "riferimento": "Art. 262.1"},
    {"domanda": "Qual è lo scopo principale del regolamento TCN?", "risposta": "Definire specifiche tecniche per vetture turismo destinate a campionati nazionali, spesso armonizzate con regolamenti internazionali come il TCR.", "riferimento": "Art. 262.1"},
    {"domanda": "Quali articoli dell'Allegato J sono complementari al 262?", "risposta": "Gli Articoli 251, 252 e 253.", "riferimento": "Art. 262.1"},
    {"domanda": "Le vetture TCN devono essere derivate dalla serie?", "risposta": "Sì, devono derivare da un modello di produzione di grande serie (minimo 2500 esemplari).", "riferimento": "Art. 262.2"},
    {"domanda": "È ammessa la trazione integrale nelle TCN2?", "risposta": "No, solitamente le TCN (come le TCR) sono a trazione anteriore (2WD).", "riferimento": "Art. 262.1"},

    # --- 2. MOTORE ---
    {"domanda": "Qual è la cilindrata massima tipica per un motore TCN sovralimentato?", "risposta": "2000 cc (2.0 litri).", "riferimento": "Art. 262.3"},
    {"domanda": "Il blocco motore può essere sostituito con uno da competizione?", "risposta": "No, il blocco motore deve essere quello di serie del modello omologato o di un modello della stessa famiglia del costruttore.", "riferimento": "Art. 262.3"},
    {"domanda": "Si possono modificare i condotti della testata?", "risposta": "Sì, la lavorazione è permessa entro i limiti definiti dal regolamento specifico della sottocategoria.", "riferimento": "Art. 262.3"},
    {"domanda": "Il sistema di lubrificazione può essere a carter secco?", "risposta": "Generalmente no, deve rimanere a carter umido salvo eccezioni omologate.", "riferimento": "Art. 262.3"},
    {"domanda": "Il turbocompressore deve essere quello di serie?", "risposta": "No, è solitamente un'unità da competizione 'standard' definita dal regolamento tecnico della categoria.", "riferimento": "Art. 262.3"},
    {"domanda": "L'intercooler può essere spostato?", "risposta": "Sì, solitamente è montato in posizione frontale per massimizzare il raffreddamento.", "riferimento": "Art. 262.3"},
    {"domanda": "È ammessa l'iniezione d'acqua?", "risposta": "No, è vietata.", "riferimento": "Art. 262.3"},

    # --- 3. TRASMISSIONE ---
    {"domanda": "Che tipo di cambio è utilizzato nelle TCN?", "risposta": "Solitamente un cambio sequenziale da competizione o un cambio a doppia frizione (DSG) derivato dalla serie.", "riferimento": "Art. 262.4"},
    {"domanda": "Il numero di marce è libero?", "risposta": "No, massimo 6 rapporti più retromarcia.", "riferimento": "Art. 262.4"},
    {"domanda": "È permesso il differenziale autobloccante?", "risposta": "Sì, deve essere un differenziale meccanico a slittamento limitato.", "riferimento": "Art. 262.4"},
    {"domanda": "Il sistema di attuazione delle marce al volante è permesso?", "risposta": "Sì, se previsto dall'omologazione della vettura.", "riferimento": "Art. 262.4"},

    # --- 4. SOSPENSIONI E FRENATA ---
    {"domanda": "Si può modificare il design delle sospensioni (es. da McPherson a Triangoli sovrapposti)?", "risposta": "No, il principio di funzionamento delle sospensioni deve rimanere quello di serie.", "riferimento": "Art. 262.5"},
    {"domanda": "Gli ammortizzatori sono liberi?", "risposta": "Sì, ma con restrizioni sul numero di regolazioni (solitamente 2 o 3 vie).", "riferimento": "Art. 262.5"},
    {"domanda": "Qual è il numero massimo di pinze freno per ruota?", "risposta": "Una sola pinza per ruota.", "riferimento": "Art. 262.6"},
    {"domanda": "Si possono usare dischi freno in carbonio?", "risposta": "No, devono essere in materiale ferroso.", "riferimento": "Art. 262.6"},
    {"domanda": "La ripartizione di frenata è regolabile dall'abitacolo?", "risposta": "Sì, è permesso tramite un comando manuale.", "riferimento": "Art. 262.6"},

    # --- 5. RUOTE E PNEUMATICI ---
    {"domanda": "Qual è il diametro massimo dei cerchi nelle TCN?", "risposta": "Solitamente 18 pollici.", "riferimento": "Art. 262.7"},
    {"domanda": "La larghezza massima della ruota completa è definita?", "risposta": "Sì, solitamente fissata a 10 o 11 pollici a seconda della specifica.", "riferimento": "Art. 262.7"},

    # --- 6. CARROZZERIA E AERODINAMICA ---
    {"domanda": "È permesso l'uso di un fondo piatto?", "risposta": "Sì, solitamente dalla parte anteriore fino all'asse posteriore, se previsto dal kit aerodinamico.", "riferimento": "Art. 262.8"},
    {"domanda": "L'alettone posteriore è regolabile?", "risposta": "Sì, entro i limiti di inclinazione e altezza definiti dalla fiche.", "riferimento": "Art. 262.8"},
    {"domanda": "Si può allargare la carrozzeria?", "risposta": "Sì, tramite parafanghi estesi omologati per coprire la maggiore carreggiata.", "riferimento": "Art. 262.8"},
    {"domanda": "I vetri laterali possono essere sostituiti?", "risposta": "Sì, con policarbonato di spessore minimo 3 mm.", "riferimento": "Art. 262.8"},

    # --- 7. PESI E ZAVORRE ---
    {"domanda": "Come viene gestito il peso minimo?", "risposta": "Viene definito un peso base per la categoria, che può variare tramite il BoP (Balance of Performance).", "riferimento": "Art. 262.9"},
    {"domanda": "Dove deve essere posizionata la zavorra?", "risposta": "Sul pianale della vettura, lato passeggero, fissata secondo le norme di sicurezza.", "riferimento": "Art. 262.9"},

    # --- 8. ELETTRONICA ---
    {"domanda": "È permesso il controllo di trazione (TC)?", "risposta": "No, è generalmente vietato nelle TCN.", "riferimento": "Art. 262.10"},
    {"domanda": "L'ABS è permesso?", "risposta": "Solo se la vettura utilizza il sistema di serie e il regolamento del campionato lo consente; nelle versioni racing pure è spesso rimosso.", "riferimento": "Art. 262.10"},
    {"domanda": "Il sistema di acquisizione dati è libero?", "risposta": "Sì, ma deve esserci una porta specifica per lo scarico dati dei delegati tecnici.", "riferimento": "Art. 262.10"},

    # --- 9. SICUREZZA ---
    {"domanda": "Il serbatoio deve essere quello di serie?", "risposta": "No, è obbligatorio un serbatoio di sicurezza FT3 o FT3.5.", "riferimento": "Art. 262.11"},
    {"domanda": "Il roll-bar deve essere omologato?", "risposta": "Sì, deve essere una struttura certificata FIA o approvata da una ASN.", "riferimento": "Art. 262.11"},

    # --- 10. REGOLE VARIE ---
    {"domanda": "Si possono usare materiali esotici (titanio/magnesio)?", "risposta": "Solo se presenti sul modello di serie originale.", "riferimento": "Art. 252.2"},
    {"domanda": "Qual è il limite fonometrico?", "risposta": "Generalmente 110 dB(A) a 4000 giri/min (variabile per regolamenti nazionali).", "riferimento": "Art. 262.12"},
    {"domanda": "Il catalizzatore è obbligatorio?", "risposta": "Sì, deve essere presente nell'impianto di scarico.", "riferimento": "Art. 262.12"},
    {"domanda": "Si può modificare la posizione del sedile pilota?", "risposta": "Sì, può essere arretrato verso il centro della vettura per migliorare la distribuzione dei pesi.", "riferimento": "Art. 262.8"},
    {"domanda": "L'interruttore generale deve essere azionabile dall'esterno?", "risposta": "Sì, obbligatoriamente.", "riferimento": "Art. 253.13"},
    {"domanda": "Le cinture di sicurezza devono essere a quante punte?", "risposta": "Minimo 6 punti.", "riferimento": "Art. 253.6"},
    {"domanda": "Il cric pneumatico a bordo è permesso?", "risposta": "Sì, è consentito per facilitare il pit-stop.", "riferimento": "Art. 262.8"},
    {"domanda": "Il sistema antincendio deve essere automatico?", "risposta": "Deve essere azionabile sia dal pilota che dall'esterno (manuale o automatico).", "riferimento": "Art. 253.7"},
    {"domanda": "È permesso il rifornimento in gara?", "risposta": "Solo se previsto dal regolamento sportivo e con attrezzature conformi.", "riferimento": "Art. 252.9"},
    {"domanda": "I fari originali possono essere sostituiti?", "risposta": "Sì, ma la loro forma esterna deve essere mantenuta.", "riferimento": "Art. 262.10"},
    {"domanda": "Si possono rimuovere gli specchietti retrovisori?", "risposta": "No, devono essere presenti e funzionali.", "riferimento": "Art. 262.8"},
    {"domanda": "Il parabrezza riscaldato è permesso?", "risposta": "Sì, è consigliato per evitare l'appannamento.", "riferimento": "Art. 262.8"},
    {"domanda": "Il volante deve avere lo sgancio rapido?", "risposta": "Sì, obbligatorio per facilitare l'estrazione del pilota.", "riferimento": "Art. 253.10"},
    {"domanda": "È possibile usare la telemetria bidirezionale?", "risposta": "No, è vietata.", "riferimento": "Art. 252.1"},
    {"domanda": "Chi garantisce l'identità del blocco motore?", "risposta": "Il costruttore tramite punzonatura o sigilli FIA/ASN.", "riferimento": "Art. 262.3"},
    {"domanda": "I passaruota possono essere tagliati?", "risposta": "Sì, internamente per alloggiare ruote più grandi e permettere l'escursione della sospensione.", "riferimento": "Art. 262.8"}
]

# domande_262.py - Blocco 2 (51-100)

domande_262_blocco2 = [
    # --- 11. TRASMISSIONE E CAMBIO ---
    {"domanda": "Nelle TCN, la scatola del cambio originale può essere rinforzata?", "risposta": "Sì, se il cambio è derivato dalla serie, sono ammessi rinforzi interni e la sostituzione dei rapporti, come da fiche.", "riferimento": "Art. 262.4"},
    {"domanda": "È ammesso l'uso di un sistema di lubrificazione separato per il cambio?", "risposta": "Sì, è possibile installare un radiatore dell'olio specifico per la trasmissione.", "riferimento": "Art. 262.4"},
    {"domanda": "I semiassi possono essere sostituiti?", "risposta": "Sì, è possibile utilizzare semiassi rinforzati per gestire l'aumento di coppia.", "riferimento": "Art. 262.4"},
    {"domanda": "È permesso il cambio sequenziale con attuazione pneumatica?", "risposta": "Generalmente no nelle categorie nazionali, l'attuazione deve essere meccanica o elettronica (se DSG).", "riferimento": "Art. 262.4"},

    # --- 12. SOSPENSIONI E GEOMETRIA ---
    {"domanda": "Si può modificare l'interasse (passo) della vettura?", "risposta": "No, deve rimanere quello della vettura di serie con una tolleranza minima (solitamente +/- 1%).", "riferimento": "Art. 262.5"},
    {"domanda": "I bracci della sospensione possono essere sostituiti con altri di materiale diverso?", "risposta": "No, il materiale deve rimanere quello originale, salvo diverse indicazioni in fiche d'omologazione.", "riferimento": "Art. 262.5"},
    {"domanda": "È possibile aggiungere barre antirollio se non presenti di serie?", "risposta": "Sì, è consentito aggiungere o sostituire le barre antirollio.", "riferimento": "Art. 262.5"},
    {"domanda": "Le boccole delle sospensioni possono essere sostituite con giunti sferici (Uniball)?", "risposta": "Sì, è solitamente permesso per eliminare i giochi elastici nelle competizioni.", "riferimento": "Art. 262.5"},

    # --- 13. IMPIANTO FRENANTE ---
    {"domanda": "È permesso rimuovere il servofreno?", "risposta": "Sì, ed è prassi comune per migliorare la sensibilità del pedale (pedaliera racing).", "riferimento": "Art. 262.6"},
    {"domanda": "Qual è il limite massimo per il diametro dei dischi freno?", "risposta": "Varia a seconda della fiche (solitamente tra 350 e 380 mm per l'anteriore).", "riferimento": "Art. 262.6"},
    {"domanda": "Si possono montare condotti di raffreddamento per i freni posteriori?", "risposta": "Sì, purché l'aria sia prelevata dal sottoscocca o da zone autorizzate.", "riferimento": "Art. 262.6"},
    {"domanda": "I tubi freno possono passare all'interno dell'abitacolo?", "risposta": "Sì, purché siano tubi di sicurezza (treccia metallica) e non abbiano giunzioni nell'abitacolo (salvo per il ripartitore).", "riferimento": "Art. 253.3"},

    # --- 14. CARROZZERIA E INTERNI ---
    {"domanda": "I parafanghi possono essere allargati in materiale composito?", "risposta": "Sì, la carrozzeria può essere allargata per coprire le ruote, utilizzando vetroresina o carbonio se omologato.", "riferimento": "Art. 262.8"},
    {"domanda": "Si può rimuovere il rivestimento insonorizzante?", "risposta": "Sì, tutto il materiale insonorizzante e gli isolanti termici possono essere rimossi.", "riferimento": "Art. 262.8"},
    {"domanda": "Il sedile del passeggero deve essere presente?", "risposta": "No, deve essere rimosso insieme ai sedili posteriori.", "riferimento": "Art. 262.8"},
    {"domanda": "È obbligatorio mantenere i pannelli porta?", "risposta": "No, possono essere sostituiti con pannelli piatti in metallo o materiale composito ininfiammabile.", "riferimento": "Art. 262.8"},

    # --- 15. SISTEMA ELETTRICO E LUCI ---
    {"domanda": "La batteria può essere spostata nel baule?", "risposta": "Sì, purché sia fissata e protetta secondo l'Art. 253.", "riferimento": "Art. 262.10"},
    {"domanda": "È permesso l'uso di fari a LED supplementari?", "risposta": "Solo per gare notturne o di durata, se previsto dal regolamento sportivo.", "riferimento": "Art. 262.10"},
    {"domanda": "Tutti i fanali posteriori devono funzionare?", "risposta": "Devono funzionare almeno le luci di posizione e le luci stop.", "riferimento": "Art. 262.10"},

    # --- 16. FLUIDI E SERBATOI ---
    {"domanda": "Il serbatoio del lavavetri può essere rimosso?", "risposta": "No, deve essere presente e funzionante, ma la sua capacità è libera.", "riferimento": "Art. 262.10"},
    {"domanda": "Dove devono sfogare i vapori dell'olio (blow-by)?", "risposta": "In un serbatoio di recupero (oil catch tank) della capacità minima di 2 litri.", "riferimento": "Art. 255.5.1.14"},
    {"domanda": "I condotti del carburante possono essere di gomma?", "risposta": "No, devono essere di tipo aeronautico o protetti contro l'incendio.", "riferimento": "Art. 253.3"},

    # --- 17. SICUREZZA ---
    {"domanda": "L'armatura di sicurezza (roll-bar) deve proteggere anche le gambe?", "risposta": "Sì, i montanti anteriori devono avere barre di rinforzo laterali (anti-intrusione).", "riferimento": "Art. 253.8"},
    {"domanda": "È obbligatoria la rete di protezione lato pilota?", "risposta": "Sì, per evitare che le braccia escano dal finestrino in caso di ribaltamento.", "riferimento": "Art. 253.11"},
    {"domanda": "Il sistema di estinzione deve coprire anche il serbatoio?", "risposta": "Non è obbligatorio, deve coprire prioritariamente abitacolo e vano motore.", "riferimento": "Art. 253.7"},

    # --- 18. VERIFICHE E CONFORMITÀ ---
    {"domanda": "Come viene punzonato il motore nelle TCN?", "risposta": "Tramite sigilli su basamento e testata applicati dai commissari dopo la verifica.", "riferimento": "Art. 262.3"},
    {"domanda": "Si può utilizzare una centralina aggiuntiva?", "risposta": "Sì, se il regolamento tecnico del campionato lo prevede per il bilanciamento delle prestazioni (BoP).", "riferimento": "Art. 262.10"},
    {"domanda": "Il peso minimo viene controllato con il pilota a bordo?", "risposta": "Sì, solitamente il peso regolamentare TCN include il pilota in tenuta di gara.", "riferimento": "Art. 262.9"},
    {"domanda": "Qual è la tolleranza per le quote di omologazione?", "risposta": "Generalmente +/- 1% o quanto specificato dall'Art. 251.", "riferimento": "Art. 251.2"},
    {"domanda": "Si può cambiare la marca degli pneumatici liberamente?", "risposta": "No, solitamente le TCN corrono con un monogomma imposto dal campionato.", "riferimento": "Art. 262.7"}
]

domande_db_262 = domande_262_blocco1 + domande_262_blocco2

# appendice_4_sicurezza.py - 150 Domande Dettagliate

domande_app4 = [
    # --- ARTICOLO 9 - INDUMENTI DI PROTEZIONE (1-15) ---
    {"domanda": "Qual è la norma di omologazione attuale per gli indumenti di protezione?", "risposta": "La Norma FIA 8856-2018.", "riferimento": "Art. 9"},
    {"domanda": "Qual è il requisito minimo di sovrapposizione tra parte superiore e inferiore delle sottotute?", "risposta": "Almeno 7 cm attorno alla vita del pilota.", "riferimento": "Art. 9"},
    {"domanda": "È consentito l'uso di materiali sintetici a contatto con la pelle?", "risposta": "No, l'utilizzo di materiali sintetici non resistenti alle fiamme non è autorizzato.", "riferimento": "Art. 9"},
    {"domanda": "Si possono indossare indumenti intimi non omologati?", "risposta": "Sì, ma solo per giustificate ragioni mediche e tra la pelle e gli indumenti omologati.", "riferimento": "Art. 9"},
    {"domanda": "Quali protezioni supplementari possono essere portate sopra la tuta?", "risposta": "Solo protezioni per ginocchia e gomiti resistenti alle fiamme (ISO 15025).", "riferimento": "Art. 9"},
    {"domanda": "I piloti possono indossare dispositivi biometrici?", "risposta": "Sì, per raccogliere dati durante le gare.", "riferimento": "Art. 9"},
    {"domanda": "Quale norma deve rispettare un indumento se il dispositivo biometrico è integrato?", "risposta": "Deve essere omologato secondo le Norme FIA 8856 o 8856-2018.", "riferimento": "Art. 9"},
    {"domanda": "Cosa succede se il dispositivo biometrico è autonomo?", "risposta": "Deve essere omologato secondo la Norma FIA 8856-2018.", "riferimento": "Art. 9"},
    {"domanda": "Qual è il vantaggio principale della Norma FIA 8856-2018?", "risposta": "Aumenta i tempi di protezione contro il calore e la resistenza alla fiamma diretta.", "riferimento": "Art. 9"},
    {"domanda": "Le tute dei meccanici seguono la stessa norma dei piloti?", "risposta": "No, hanno specifiche diverse riportate nelle liste tecniche FIA specifiche.", "riferimento": "Art. 9"},
    {"domanda": "I ricami sulla tuta sono liberi?", "risposta": "No, devono essere realizzati con filo ignifugo e solo sullo strato esterno.", "riferimento": "Art. 9"},
    {"domanda": "Le patch pubblicitarie devono essere ignifughe?", "risposta": "Sì, e devono essere fissate con filo ignifugo.", "riferimento": "Art. 9"},
    {"domanda": "È obbligatorio l'uso dei guanti per il co-pilota nei rally?", "risposta": "Sì, l'intero equipaggiamento deve essere conforme per entrambi i membri.", "riferimento": "Art. 9"},
    {"domanda": "Le calze devono essere omologate?", "risposta": "Sì, fanno parte degli indumenti di protezione obbligatori (FIA 8856).", "riferimento": "Art. 9"},
    {"domanda": "Le scarpe devono avere l'etichetta di omologazione?", "risposta": "Sì, visibile sulla linguetta o lateralmente.", "riferimento": "Art. 9"},

    # --- ARTICOLO 10 - CASCHI (16-30) ---
    {"domanda": "Qual è lo standard di riferimento per i caschi di fascia alta?", "risposta": "La Norma FIA 8860-2018.", "riferimento": "Art. 10"},
    {"domanda": "È raccomandato applicare adesivi all'esterno del casco?", "risposta": "No, i solventi possono debilitare la resistenza della calotta.", "riferimento": "Art. 10"},
    {"domanda": "Cosa si deve usare per dipingere o scrivere sul casco?", "risposta": "Vernici specifiche indicate dal costruttore.", "riferimento": "Art. 10"},
    {"domanda": "Un casco può essere modificato dopo la costruzione?", "risposta": "No, salvo installazione di accessori omologati dal costruttore.", "riferimento": "Art. 10"},
    {"domanda": "Cosa verifica il CT riguardo all'etichetta del casco?", "risposta": "Presenza, integrità e corrispondenza con la Lista Tecnica FIA n° 25.", "riferimento": "Art. 10"},
    {"domanda": "Qual è la taglia minima richiesta per l'etichetta FIA sui caschi?", "risposta": "64x20 mm.", "riferimento": "Art. 10"},
    {"domanda": "Dove deve essere posizionata l'etichetta FIA sul casco?", "risposta": "Posteriormente in basso.", "riferimento": "Art. 10"},
    {"domanda": "Qual è la protezione balistica richiesta dalla norma 8860-2018?", "risposta": "Protezione contro proiettili fino a 225g a 250 km/h.", "riferimento": "Art. 10"},
    {"domanda": "Di quanto aumenta l'assorbimento di energia con la norma 8860-2018?", "risposta": "Del 12% in generale (fino al 22% per taglie grandi).", "riferimento": "Art. 10"},
    {"domanda": "Quanti impatti vengono testati nello stesso sito secondo la nuova norma?", "risposta": "Test a doppio e triplo impatto.", "riferimento": "Art. 10"},
    {"domanda": "Chi effettua le prove di omologazione per i caschi?", "risposta": "Laboratori approvati dalla FIA (Lista Tecnica n° 32).", "riferimento": "Art. 10"},
    {"domanda": "I caschi omologati FIA 8859-2015 sono ancora validi?", "risposta": "Sì, ma non per tutte le categorie FIA top-level.", "riferimento": "Art. 10"},
    {"domanda": "Il cinturino del casco deve essere ignifugo?", "risposta": "Sì, conforme allo standard di omologazione.", "riferimento": "Art. 10"},
    {"domanda": "Il dispositivo HANS (clips) deve essere montato dal costruttore?", "risposta": "Sì, o da centri autorizzati per mantenere l'omologazione.", "riferimento": "Art. 10"},
    {"domanda": "Cosa deve contenere la targhetta dei caschi 8860?", "risposta": "Nome costruttore, modello, taglia e anno di produzione.", "riferimento": "Art. 10"},

    # --- ARTICOLO 11 - CINTURE DI SICUREZZA (31-45) ---
    {"domanda": "Quali sono le norme FIA attive per le cinture?", "risposta": "FIA 8853/98, 8854/98 e 8853-2016.", "riferimento": "Art. 11"},
    {"domanda": "Qual è il limite di validità delle cinture di sicurezza?", "risposta": "Cinque anni dopo l'anno di fabbricazione.", "riferimento": "Art. 11"},
    {"domanda": "Di quanto è aumentato l'impulso dell'urto nella norma 8853-2016?", "risposta": "Da 30 g a 60 g.", "riferimento": "Art. 11"},
    {"domanda": "Qual è il carico di resistenza per le cinghie nella norma 2016?", "risposta": "25 kN.", "riferimento": "Art. 11"},
    {"domanda": "Qual è il carico di prova per la fibbia (norma 2016)?", "risposta": "15 kN.", "riferimento": "Art. 11"},
    {"domanda": "Quanti punti di attacco sono autorizzati con la nuova norma?", "risposta": "Sistemi a 7, 8 e 9 punti.", "riferimento": "Art. 11"},
    {"domanda": "Le cinture vanno sostituite dopo un impatto violento?", "risposta": "Sì, è imperativo.", "riferimento": "Art. 11"},
    {"domanda": "Può un CT rifiutare una cintura prima della scadenza?", "risposta": "Sì, se in cattivo stato, rimuovendo l'etichetta.", "riferimento": "Art. 11"},
    {"domanda": "Cosa succede se mancano etichette su cinture indissociabili?", "risposta": "Può bastare un'unica etichetta su una delle cinghie del set.", "riferimento": "Art. 11"},
    {"domanda": "È possibile usare etichette di identificazione al posto di quelle di omologazione?", "risposta": "Sì, ma almeno una deve essere di omologazione.", "riferimento": "Art. 11"},
    {"domanda": "L'uso di configurazioni vietate è permesso se l'etichetta è valida?", "risposta": "No, la configurazione deve essere autorizzata.", "riferimento": "Art. 11"},
    {"domanda": "Qual è la larghezza minima delle cinghie?", "risposta": "Definita nelle norme FIA specifiche (solitamente 2 o 3 pollici).", "riferimento": "Art. 11"},
    {"domanda": "Le cinture scadute possono essere ri-omologate?", "risposta": "No, i componenti tessili non sono prorogabili.", "riferimento": "Art. 11"},
    {"domanda": "Come devono essere orientate le leve sulle fibbie?", "risposta": "Secondo le specifiche per prevenire aperture accidentali.", "riferimento": "Art. 11"},
    {"domanda": "Dove si trova la data di scadenza delle cinture?", "risposta": "Sull'etichetta 'Not valid after 20XX'.", "riferimento": "Art. 11"},

    # --- ARTICOLO 12 - SEDILI (46-60) ---
    {"domanda": "Quali sono le norme FIA per i sedili?", "risposta": "FIA 8855-1999 e FIA 8862-2009.", "riferimento": "Art. 12"},
    {"domanda": "Chi può annullare l'etichetta di un sedile dopo un incidente?", "risposta": "Gli Ufficiali FIA o ACI.", "riferimento": "Art. 12"},
    {"domanda": "In quale condizione un sedile non è più idoneo?", "risposta": "Se un incidente ha compromesso la sua integrità strutturale.", "riferimento": "Art. 12"},
    {"domanda": "Dove si trova l'etichetta con ologramma sui sedili post-2014?", "risposta": "Sul fianco del sedile.", "riferimento": "Art. 12"},
    {"domanda": "Qual è la validità di un sedile FIA 8855-1999?", "risposta": "5 anni dalla data di produzione.", "riferimento": "Art. 12"},
    {"domanda": "Si possono forare i sedili?", "risposta": "No, ne annulla l'omologazione.", "riferimento": "Art. 12"},
    {"domanda": "Le staffe di fissaggio devono essere omologate?", "risposta": "Sì, o conformi all'Art. 253 o specifiche del sedile.", "riferimento": "Art. 12"},
    {"domanda": "Si può riparare un sedile in carbonio?", "risposta": "No, deve essere sostituito.", "riferimento": "Art. 12"},
    {"domanda": "Il rivestimento del sedile deve essere ignifugo?", "risposta": "Sì, tutti i materiali devono essere ininfiammabili.", "riferimento": "Art. 12"},
    {"domanda": "Quanti punti di fissaggio minimi deve avere un sedile?", "risposta": "4 bulloni (M8 classe 8.8).", "riferimento": "Art. 12"},
    {"domanda": "La distanza tra sedile e roll-bar è regolamentata?", "risposta": "Sì, minimo 50 mm raccomandati per sicurezza.", "riferimento": "Art. 12"},
    {"domanda": "Il sedile del co-pilota deve essere omologato?", "risposta": "Sì, stessa norma del pilota.", "riferimento": "Art. 12"},
    {"domanda": "Si possono usare cuscini aggiuntivi nel sedile?", "risposta": "Solo se ignifughi e max 20 mm di spessore.", "riferimento": "Art. 12"},
    {"domanda": "L'omologazione FIA 8862-2009 quanto dura?", "risposta": "Solitamente 10 anni.", "riferimento": "Art. 12"},
    {"domanda": "Cosa verifica l'ACI sui sedili in commercio?", "risposta": "La corrispondenza alle norme tramite sorteggio ogni 3 anni.", "riferimento": "Art. 12"},

    # --- ARTICOLO 13 - IMPIANTI DI ESTINZIONE (61-75) ---
    {"domanda": "Quali gas estinguenti sono proibiti?", "risposta": "Halon e NAF.", "riferimento": "Art. 13"},
    {"domanda": "Ogni quanto va revisionato l'impianto di estinzione?", "risposta": "Ogni due anni.", "riferimento": "Art. 13"},
    {"domanda": "Chi può effettuare la revisione dell'estintore?", "risposta": "Il costruttore o un rappresentante autorizzato.", "riferimento": "Art. 13"},
    {"domanda": "Cosa verifica il CT sulla bombola?", "risposta": "Etichetta fabbricante, peso e data revisione.", "riferimento": "Art. 13"},
    {"domanda": "Quale licenza deve avere il fabbricante di estintori?", "risposta": "Licenza di Costruttore grado D.", "riferimento": "Art. 13"},
    {"domanda": "Chi paga le spese se il sistema sorteggiato non è conforme?", "risposta": "La ditta produttrice.", "riferimento": "Art. 13"},
    {"domanda": "Si possono modificare impianti già omologati?", "risposta": "Solo tramite richiesta ufficiale documentata all'ACI.", "riferimento": "Art. 13"},
    {"domanda": "L'estintore brandeggiabile è obbligatorio nei rally?", "risposta": "Sì, min 2.4 kg o 2x2kg a seconda del gruppo.", "riferimento": "Art. 13"},
    {"domanda": "Di che materiale devono essere le tubazioni?", "risposta": "Alluminio o acciaio (no plastica).", "riferimento": "Art. 13"},
    {"domanda": "Come deve essere segnalato il comando esterno?", "risposta": "Lettera 'E' rossa in cerchio bianco con bordo rosso.", "riferimento": "Art. 13"},
    {"domanda": "Cosa succede se il manometro è nella zona rossa?", "risposta": "Sistema non conforme.", "riferimento": "Art. 13"},
    {"domanda": "A che decelerazione devono resistere le staffe della bombola?", "risposta": "25 g.", "riferimento": "Art. 13"},
    {"domanda": "Gli ugelli dove devono essere orientati?", "risposta": "Secondo lo schema di omologazione (motore e abitacolo).", "riferimento": "Art. 13"},
    {"domanda": "Quanti ugelli minimi per il vano motore?", "risposta": "Specificato dalla fiche di omologazione dell'impianto.", "riferimento": "Art. 13"},
    {"domanda": "L'estinguente 'Ecolife' è a base di cosa?", "risposta": "Solitamente base acquosa (AFFF).", "riferimento": "Art. 13"},

    # --- ARTICOLO 14 - SERBATOI DI SICUREZZA (76-90) ---
    {"domanda": "Quali sono le norme FIA per i serbatoi?", "risposta": "FIA FT3-1999, FT3.5-1999 o FT5-1999.", "riferimento": "Art. 14"},
    {"domanda": "Qual è la validità massima di un serbatoio?", "risposta": "5 anni dalla fabbricazione.", "riferimento": "Art. 14"},
    {"domanda": "Si può estendere la validità del serbatoio?", "risposta": "Sì, per 2 anni dopo ispezione del costruttore.", "riferimento": "Art. 14"},
    {"domanda": "Cosa deve contenere obbligatoriamente il serbatoio?", "risposta": "Spugna esplosiva (foam).", "riferimento": "Art. 14"},
    {"domanda": "Il contenitore esterno deve essere di materiale specifico?", "risposta": "Solitamente alluminio o acciaio.", "riferimento": "Art. 14"},
    {"domanda": "Chi firma la dichiarazione di installazione?", "risposta": "Il proprietario/concorrente.", "riferimento": "Art. 14"},
    {"domanda": "Quali dati vanno nel modulo di dichiarazione?", "risposta": "Marca, serie, ologramma FIA e scadenze.", "riferimento": "Art. 14"},
    {"domanda": "I serbatoi originali sono ammessi?", "risposta": "Solo nei gruppi dove consentito (es. Racing Start) e non scaduti.", "riferimento": "Art. 14"},
    {"domanda": "La valvola roll-over è obbligatoria?", "risposta": "Sì, per evitare perdite in ribaltamento.", "riferimento": "Art. 14"},
    {"domanda": "Si può riparare una sacca FT3?", "risposta": "Solo il costruttore può farlo.", "riferimento": "Art. 14"},
    {"domanda": "Il tappo può sporgere dalla carrozzeria?", "risposta": "No.", "riferimento": "Art. 14"},
    {"domanda": "I tubi nell'abitacolo devono essere protetti?", "risposta": "Sì, di tipo aeronautico o canalizzati.", "riferimento": "Art. 14"},
    {"domanda": "L'ologramma FIA deve essere visibile?", "risposta": "Sì, per identificazione immediata.", "riferimento": "Art. 14"},
    {"domanda": "Dove deve stare la paratia tagliafuoco?", "risposta": "Tra serbatoio e abitacolo.", "riferimento": "Art. 14"},
    {"domanda": "Qual è la capacità massima del serbatoio Rally2?", "risposta": "80 Litri.", "riferimento": "Art. 14"},

    # --- ARTICOLO 16 - RIVESTIMENTI ROLL-BAR (91-105) ---
    {"domanda": "Qual è la norma FIA per le imbottiture?", "risposta": "FIA 8857-2001.", "riferimento": "Art. 16"},
    {"domanda": "Dove è obbligatorio l'uso delle imbottiture?", "risposta": "Nelle zone a rischio contatto con il corpo/casco.", "riferimento": "Art. 16"},
    {"domanda": "Il materiale dell'imbottitura deve essere autoestinguente?", "risposta": "Sì, ininfiammabile.", "riferimento": "Art. 16"},
    {"domanda": "Come si riconosce l'imbottitura omologata?", "risposta": "Marchio e numero omologazione FIA stampigliati.", "riferimento": "Art. 16"},
    {"domanda": "Si può usare spugna idraulica come protezione?", "risposta": "No, serve materiale ad alto assorbimento (Type A).", "riferimento": "Art. 16"},
    {"domanda": "Come va fissata l'imbottitura?", "risposta": "Fascette in plastica o colla specifica.", "riferimento": "Art. 16"},
    {"domanda": "Tutto il roll-bar va rivestito?", "risposta": "No, solo le zone definite dall'Allegato J.", "riferimento": "Art. 16"},
    {"domanda": "L'imbottitura può essere sagomata?", "risposta": "Sì, senza ridurne lo spessore protettivo.", "riferimento": "Art. 16"},
    {"domanda": "Qual è lo spessore minimo richiesto?", "risposta": "Definito dalla norma 8857-2001.", "riferimento": "Art. 16"},
    {"domanda": "Cosa succede se l'imbottitura è schiacciata?", "risposta": "Va sostituita.", "riferimento": "Art. 16"},
    {"domanda": "Nelle storiche è obbligatoria?", "risposta": "Sì, se il roll-bar è vicino alla testa.", "riferimento": "Art. 16"},
    {"domanda": "Il colore dell'imbottitura è vincolato?", "risposta": "No, conta la prestazione.", "riferimento": "Art. 16"},
    {"domanda": "Il CT deve controllare la scadenza dell'imbottitura?", "risposta": "No, non ha scadenza ma va controllata l'integrità.", "riferimento": "Art. 16"},
    {"domanda": "Le fascette devono essere resistenti?", "risposta": "Sì, per non staccarsi nell'impatto.", "riferimento": "Art. 16"},
    {"domanda": "Quali montanti sono solitamente protetti?", "risposta": "A, B e diagonale tetto.", "riferimento": "Art. 16"},

    # --- ARTICOLO 21 - PROCEDURA OMOLOGAZIONE CASCHI (106-120) ---
    {"domanda": "Quale licenza serve per omologare caschi in Italia?", "risposta": "Licenza di Costruttore grado D.", "riferimento": "Art. 21"},
    {"domanda": "A chi va presentata la richiesta di omologazione?", "risposta": "ACI Area Tecnica – Settore Sicurezza.", "riferimento": "Art. 21"},
    {"domanda": "Cosa certifica il laboratorio?", "risposta": "La conformità allo Standard FIA.", "riferimento": "Art. 21"},
    {"domanda": "Chi invia la campionatura alla FIA?", "risposta": "Il Laboratorio approvato.", "riferimento": "Art. 21"},
    {"domanda": "Dove sono elencati i caschi omologati?", "risposta": "Lista Tecnica FIA n° 33 (e n° 25).", "riferimento": "Art. 21"},
    {"domanda": "Qual è il carattere richiesto per l'etichettatura?", "risposta": "Arial grassetto, 2,5 mm.", "riferimento": "Art. 21"},
    {"domanda": "Quali sono le dimensioni del logo FIA Sport?", "risposta": "17x18,5 mm.", "riferimento": "Art. 21"},
    {"domanda": "Ogni quanto si fanno i test di post-omologazione?", "risposta": "Ogni 3 anni.", "riferimento": "Art. 21"},
    {"domanda": "Cosa succede se il test post-omologazione fallisce?", "risposta": "Il modello perde l'omologazione.", "riferimento": "Art. 21"},
    {"domanda": "Il fabbricante deve conservare campioni?", "risposta": "No, uno resta alla FIA.", "riferimento": "Art. 21"},
    {"domanda": "In che formato vanno le foto per la Lista Tecnica?", "risposta": "Digitale, secondo standard FIA.", "riferimento": "Art. 21"},
    {"domanda": "La norma FIA 8860-2018 cosa migliora?", "risposta": "Protezione balistica e assorbimento energia.", "riferimento": "Art. 21"},
    {"domanda": "I caschi per minorenni seguono norme diverse?", "risposta": "Sì, standard specifici SNELL/FIA.", "riferimento": "Art. 21"},
    {"domanda": "L'omologazione richiede il pagamento di tasse?", "risposta": "Sì, previste dall'App. 9 al RSN.", "riferimento": "Art. 21"},
    {"domanda": "Quanti campioni servono per omologare un modello?", "risposta": "Dipende dal numero di taglie prodotte.", "riferimento": "Art. 21"},

    # --- ARTICOLO 22 - RI-OMOLOGAZIONE E VALIDITÀ (121-135) ---
    {"domanda": "Qual è la validità standard dell'omologazione (post-2013)?", "risposta": "5 anni.", "riferimento": "Art. 22"},
    {"domanda": "Cosa deve fare il fabbricante alla scadenza?", "risposta": "Richiedere la ri-omologazione alla FIA tramite ACI.", "riferimento": "Art. 22"},
    {"domanda": "In quale mese va presentata la richiesta?", "risposta": "Nello stesso mese dell'omologazione originale.", "riferimento": "Art. 22"},
    {"domanda": "Qual è la durata dell'estensione post ri-omologazione?", "risposta": "Solitamente altri 5 anni.", "riferimento": "Art. 22"},
    {"domanda": "Chi inoltra la domanda alla FIA?", "risposta": "L'ASN (ACI per l'Italia).", "riferimento": "Art. 22"},
    {"domanda": "Cosa succede se non si richiede la ri-omologazione?", "risposta": "Il prodotto non è più utilizzabile in gara dopo la scadenza.", "riferimento": "Art. 22"},
    {"domanda": "Dove il CT verifica la validità di un modello?", "risposta": "Sito fia.com - Liste Tecniche.", "riferimento": "Art. 22"},
    {"domanda": "La data sulla bombola estintore è l'omologazione?", "risposta": "No, è la revisione periodica.", "riferimento": "Art. 22"},
    {"domanda": "I serbatoi possono avere più di una estensione?", "risposta": "No, solo una da 2 anni.", "riferimento": "Art. 22"},
    {"domanda": "Le tute hanno scadenza per il fabbricante?", "risposta": "Sì, il modello ha una data oltre la quale non si può più produrre.", "riferimento": "Art. 22"},
    {"domanda": "Si può usare una tuta dopo che l'omologazione del modello è finita?", "risposta": "Sì, fino alla scadenza riportata sull'etichetta dell'indumento.", "riferimento": "Art. 22"},
    {"domanda": "Cosa verifica il Processus de Re-homologation?", "risposta": "Il rispetto degli standard di sicurezza correnti.", "riferimento": "Art. 22"},
    {"domanda": "Il numero di omologazione cambia nel rinnovo?", "risposta": "Solitamente no.", "riferimento": "Art. 22"},
    {"domanda": "L'ACI può sospendere un'omologazione?", "risposta": "Sì, per gravi difetti.", "riferimento": "Art. 22"},
    {"domanda": "Gli equipaggiamenti pre-2013 hanno scadenze?", "risposta": "Sono ormai quasi tutti obsoleti o allineati ai nuovi cicli.", "riferimento": "Art. 22"},

    # --- ARTICOLO 23 - EQUIPAGGIAMENTI CIRCUITI (136-150) ---
    {"domanda": "Cosa rientra negli equipaggiamenti dei circuiti?", "risposta": "Barriere, cordoli, vernici, luci, cronometraggio.", "riferimento": "Art. 23"},
    {"domanda": "Quale licenza serve per produrre cordoli omologati?", "risposta": "Licenza costruttore grado D.", "riferimento": "Art. 23"},
    {"domanda": "Dove si trovano gli standard per le vernici pista?", "risposta": "Link fia.com/circuit-safety.", "riferimento": "Art. 23"},
    {"domanda": "Quale norma per le barriere di pneumatici in F1?", "risposta": "FIA 8861-2000.", "riferimento": "Art. 23"},
    {"domanda": "I pannelli LED sono obbligatori?", "risposta": "Sì, nei circuiti Grado 1 e 2 FIA.", "riferimento": "Art. 23"},
    {"domanda": "Le vernici dei cordoli cosa devono garantire?", "risposta": "Caratteristiche antiscivolo Standard FIA.", "riferimento": "Art. 23"},
    {"domanda": "Chi omologa i circuiti nazionali?", "risposta": "ACI tramite ispettori tecnici.", "riferimento": "Art. 23"},
    {"domanda": "Cosa sono le barriere 'Tecpro'?", "risposta": "Dispositivi di attenuazione d'urto omologati.", "riferimento": "Art. 23"},
    {"domanda": "Le reti debris fences sono regolamentate?", "risposta": "Sì, per protezione pubblico.", "riferimento": "Art. 23"},
    {"domanda": "Cosa garantisce l'omologazione delle barriere?", "risposta": "Superamento dei crash-test con vetture reali.", "riferimento": "Art. 23"},
    {"domanda": "Il sistema di cronometraggio va omologato?", "risposta": "Sì, per gare internazionali.", "riferimento": "Art. 23"},
    {"domanda": "Chi valuta i nuovi tipi di protezione?", "risposta": "Area Tecnica ACI / FIA.", "riferimento": "Art. 23"},
    {"domanda": "Un cordolo pericoloso può essere rimosso?", "risposta": "Sì, dall'Ispettore Tecnico.", "riferimento": "Art. 23"},
    {"domanda": "Le pile di pneumatici come vanno assemblate?", "risposta": "Secondo i disegni 1-9 dell'App. 4 (bulloni o regge).", "riferimento": "Art. 23"},
    {"domanda": "L'omologazione circuiti ha una durata?", "risposta": "Sì, soggetta a ispezioni periodiche.", "riferimento": "Art. 23"}
]

# appendice_5.py - Blocco 1 (1-50)

domande_app5_blocco1 = [
    # --- 1. SCOPO E APPLICABILITÀ (Art. 1-2) ---
    {"domanda": "Qual è l'oggetto dell'Appendice 5?", "risposta": "L'organizzazione e lo svolgimento delle verifiche tecniche e sportive in tutte le competizioni automobilistiche ACI.", "riferimento": "Art. 1"},
    {"domanda": "A chi sono rivolte le indicazioni dell'Appendice 5?", "risposta": "Organizzatori, Concorrenti, Commissari Tecnici, Commissari Sportivi e Direttori di Gara.", "riferimento": "Art. 1"},
    {"domanda": "Chi è responsabile dell'allestimento dei locali per le verifiche?", "risposta": "L'Organizzatore della gara.", "riferimento": "Art. 2.1"},
    {"domanda": "Quali sono i requisiti dei locali per le verifiche sportive?", "risposta": "Devono essere ampi, ben illuminati, con arredi idonei e possibilmente separati dal pubblico.", "riferimento": "Art. 2.1"},
    {"domanda": "Cosa deve fornire l'Organizzatore ai Commissari Tecnici?", "risposta": "Locali idonei (officine o capannoni), attrezzature di pesatura certificate e personale ausiliario.", "riferimento": "Art. 2.2"},

    # --- 2. VERIFICHE SPORTIVE (Art. 4) ---
    {"domanda": "Qual è lo scopo principale delle verifiche sportive?", "risposta": "Controllare la validità delle licenze, dei documenti della vettura e la regolarità dell'iscrizione.", "riferimento": "Art. 4.1"},
    {"domanda": "Quali documenti del conduttore vengono controllati?", "risposta": "Licenza sportiva, patente di guida, certificato medico e, se minore, autorizzazione genitoriale.", "riferimento": "Art. 4.2"},
    {"domanda": "Si può delegare qualcuno a presentarsi alle verifiche sportive?", "risposta": "Sì, il concorrente può delegare un rappresentante per iscritto, ma i conduttori devono solitamente essere presenti per la firma.", "riferimento": "Art. 4.3"},
    {"domanda": "Cosa viene consegnato al termine delle verifiche sportive?", "risposta": "Il visto di verifica (o 'bollino') che permette di accedere alle verifiche tecniche.", "riferimento": "Art. 4.4"},
    {"domanda": "Cosa succede se un conduttore ha la licenza scaduta?", "risposta": "Non viene ammesso alla gara, salvo rinnovo immediato se previsto dall'ufficio licenze in loco.", "riferimento": "Art. 4.2"},

    # --- 3. VERIFICHE TECNICHE ANTE-GARA (Art. 5) ---
    {"domanda": "Qual è lo scopo delle verifiche tecniche ante-gara?", "risposta": "Accertare la conformità della vettura al gruppo/classe dichiarato e la presenza degli equipaggiamenti di sicurezza.", "riferimento": "Art. 5.1"},
    {"domanda": "In quale ordine devono presentarsi le vetture?", "risposta": "Secondo l'orario stabilito dal Regolamento Particolare di Gara (RPG).", "riferimento": "Art. 5.2"},
    {"domanda": "Cosa deve presentare il concorrente alle verifiche tecniche?", "risposta": "La fiche d'omologazione originale e il passaporto tecnico della vettura.", "riferimento": "Art. 5.3"},
    {"domanda": "L'abbigliamento del pilota viene controllato?", "risposta": "Sì, casco, Hans, tuta, scarpe e guanti devono essere mostrati ai CT per la verifica dell'omologazione FIA.", "riferimento": "Art. 5.4"},
    {"domanda": "Cosa fa il Commissario Tecnico se riscontra una non conformità sanabile?", "risposta": "Concede un tempo limite al concorrente per sistemare la vettura prima della fine delle verifiche.", "riferimento": "Art. 5.5"},

    # --- 4. IL PASSAPORTO TECNICO (Art. 6) ---
    {"domanda": "Cos'è il Passaporto Tecnico?", "risposta": "Il documento d'identità tecnico della vettura che ne riporta la storia, le modifiche e i controlli subiti.", "riferimento": "Art. 6.1"},
    {"domanda": "Chi rilascia il Passaporto Tecnico?", "risposta": "L'ACI attraverso i propri uffici o delegati tecnici incaricati.", "riferimento": "Art. 6.2"},
    {"domanda": "Cosa succede se il passaporto tecnico è smarrito?", "risposta": "Va sporta denuncia e richiesto un duplicato; in gara il CT può emettere un documento provvisorio.", "riferimento": "Art. 6.3"},

    # --- 5. COMPITI DEL COMMISSARIO TECNICO (Art. 8) ---
    {"domanda": "Qual è il compito principale del Commissario Tecnico (CT)?", "risposta": "Verificare che la vettura sia conforme alle norme di sicurezza e tecniche vigenti.", "riferimento": "Art. 8.1"},
    {"domanda": "Il CT può smontare una parte della vettura ante-gara?", "risposta": "Sì, se necessario per verificare un componente critico per la sicurezza o la classe.", "riferimento": "Art. 8.2"},
    {"domanda": "Chi assiste il CT durante le verifiche?", "risposta": "Personale ausiliario fornito dall'organizzatore, che non deve avere conflitti di interesse.", "riferimento": "Art. 8.3"},
    {"domanda": "Il CT può decidere l'esclusione di una vettura?", "risposta": "No, il CT fa rapporto ai Commissari Sportivi, che sono gli unici a poter decidere l'esclusione.", "riferimento": "Art. 8.4"},

    # --- 6. PROCEDURA DI PESATURA (Art. 10) ---
    {"domanda": "Le bilance utilizzate devono essere certificate?", "risposta": "Sì, devono avere un certificato di taratura in corso di validità.", "riferimento": "Art. 10.1"},
    {"domanda": "Qual è la tolleranza ammessa sulla pesatura?", "risposta": "È definita nei regolamenti tecnici (solitamente l'1% o la precisione minima dello strumento).", "riferimento": "Art. 10.2"},
    {"domanda": "Cosa succede se una vettura risulta sottopeso?", "risposta": "Viene redatto un verbale e trasmesso ai Commissari Sportivi per la sanzione.", "riferimento": "Art. 10.3"},

    # --- 7. VERIFICHE POST-GARA (Art. 12) ---
    {"domanda": "Quali vetture vengono verificate dopo la gara?", "risposta": "Le prime classificate e altre scelte a sorteggio o su indicazione dei Commissari Sportivi.", "riferimento": "Art. 12.1"},
    {"domanda": "Dove avvengono le verifiche post-gara?", "risposta": "In un parco chiuso o locale protetto (Parco Verifiche) inaccessibile ai non addetti.", "riferimento": "Art. 12.2"},
    {"domanda": "Il concorrente può assistere allo smontaggio?", "risposta": "Sì, il concorrente o un suo tecnico delegato deve essere presente.", "riferimento": "Art. 12.3"},
    {"domanda": "Chi paga le spese di smontaggio?", "risposta": "Il concorrente, se la vettura è non conforme; l'organizzatore o il reclamante se conforme.", "riferimento": "Art. 12.4"},

    # --- 8. RECLAMI TECNICI (Art. 13) ---
    {"domanda": "Entro quando va presentato un reclamo tecnico?", "risposta": "Solitamente entro 30 minuti dalla pubblicazione delle classifiche (o secondo RPG).", "riferimento": "Art. 13.1"},
    {"domanda": "Il reclamo deve essere accompagnato da una cauzione?", "risposta": "Sì, una somma di denaro definita per coprire le eventuali spese di verifica.", "riferimento": "Art. 13.2"},
    {"domanda": "Cosa succede se il reclamo è respinto?", "risposta": "La cauzione viene incamerata per pagare le spese e il resto va all'ACI/Organizzatore.", "riferimento": "Art. 13.3"},

    # --- 9. PARCO CHIUSO (Art. 14) ---
    {"domanda": "Qual è la funzione del Parco Chiuso?", "risposta": "Impedire qualsiasi intervento sulle vetture prima o dopo le verifiche.", "riferimento": "Art. 14.1"},
    {"domanda": "Si può entrare in Parco Chiuso senza autorizzazione?", "risposta": "No, è severamente vietato e comporta sanzioni gravi.", "riferimento": "Art. 14.2"},
    {"domanda": "Chi sorveglia il Parco Chiuso?", "risposta": "I Commissari di Percorso o personale addetto alla sicurezza sotto la guida dei CT.", "riferimento": "Art. 14.3"},

    # --- 10. IDENTIFICAZIONE VETTURE ---
    {"domanda": "Dove devono essere apposti i numeri di gara?", "risposta": "Sulle portiere anteriori e, in dimensioni ridotte, sul vetro posteriore e anteriore.", "riferimento": "Art. 15"},
    {"domanda": "I nomi dell'equipaggio devono essere sulla vettura?", "risposta": "Sì, solitamente sui parafanghi anteriori o vetri laterali posteriori.", "riferimento": "Art. 15"},
    {"domanda": "Cosa succede se i piombi/sigilli vengono trovati rotti?", "risposta": "La vettura viene considerata non conforme, salvo prova di forza maggiore.", "riferimento": "Art. 16"},
    {"domanda": "Come vengono punzonati i motori nei rally?", "risposta": "Con sigilli a filo o vernice speciale su organi non sostituibili senza smontaggio.", "riferimento": "Art. 16"},
    {"domanda": "Il controllo dei documenti può essere fatto digitalmente?", "risposta": "Sì, se l'organizzatore ha predisposto una piattaforma approvata dall'ACI.", "riferimento": "Art. 4"},
    {"domanda": "Quanti ausiliari può avere un CT?", "risposta": "Il numero necessario per garantire la rapidità delle operazioni, senza intralciare.", "riferimento": "Art. 8"},
    {"domanda": "La verifica tecnica è valida per tutta la durata della gara?", "risposta": "Sì, salvo incidenti o reclami che richiedano nuovi controlli.", "riferimento": "Art. 5"},
    {"domanda": "Il CT può prelevare campioni di carburante?", "risposta": "Sì, in qualsiasi momento della gara per analisi chimiche.", "riferimento": "Art. 17"},
    {"domanda": "Chi fornisce i contenitori per il prelievo carburante?", "risposta": "Il Commissario Tecnico o il Delegato Tecnico (omologati FIA/ACI).", "riferimento": "Art. 17"},
    {"domanda": "Il Direttore di Gara può ordinare una verifica tecnica?", "risposta": "Sì, può richiederla in ogni momento se ha dubbi sulla sicurezza.", "riferimento": "Art. 8"},
    {"domanda": "La firma sul verbale di verifica è obbligatoria?", "risposta": "Sì, sia del CT che del concorrente/delegato.", "riferimento": "Art. 5"},
    {"domanda": "Cosa succede se il concorrente rifiuta di firmare il verbale?", "risposta": "Il CT lo annota sul verbale e lo trasmette ai Commissari Sportivi per i provvedimenti.", "riferimento": "Art. 5"},
    {"domanda": "Le verifiche sportive possono essere fatte in hotel?", "risposta": "Sì, se il locale è idoneo e approvato come sede ufficiale.", "riferimento": "Art. 2"},
    {"domanda": "Cosa succede se una vettura non si presenta alle verifiche entro l'orario?", "risposta": "Viene fatta segnalazione ai CS che possono decidere una multa o l'esclusione.", "riferimento": "Art. 5"}
]

# appendice_5.py - Blocco 2 (51-100)

domande_app5_blocco2 = [
    # --- 11. PIGLIATURA E SIGILLI (Art. 16) ---
    {"domanda": "Perché si applicano i sigilli (piombi) a componenti come il motore o il cambio?", "risposta": "Per garantire che i componenti verificati non vengano sostituiti o manomessi durante l'intera durata della competizione.", "riferimento": "Art. 16.1"},
    {"domanda": "Cosa deve fare il concorrente se un sigillo si rompe accidentalmente durante la gara?", "risposta": "Deve informare immediatamente il Commissario Tecnico o il Direttore di Gara prima di proseguire.", "riferimento": "Art. 16.2"},
    {"domanda": "Quali parti vengono solitamente sigillate in un motore turbo?", "risposta": "Il turbocompressore (flangia/corpo) e il monoblocco/testata.", "riferimento": "Art. 16.3"},
    {"domanda": "Si possono usare vernici speciali al posto dei piombi?", "risposta": "Sì, il CT può utilizzare vernici colorate sigillanti su dadi o giunzioni per rilevare manomissioni.", "riferimento": "Art. 16.1"},

    # --- 12. CONTROLLO ABBIGLIAMENTO E CASCHI (Art. 5 / Appendice L) ---
    {"domanda": "Dove si trova l'etichetta di omologazione sulle tute ignifughe?", "risposta": "Sul retro del colletto (standard FIA 8856-2018) o ricamata internamente.", "riferimento": "Art. 5.4"},
    {"domanda": "Il sottotuta (maglia, pantaloni, calze) deve essere omologato?", "risposta": "Sì, tutto l'abbigliamento a contatto con la pelle deve essere ignifugo e conforme alle norme FIA.", "riferimento": "Art. 5.4"},
    {"domanda": "Cosa controlla il CT riguardo al sistema FHR (HANS)?", "risposta": "La validità dell'etichetta FIA, l'integrità delle cinghie e la compatibilità con gli attacchi del casco.", "riferimento": "Art. 5.4"},
    {"domanda": "È permesso l'uso di telecamere montate sul casco?", "risposta": "No, a meno che il casco non sia omologato dal costruttore con il supporto integrato; è vietato forare la calotta.", "riferimento": "Art. 5.4 / App. L"},

    # --- 13. PROCEDURE DI PRELIEVO CARBURANTE (Art. 17) ---
    {"domanda": "Quanti contenitori servono per un prelievo di carburante conforme?", "risposta": "Tre contenitori sigillati: uno per l'analisi immediata, uno per il concorrente e uno di riserva (testimone).", "riferimento": "Art. 17.1"},
    {"domanda": "Chi sceglie il laboratorio per l'analisi del carburante?", "risposta": "L'ACI o la FIA, che utilizzano laboratori certificati per garantire l'imparzialità.", "riferimento": "Art. 17.2"},
    {"domanda": "La vettura deve avere un raccordo specifico per il prelievo?", "risposta": "Sì, deve essere installato un raccordo rapido 'self-sealing' per permettere il prelievo in sicurezza.", "riferimento": "Art. 252.9"},

    # --- 14. VERIFICHE TECNICHE IN CORSO DI GARA (Art. 11) ---
    {"domanda": "Il CT può pesare una vettura durante l'assistenza (Rally)?", "risposta": "Sì, possono essere effettuate pesature a campione all'ingresso o all'uscita dei parchi assistenza.", "riferimento": "Art. 11.1"},
    {"domanda": "Si possono sostituire i fari durante la gara?", "risposta": "Sì, ma se i fari sono parte di un componente sigillato o omologato, il CT deve essere informato.", "riferimento": "Art. 11.2"},
    {"domanda": "Cosa si intende per 'Verifica di Ufficio'?", "risposta": "Una verifica ordinata dai Commissari Sportivi indipendentemente da reclami dei concorrenti.", "riferimento": "Art. 12.1"},

    # --- 15. DOCUMENTAZIONE OPERATIVA (Art. 9) ---
    {"domanda": "Cos'è la 'Scheda di Verifica'?", "risposta": "Il documento su cui il CT annota l'esito di tutti i controlli effettuati sulla singola vettura.", "riferimento": "Art. 9.1"},
    {"domanda": "Dove vengono riportate le decisioni dei Commissari Sportivi su irregolarità tecniche?", "risposta": "Nell'Albo di Gara (fisico o virtuale) tramite comunicato ufficiale.", "riferimento": "Art. 9.2"},

    # --- 16. CONTROLLO SISTEMI ELETTRONICI (Art. 8 / Art. 252) ---
    {"domanda": "Il CT può richiedere le password della centralina?", "risposta": "Sì, il concorrente deve garantire l'accesso ai dati; il rifiuto equivale a una non conformità.", "riferimento": "Art. 8.2"},
    {"domanda": "Viene controllata la funzionalità del taglia-batteria?", "risposta": "Sì, è un controllo fondamentale: il motore deve spegnersi immediatamente all'azionamento.", "riferimento": "Art. 5"},
    {"domanda": "Come si verifica il restrittore d'aria?", "risposta": "Tramite calibri 'passa-non passa' (tamponi) forniti dai CT o dal Delegato Tecnico.", "riferimento": "Art. 11"},

    # --- 17. AUTODICHIARAZIONI (Novità 2025/2026) ---
    {"domanda": "Cos'è il modulo di autodichiarazione tecnica?", "risposta": "Un documento firmato dal concorrente che attesta la conformità di alcuni elementi (es. serbatoio) per velocizzare le operazioni.", "riferimento": "Art. 5.1 / Allegati App. 5"},
    {"domanda": "L'autodichiarazione esenta la vettura dai controlli fisici?", "risposta": "No, il CT può comunque decidere di verificare fisicamente qualsiasi componente dichiarato.", "riferimento": "Art. 5.1"},
    {"domanda": "Quali sanzioni comporta un'autodichiarazione falsa?", "risposta": "Sanzioni disciplinari gravi, oltre all'esclusione dalla gara, per violazione del principio di lealtà.", "riferimento": "RSN / App. 5"},

    # --- 18. GESTIONE DEI PNEUMATICI ---
    {"domanda": "Come vengono identificati i pneumatici nei rally?", "risposta": "Tramite codici a barre (barcode) o marchiature a fuoco registrate dai CT alla partenza.", "riferimento": "Regolamenti di Settore / App. 5"},
    {"domanda": "Si possono scaldare i pneumatici con termocoperte?", "risposta": "Solo se esplicitamente permesso dal regolamento particolare della gara (es. velocità in pista).", "riferimento": "Art. 252.1"},

    # --- 19. RESPONSABILITÀ DEL CONCORRENTE ---
    {"domanda": "Chi è il responsabile ultimo della conformità della vettura?", "risposta": "Il Concorrente (il titolare della licenza concorrente).", "riferimento": "Art. 1"},
    {"domanda": "Il preparatore della vettura può sostituire il concorrente alle verifiche?", "risposta": "Sì, se munito di delega scritta firmata dal titolare della licenza.", "riferimento": "Art. 4.3"},

    # --- 20. SICUREZZA NEI LOCALI VERIFICA ---
    {"domanda": "Chi può accedere all'area di smontaggio post-gara?", "risposta": "CT, Commissari Sportivi, Concorrente e un numero limitato di meccanici (solitamente due).", "riferimento": "Art. 12.2"},
    {"domanda": "È permesso fumare o usare fiamme libere nei locali verifica?", "risposta": "Assolutamente no, per motivi di sicurezza legati alla presenza di carburanti.", "riferimento": "Art. 2"},
    {"domanda": "Cosa deve fare il CT se ritiene una vettura pericolosa anche se conforme?", "risposta": "Può vietarne la partenza o la prosecuzione informando il Direttore di Gara e i CS.", "riferimento": "Art. 8.1"},
    {"domanda": "La misurazione del rumore (fonometria) è obbligatoria per tutti?", "risposta": "Viene effettuata a campione o se il CT sospetta il superamento dei limiti durante il passaggio in gara.", "riferimento": "Art. 11.3"}
]

# appendice_5.py - Blocco 3 (101-150)

domande_app5_blocco3 = [
    # --- 21. MODULI DI AUTODICHIARAZIONE (Dichiarazioni di Montaggio) ---
    {"domanda": "Cosa deve dichiarare il concorrente riguardo al serbatoio di sicurezza?", "risposta": "Deve compilare un modulo con marca, numero di serie, numero ologramma FIA e date di scadenza/fabbricazione.", "riferimento": "App. 5 - Modulistica Finale"},
    {"domanda": "La dichiarazione di montaggio del roll-bar cosa deve includere?", "risposta": "Il numero di certificazione FIA/ACI, il costruttore e la conformità al disegno omologato.", "riferimento": "App. 5 - Modulistica"},
    {"domanda": "Chi deve firmare le dichiarazioni di conformità tecnica?", "risposta": "Il Concorrente o il suo rappresentante legale, assumendone la piena responsabilità civile e sportiva.", "riferimento": "Art. 1"},
    {"domanda": "È necessaria una dichiarazione per l'abbigliamento?", "risposta": "Sì, spesso viene richiesta una lista (check-list) con i numeri di omologazione di tute e caschi dell'equipaggio.", "riferimento": "Art. 5.4"},

    # --- 22. VERIFICHE PER AUTO STORICHE (Autostoriche) ---
    {"domanda": "Qual è il documento fondamentale per la verifica di un'auto storica?", "risposta": "L'HTP (Historic Technical Passport) FIA o l'Identità ACI Sport.", "riferimento": "Regolamento Settore Storiche / App. 5"},
    {"domanda": "I CT possono verificare la conformità estetica di una storica?", "risposta": "Sì, la vettura deve corrispondere fedelmente al periodo di appartenenza dichiarato.", "riferimento": "Art. 1"},

    # --- 23. GESTIONE DIGITALE E TELEMATICA ---
    {"domanda": "Cosa si intende per 'Verifiche Tecniche Digitali'?", "risposta": "La procedura di caricamento dei documenti e delle foto della vettura su portale ACI prima della gara.", "riferimento": "Art. 5"},
    {"domanda": "I dati scaricati dalle centraline come vengono conservati?", "risposta": "Su supporti crittografati o archiviati nel database tecnico ACI per eventuali confronti successivi.", "riferimento": "Art. 11"},
    {"domanda": "È possibile consultare la fiche d'omologazione in formato digitale?", "risposta": "Sì, purché sia la versione scaricata ufficialmente dal sito FIA/ACI con i relativi contrassegni di autenticità.", "riferimento": "Art. 5.3"},

    # --- 24. RAPPORTI E COMUNICAZIONI (Art. 9) ---
    {"domanda": "Cosa deve contenere il rapporto finale del Commissario Tecnico?", "risposta": "L'elenco delle vetture verificate, le eventuali non conformità riscontrate e le decisioni tecniche prese.", "riferimento": "Art. 9.1"},
    {"domanda": "A chi viene consegnato il rapporto tecnico a fine gara?", "risposta": "Al Direttore di Gara e ai Commissari Sportivi.", "riferimento": "Art. 9.2"},
    {"domanda": "Il CT può rilasciare dichiarazioni alla stampa sull'esito delle verifiche?", "risposta": "No, le comunicazioni ufficiali spettano unicamente ai Commissari Sportivi o all'Addetto Stampa tramite comunicati.", "riferimento": "RSN"},

    # --- 25. SANZIONI E OSTACOLO ALLE VERIFICHE ---
    {"domanda": "Cosa rischia un concorrente che impedisce lo smontaggio di un pezzo?", "risposta": "L'esclusione immediata dalla gara e il deferimento alla Procura Federale.", "riferimento": "Art. 12.3"},
    {"domanda": "Se un pezzo viene sequestrato per analisi, chi lo sigilla?", "risposta": "Il Commissario Tecnico alla presenza del concorrente, utilizzando sacchi o contenitori numerati e sigillati.", "riferimento": "Art. 13"},
    {"domanda": "La mancata presentazione alle verifiche post-gara è sanzionabile?", "risposta": "Sì, equivale a una non conformità tecnica grave e comporta l'esclusione dalla classifica.", "riferimento": "Art. 12.1"},

    # --- 26. PROCEDURE SPECIFICHE RALLY ---
    {"domanda": "Nelle verifiche tecniche dei rally, si controlla il kit di pronto soccorso?", "risposta": "Sì, deve essere presente, integro e non scaduto.", "riferimento": "Art. 253.15"},
    {"domanda": "Viene verificata la presenza del triangolo di emergenza?", "risposta": "Sì, ne devono essere presenti due nelle vetture rally.", "riferimento": "Art. 253.15"},
    {"domanda": "Il coltello taglia-cinture è obbligatorio?", "risposta": "Sì, deve essere a portata di mano di pilota e co-pilota quando sono allacciati.", "riferimento": "Art. 253.15"},

    # --- 27. CONTROLLO DEI PESI (Dettagli) ---
    {"domanda": "Se una bilancia dà risultati diversi, quale valore si considera?", "risposta": "Si effettua una media o si utilizza una procedura di taratura istantanea con pesi campione se disponibili.", "riferimento": "Art. 10"},
    {"domanda": "Il peso della vettura può essere controllato con il serbatoio vuoto?", "risposta": "No, solitamente il peso è 'nel momento in cui la vettura termina la prova', con i liquidi residui.", "riferimento": "Art. 252.4"},

    # --- 28. VERIFICHE TURBINE E RESTRITTORI ---
    {"domanda": "Si può misurare il restrittore con il motore caldo?", "risposta": "Sì, ma il CT deve tenere conto della dilatazione termica o attendere il raffreddamento se la misura è al limite.", "riferimento": "Art. 11"},
    {"domanda": "Cosa succede se il tampone passa attraverso il restrittore?", "risposta": "La vettura è considerata non conforme (il foro è troppo grande).", "riferimento": "Art. 11"},

    # --- 29. COMPORTAMENTO IN AREA VERIFICHE ---
    {"domanda": "È ammesso l'uso dei telefoni cellulari durante lo smontaggio post-gara?", "risposta": "Generalmente è vietato per evitare trasmissioni di dati non autorizzate, salvo permesso dei CT.", "riferimento": "Art. 12"},
    {"domanda": "Chi è responsabile della pulizia del locale dopo lo smontaggio?", "risposta": "L'organizzatore, ma il concorrente deve collaborare nel non disperdere liquidi (olio/acqua).", "riferimento": "Art. 2"},

    # --- 30. CHIUSURA DELLE OPERAZIONI ---
    {"domanda": "Quando finisce ufficialmente il compito del CT in una gara?", "risposta": "Dopo la pubblicazione delle classifiche definitive e il rilascio delle vetture dal Parco Chiuso.", "riferimento": "Art. 14"},
    {"domanda": "Il CT deve segnalare se una vettura ha subito un incidente grave?", "risposta": "Sì, deve annotarlo sul Passaporto Tecnico per richiedere una revisione prima della gara successiva.", "riferimento": "Art. 6"},
    {"domanda": "Il prelievo di carburante può essere fatto anche dal serbatoio di un'auto di un concorrente ritirato?", "risposta": "Sì, se il ritiro è avvenuto per motivi tecnici sospetti.", "riferimento": "Art. 17"},
    {"domanda": "Le verifiche tecniche sono pubbliche?", "risposta": "No, l'accesso è limitato per garantire la serenità del lavoro dei tecnici e il segreto industriale dei preparatori.", "riferimento": "Art. 2"},
    {"domanda": "Qual è la validità di un verbale di non conformità?", "risposta": "È un atto ufficiale che fa fede fino a prova contraria o appello.", "riferimento": "RSN"},
    {"domanda": "Si possono fare foto durante le verifiche?", "risposta": "Solo i CT e i delegati ufficiali sono autorizzati a fotografare i dettagli tecnici per il rapporto.", "riferimento": "Art. 9"}
]

domande_db_app5 = domande_app5_blocco1 + domande_app5_blocco2 + domande_app5_blocco3

# appendice_6.py - Blocco 1 (1-50)

domande_app6_blocco1 = [
    # --- 1. GENERALITÀ E ACCESSO (Art. 1) ---
    {"domanda": "Qual è la principale novità introdotta dall'Appendice 6 per l'accesso ai servizi?", "risposta": "L'attivazione di un nuovo standard di accesso all'Area Riservata del sito ACI Sport, riservato ai soli licenziati tramite registrazione 'una tantum'.", "riferimento": "Art. 1"},
    {"domanda": "Cosa deve fare un licenziato se le vecchie credenziali non sono più valide?", "risposta": "Deve registrarsi nuovamente nell'Area Riservata fornendo dati anagrafici che devono coincidere con quelli del gestionale licenze.", "riferimento": "Art. 1"},
    {"domanda": "Quali funzioni sono state rinforzate nel nuovo portale?", "risposta": "I sistemi di accesso al database e le funzioni di acquisto con carta di credito per i passaporti tecnici.", "riferimento": "Art. 1"},

    # --- 2. IL PASSAPORTO TECNICO DIGITALE (Art. 2) ---
    {"domanda": "Che cos'è il Passaporto Tecnico Digitale?", "risposta": "È il documento digitale che sostituisce il vecchio libretto cartaceo e contiene tutte le specifiche e la storia tecnica della vettura.", "riferimento": "Art. 2"},
    {"domanda": "Chi può richiedere il rilascio di un nuovo Passaporto Tecnico?", "risposta": "Il possessore della vettura, che deve essere titolare di una licenza ACI Sport in corso di validità (Conduttore, Concorrente, Scuderia o Preparatore).", "riferimento": "Art. 2"},
    {"domanda": "Quali dati sono indispensabili per la richiesta del passaporto?", "risposta": "Dati del possessore, numero di telaio, marca, modello, cilindrata, gruppo e classe di appartenenza.", "riferimento": "Art. 2"},
    {"domanda": "È possibile richiedere un passaporto per una vettura priva di numero di telaio?", "risposta": "No, il numero di telaio deve essere presente, leggibile e corrispondente a quello punzonato sulla scocca.", "riferimento": "Art. 2"},

    # --- 3. PROCEDURA DI RILASCIO E COSTI ---
    {"domanda": "Come avviene il pagamento per il Passaporto Tecnico?", "risposta": "Esclusivamente online tramite carta di credito nell'Area Riservata del sito federale.", "riferimento": "Art. 2"},
    {"domanda": "Cosa deve fare il concorrente dopo aver pagato la richiesta online?", "risposta": "Deve contattare un Commissario Tecnico abilitato per la verifica fisica della vettura e l'inserimento dei dati tecnici e delle foto.", "riferimento": "Art. 3"},
    {"domanda": "Quali foto sono obbligatorie per il passaporto digitale?", "risposta": "Vettura di tre quarti anteriore, tre quarti posteriore, vano motore, abitacolo, numero di telaio e targhetta roll-bar.", "riferimento": "Manuale Operativo CT"},

    # --- 4. VALIDITÀ E RINNOVO ---
    {"domanda": "Qual è la validità temporale del Passaporto Tecnico?", "risposta": "Il passaporto non scade, ma deve essere aggiornato in caso di modifiche tecniche o cambio di categoria.", "riferimento": "Art. 2"},
    {"domanda": "Il 'visto' annuale è ancora obbligatorio?", "risposta": "Sì, ogni anno il passaporto deve essere convalidato tramite una verifica tecnica che attesti il mantenimento dei requisiti di sicurezza.", "riferimento": "Art. 4"},
    {"domanda": "Cosa succede se il passaporto non viene rinnovato annualmente?", "risposta": "La vettura non può essere ammessa alle competizioni finché non viene effettuata la verifica di rinnovo.", "riferimento": "Art. 4"},

    # --- 5. PASSAGGIO DI PROPRIETÀ (VARIAZIONE POSSESSORE) ---
    {"domanda": "Come si richiede la variazione della qualifica di 'possessore della vettura'?", "risposta": "Tramite l'invio del Modulo 'Allegato A' all'ufficio tecnico ACI Sport, firmato dal vecchio e dal nuovo possessore.", "riferimento": "Allegato A"},
    {"domanda": "Quali documenti devono essere allegati alla richiesta di cambio possessore?", "risposta": "La scannerizzazione del documento di proprietà (ove esistente) e la copia delle licenze sportive.", "riferimento": "Allegato A"},
    {"domanda": "A quale indirizzo email va inviata la richiesta di variazione?", "risposta": "All'indirizzo ufficiotecnico@csai.aci.it.", "riferimento": "Allegato A"},
    {"domanda": "Chi può firmare la richiesta se il vecchio possessore non è più rintracciabile?", "risposta": "Il nuovo possessore deve fornire prova legale dell'acquisto (fattura o atto di vendita) e assumersi la responsabilità della richiesta.", "riferimento": "Art. 5"},

    # --- 6. DUPLICATI E SMARRIMENTI ---
    {"domanda": "In caso di smarrimento delle credenziali, come si procede?", "risposta": "Bisogna utilizzare la procedura di recupero password sul sito ACI Sport o contattare l'assistenza informatica.", "riferimento": "Art. 1"},
    {"domanda": "Si può stampare una copia cartacea del passaporto digitale?", "risposta": "Sì, il sistema permette di generare un file PDF stampabile che il concorrente deve portare alle gare.", "riferimento": "Art. 2"},

    # --- 7. RUOLO DEL COMMISSARIO TECNICO NELL'APP. 6 ---
    {"domanda": "Il CT può rifiutarsi di completare un passaporto?", "risposta": "Sì, se riscontra difformità gravi tra la vettura reale e i dati dichiarati o se la vettura non è sicura.", "riferimento": "Art. 3"},
    {"domanda": "Chi è responsabile della veridicità delle foto inserite?", "risposta": "Il Commissario Tecnico che effettua la verifica e carica i dati nel sistema.", "riferimento": "Art. 3"},
    {"domanda": "Il CT percepisce un compenso per il rilascio del passaporto?", "risposta": "Il compenso per la prestazione tecnica è regolato dalle tariffe federali o accordi privati se fuori gara.", "riferimento": "Art. 3"},

    # --- 8. REGOLE PER LE VETTURE DI NUOVA COSTRUZIONE ---
    {"domanda": "Una vettura appena costruita può correre senza passaporto?", "risposta": "No, il passaporto deve essere emesso e validato prima dell'iscrizione alla prima gara.", "riferimento": "Art. 2"},
    {"domanda": "Cosa si intende per 'Vettura di Identità ACI'?", "risposta": "Una vettura che non ha un'omologazione FIA internazionale ma corre con specifiche tecniche nazionali approvate.", "riferimento": "Art. 6"},

    # --- 9. SANZIONI AMMINISTRATIVE ---
    {"domanda": "Cosa succede se si presenta un passaporto con dati falsificati?", "risposta": "Il passaporto viene annullato e il concorrente deferito agli organi di giustizia sportiva.", "riferimento": "RSN"},
    {"domanda": "La mancata esibizione del passaporto alle verifiche cosa comporta?", "risposta": "La non ammissione alla gara, salvo autorizzazione eccezionale dei Commissari Sportivi.", "riferimento": "Appendice 5"},

    # --- 10. DETTAGLI SULLA COMPILAZIONE ---
    {"domanda": "Il numero di serie del roll-bar deve essere inserito nel passaporto?", "risposta": "Sì, è un dato obbligatorio insieme alla foto della targhetta del costruttore.", "riferimento": "Art. 2"},
    {"domanda": "La cilindrata dichiarata deve essere quella nominale o reale?", "risposta": "Deve essere indicata la cilindrata esatta calcolata (Alesaggio/Corsa) e la classe di appartenenza.", "riferimento": "Art. 2"},
    {"domanda": "Si possono aggiungere note tecniche al passaporto dopo il rilascio?", "risposta": "Sì, i CT possono aggiungere annotazioni in occasione delle verifiche effettuate nelle singole gare.", "riferimento": "Art. 4"},
    {"domanda": "Il passaporto digitale è obbligatorio per tutte le categorie?", "risposta": "Sì, è lo standard per tutte le vetture che partecipano a competizioni sotto l'egida ACI Sport.", "riferimento": "Art. 2"}
]

# appendice_6.py - Blocco 2 (51-100)

domande_app6_blocco2 = [
    # --- 11. DETTAGLI SULLE FOTO DEL PASSAPORTO (Art. 3) ---
    {"domanda": "Come deve essere scattata la foto di 'tre quarti anteriore'?", "risposta": "Deve mostrare chiaramente il frontale e una fiancata completa della vettura, con targa o numero di gara se presenti.", "riferimento": "Manuale Operativo CT"},
    {"domanda": "Cosa deve essere chiaramente leggibile nella foto del numero di telaio?", "risposta": "Tutti i caratteri punzonati sulla scocca e l'area circostante per verificare l'assenza di manomissioni.", "riferimento": "Art. 2"},
    {"domanda": "Nella foto dell'abitacolo, cosa deve essere visibile?", "risposta": "Il sedile del pilota, le cinture e la parte anteriore del roll-bar (montanti A).", "riferimento": "Art. 2"},
    {"domanda": "Perché è necessaria la foto della targhetta del roll-bar?", "risposta": "Per certificare il numero di omologazione del costruttore e la conformità alla fiche allegata.", "riferimento": "Art. 2"},

    # --- 12. GESTIONE DELLE MODIFICHE TECNICHE ---
    {"domanda": "Se cambio il motore con uno di cilindrata diversa, devo cambiare passaporto?", "risposta": "Sì, il passaporto deve essere aggiornato o riemesso se la modifica comporta il cambio di classe o gruppo.", "riferimento": "Art. 2"},
    {"domanda": "Chi può inserire le modifiche tecniche nel sistema digitale?", "risposta": "Un Commissario Tecnico abilitato, dopo aver verificato fisicamente la modifica.", "riferimento": "Art. 3"},
    {"domanda": "Cosa succede se i dati tecnici nel database non corrispondono alla fiche d'omologazione?", "risposta": "Il CT deve segnalare l'incongruenza e il passaporto non può essere convalidato fino alla correzione.", "riferimento": "Art. 5"},

    # --- 13. VETTURE STORICHE E HTP (Art. 6) ---
    {"domanda": "Il Passaporto Tecnico Digitale è richiesto anche per le autostoriche?", "risposta": "Sì, integra le informazioni contenute nell'HTP (Historic Technical Passport) per la gestione amministrativa ACI.", "riferimento": "Art. 6"},
    {"domanda": "Quale foto aggiuntiva è spesso richiesta per le vetture storiche?", "risposta": "Foto del motore che mostrino la conformità dei sistemi di alimentazione originali (es. carburatori).", "riferimento": "Manuale CT"},

    # --- 14. PROCEDURE PER I PROTOTIPI E VETTURE E2 ---
    {"domanda": "Per le vetture Formula o Prototipi, quali foto specifiche sono necessarie?", "risposta": "Foto dettagliate della centina di sicurezza (Roll-hoop) e delle strutture di assorbimento urti (Crash box).", "riferimento": "Art. 2"},
    {"domanda": "I passaporti per i prototipi hanno scadenze diverse?", "risposta": "No, ma richiedono verifiche di sicurezza più frequenti sui componenti a vita limitata.", "riferimento": "Art. 4"},

    # --- 15. VARIAZIONE POSSESSORE - CASI PARTICOLARI (Allegato A) ---
    {"domanda": "Il noleggiatore può essere il 'possessore' sul passaporto?", "risposta": "Sì, se è titolare di licenza di Preparatore/Noleggiatore in corso di validità.", "riferimento": "Allegato A"},
    {"domanda": "In caso di fallimento di una scuderia, come si recupera il passaporto?", "risposta": "Il curatore fallimentare deve firmare la cessione o va presentata la documentazione d'asta.", "riferimento": "Art. 5"},

    # --- 16. COSTI E TARIFFE ---
    {"domanda": "La tariffa per il duplicato del passaporto è uguale al primo rilascio?", "risposta": "Solitamente è ridotta, ma dipende dalle tabelle tasse correnti pubblicate annualmente.", "riferimento": "Art. 2"},
    {"domanda": "Se la richiesta viene annullata per colpa del concorrente, il pagamento viene rimborsato?", "risposta": "No, le tasse amministrative non sono solitamente rimborsabili.", "riferimento": "Area Riservata ACI"},

    # --- 17. SICUREZZA INFORMATICA (Art. 1) ---
    {"domanda": "Cosa garantisce l'accesso tramite Area Riservata?", "risposta": "L'univocità del legame tra licenza sportiva e operazione effettuata (firma elettronica debole).", "riferimento": "Art. 1"},
    {"domanda": "I dati del passaporto sono visibili a tutti i tesserati?", "risposta": "No, solo al possessore, ai Commissari Tecnici e agli ufficiali di gara autorizzati.", "riferimento": "Art. 1"},

    # --- 18. VERIFICHE ANTE-GARA E PASSAPORTO ---
    {"domanda": "Il CT di gara può invalidare un passaporto emesso da un collega?", "risposta": "Sì, se riscontra errori palesi o se la vettura è stata manomessa dopo il rilascio.", "riferimento": "App. 5 / App. 6"},
    {"domanda": "Dove viene apposto il 'visto' di verifica in gara?", "risposta": "Nel sistema digitale e, se richiesto, sulla stampa cartacea del passaporto.", "riferimento": "Art. 4"},

    # --- 19. RESPONSABILITÀ DEL CT (Art. 3) ---
    {"domanda": "Il CT risponde civilmente di un errore nel passaporto?", "risposta": "Il CT agisce come pubblico ufficiale sportivo; errori gravi possono portare alla sospensione della licenza tecnica.", "riferimento": "Regolamento CT"},
    {"domanda": "Cosa deve fare il CT se il numero di telaio è abraso?", "risposta": "Deve bloccare la procedura e informare immediatamente l'Ufficio Tecnico ACI e i Commissari Sportivi.", "riferimento": "Art. 2"}
]

# appendice_6.py - Blocco 3 (101-150)

domande_app6_blocco3 = [
    # --- 20. SCADENZE COMPONENTI NEL PASSAPORTO ---
    {"domanda": "Nel passaporto digitale vengono registrate le scadenze dei sedili?", "risposta": "Sì, è fondamentale per permettere ai CT di gara un controllo rapido tramite database.", "riferimento": "Art. 2"},
    {"domanda": "Cosa succede quando le cinture registrate nel passaporto scadono?", "risposta": "Il sistema genera un avviso e il passaporto deve essere aggiornato con i dati delle nuove cinture.", "riferimento": "Art. 4"},

    # --- 21. COMUNICAZIONI CON L'UFFICIO TECNICO (Allegato A) ---
    {"domanda": "Qual è il tempo medio per la lavorazione di un cambio possessore?", "risposta": "Solitamente 5-10 giorni lavorativi dalla ricezione dell'Allegato A corretto.", "riferimento": "Prassi Amministrativa"},
    {"domanda": "Si può inviare la richiesta di variazione via fax?", "risposta": "Sì, al numero 02 760 14 479, anche se la mail è preferibile.", "riferimento": "Allegato A"},

    # --- 22. VETTURE ESTERE ---
    {"domanda": "Una vettura con passaporto di una ASN estera può correre in Italia?", "risposta": "Sì, per gare internazionali o se previsto dal RPG, ma per campionati nazionali serve spesso il passaporto ACI.", "riferimento": "Art. 2"},
    {"domanda": "Il passaporto ACI è valido all'estero?", "risposta": "Sì, nelle gare zona FIA, come documento tecnico ufficiale del paese d'origine.", "riferimento": "Art. 2"},

    # --- 23. AGGIORNAMENTI DI GRUPPO E CLASSE ---
    {"domanda": "Cosa si intende per 'Rinnovo Tecnico'?", "risposta": "La procedura per aggiornare un passaporto di una vettura che passa, ad esempio, da Gruppo N a Gruppo A.", "riferimento": "Art. 2"},
    {"domanda": "È necessaria una nuova verifica fisica per il cambio di gruppo?", "risposta": "Sì, obbligatoriamente.", "riferimento": "Art. 3"},

    # --- 24. REGOLE PER I MEZZI DI ASSISTENZA ---
    {"domanda": "Anche i mezzi di assistenza devono avere il passaporto tecnico?", "risposta": "No, il passaporto tecnico dell'Appendice 6 è riservato solo alle vetture da competizione.", "riferimento": "Art. 1"},

    # --- 25. CASI DI RADIAZIONE ---
    {"domanda": "Un passaporto può essere 'ritirato' definitivamente?", "risposta": "Sì, in caso di radiazione della vettura per distruzione o se dichiarata non più sicura in modo permanente.", "riferimento": "Art. 5"},
    {"domanda": "Chi decide la radiazione tecnica di una vettura?", "risposta": "L'Ufficio Tecnico ACI Sport su rapporto motivato dei Commissari Tecnici.", "riferimento": "Art. 5"},

    # --- 26. UTILIZZO DEL TABLET NELLE VERIFICHE ---
    {"domanda": "I CT usano il cartaceo o il tablet per consultare l'App. 6?", "risposta": "Le verifiche moderne prevedono l'uso di dispositivi mobili collegati al database in tempo reale.", "riferimento": "Art. 1"},

    # --- 27. CONCLUSIONI AMMINISTRATIVE ---
    {"domanda": "Qual è l'ultima versione dell'Appendice 6?", "risposta": "Quella pubblicata nell'Annuario Sportivo Nazionale dell'anno in corso (2026 nel documento fornito).", "riferimento": "Art. 1"},
    {"domanda": "In caso di discrepanza tra sito web e Appendice 6 cartacea, cosa prevale?", "risposta": "Prevale sempre l'ultima circolare o aggiornamento pubblicato sul sito ufficiale ACI Sport.", "riferimento": "RSN"},
    {"domanda": "Il possesso del passaporto garantisce l'ammissione alla gara?", "risposta": "No, è solo una condizione necessaria; l'ammissione dipende dall'esito delle verifiche sportive e tecniche in loco.", "riferimento": "Art. 1"}
]

# Database Finale: 150 domande per Appendice 6 completate.
domande_app6 = domande_app6_blocco1 + domande_app6_blocco2 + domande_app6_blocco3

# appendice_7.py - 20 Domande Dettagliate

domande_app7 = [
    {"domanda": "Qual è la funzione principale dell'Appendice 7?", "risposta": "Elencare e coordinare i regolamenti tecnici FIA (Allegato J) e le norme nazionali ACI Sport applicabili alle varie categorie di vetture.", "riferimento": "App. 7 - Premessa"},
    {"domanda": "Quale articolo dell'Allegato J definisce le 'Classificazioni e Definizioni' generali?", "risposta": "L'Articolo 251.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Per le vetture di Gruppo N, A e RGT, quale articolo definisce le 'Prescrizioni Generali'?", "risposta": "L'Articolo 252.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Quale articolo della FIA si riferisce specificamente agli equipaggiamenti di sicurezza per Gruppo N e A?", "risposta": "L'Articolo 253.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Cosa disciplina l'Articolo 254A?", "risposta": "Il regolamento specifico per le vetture Super 2000 Rally.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Quale articolo FIA si applica alle vetture WRC (World Rally Car)?", "risposta": "L'Articolo 255A.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Qual è l'articolo di riferimento per le vetture del Gruppo CN (Sport Produzione)?", "risposta": "L'Articolo 259.", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Quale articolo disciplina le vetture Gruppo R (Rally5, Rally4, Rally3, Rally2)?", "risposta": "L'Articolo 260 e 261 (a seconda della specifica).", "riferimento": "Cap. I - Articoli Allegato J"},
    {"domanda": "Cosa definisce il Capitolo II dell'Appendice 7?", "risposta": "Le varianti e i regolamenti per le vetture di interesse nazionale (es. Gruppo Speciale, E1 Italia).", "riferimento": "Cap. II - Norme Nazionali"},
    {"domanda": "Dove si trovano le norme per le vetture Racing Start e Racing Start Plus?", "risposta": "All'interno dei Regolamenti Tecnici Nazionali citati nel Capitolo II dell'Appendice 7.", "riferimento": "Cap. II"},
    {"domanda": "Le fiches d'omologazione delle vetture straniere sono sempre valide in Italia?", "risposta": "Sì, ma per le gare titolate nazionali devono spesso essere accompagnate dalla traduzione o dal timbro di conformità ACI Sport.", "riferimento": "Note Finali - App. 7"},
    {"domanda": "Come viene identificata l'ultima estensione d'omologazione in una fiche?", "risposta": "Si trova nell'ultima pagina della fiche, con i numeri in alto a destra (es. 01/01 VO).", "riferimento": "Modulistica finale - App. 7"},
    {"domanda": "Le estensioni di fiche straniere timbrate 'CSAI' sono valide per gare titolate FIA?", "risposta": "No, non sono valide per gare con titolazione internazionale FIA.", "riferimento": "Avvertenze - App. 7"},
    {"domanda": "A quale indirizzo deve essere spedita la documentazione per le fiches?", "risposta": "All'ufficio tecnico ACI Sport di Milano, secondo gli orari e gli indirizzi indicati nel modulo.", "riferimento": "Modulistica finale"},
    {"domanda": "Qual è il significato della sigla 'VO' in una fiche d'omologazione?", "risposta": "Variante Opzione (Option Variant).", "riferimento": "Definizioni Fiche"},
    {"domanda": "Qual è il significato della sigla 'VF' in una fiche?", "risposta": "Variante di Fornitura (Supply Variant).", "riferimento": "Definizioni Fiche"},
    {"domanda": "Chi può richiedere l'estensione di una fiche nazionale?", "risposta": "Il costruttore o il detentore dell'omologazione tramite richiesta formale ad ACI Sport.", "riferimento": "Cap. III"},
    {"domanda": "Cosa specifica l'Appendice 7 riguardo ai 'Regolamenti Particolari' (RPG)?", "risposta": "Che i regolamenti tecnici elencati integrano quanto scritto nel Regolamento Particolare di ogni singola gara.", "riferimento": "Art. 1"},
    {"domanda": "Il modulo di richiesta fiche può essere inviato per posta ordinaria?", "risposta": "Sì, o consegnato a mano agli uffici di Milano negli orari indicati.", "riferimento": "Modulistica finale"},
    {"domanda": "Quali sono gli orari di apertura dell'ufficio sportivo ACI di Milano indicati nel documento?", "risposta": "Dalle 8,00 alle 12,45 dal lunedì al venerdì.", "riferimento": "Pagina 19 - App. 7"}
]

# rsn_2026_database_updated.py

domande_rsn_2026 = [
    # --- PRINCIPI GENERALI ---
    {"domanda": "Chi rappresenta l'unico potere sportivo internazionale automobilistico?", "risposta": "La FIA (Federazione Internazionale dell'Automobile).", "riferimento": "RSN Cap. I, Art. 1"},
    {"domanda": "Quali sono i principi fondamentali della FIA?", "risposta": "Sicurezza e parità sportiva.", "riferimento": "RSN Cap. I, Art. 2"},
    {"domanda": "Qual è lo scopo del Code FIA?", "risposta": "Incoraggiare e facilitare lo sport automobilistico internazionale.", "riferimento": "RSN Cap. I, Art. 3"},
    {"domanda": "Cos'è il Tribunale Internazionale della FIA?", "risposta": "L'ultima istanza per controversie internazionali.", "riferimento": "RSN Cap. I, Art. 5"},
    {"domanda": "Quale facoltà ha l'ASN riguardo all'interpretazione del Code?", "risposta": "Decidere su questioni nazionali purché non in contrasto con la FIA.", "riferimento": "RSN Cap. I, Art. 6"},
    {"domanda": "Quante ASN riconosce la FIA per Paese?", "risposta": "Una sola.", "riferimento": "RSN Cap. I, Art. 7"},
    {"domanda": "Chi è il titolare del potere sportivo in Italia?", "risposta": "L'Automobile Club d'Italia (ACI).", "riferimento": "RSN Cap. I, Art. 8"},
    {"domanda": "Chi riconosce l'ACI come ASN per l'Italia?", "risposta": "Il CONI.", "riferimento": "RSN Cap. I, Art. 8.1"},
    {"domanda": "A chi spetta la potestà giurisdizionale in ACI?", "risposta": "Agli Organi di Giustizia Sportiva ACI.", "riferimento": "RSN Cap. I, Art. 10"},
    {"domanda": "Cosa succede se una materia non è prevista dal RSN?", "risposta": "Si rinvia alle norme del Code FIA.", "riferimento": "RSN Cap. I, Art. 12"},
    {"domanda": "Qual è la finalità dei Regolamenti di Settore (RDS)?", "risposta": "Stabilire regole di svolgimento e controllo dell'attività nazionale.", "riferimento": "RSN Cap. I, Art. 13"},
    {"domanda": "Chi decide sulle interpretazioni dei regolamenti ACI?", "risposta": "La Giunta Sportiva ACI.", "riferimento": "RSN Cap. I, Art. 14"},
    {"domanda": "Chi deve obbligatoriamente avere la licenza ACI?", "risposta": "Chi svolge attività agonistica, tecnica, organizzativa o decisionale.", "riferimento": "RSN Cap. I, Art. 15"},
    {"domanda": "Cosa comporta il possesso della licenza circa la giustizia?", "risposta": "Rinuncia ad adire sedi diverse da quelle sportive.", "riferimento": "RSN Cap. I, Art. 16"},
    {"domanda": "Cos'è la responsabilità oggettiva del licenziato?", "risposta": "Risponde dei comportamenti di chi lo sostiene, anche se non licenziato.", "riferimento": "RSN Cap. I, Art. 17"},
    {"domanda": "La non conoscenza dei regolamenti è una scusante?", "risposta": "No, non può essere invocata a nessun effetto.", "riferimento": "RSN Cap. I, Art. 18"},
    {"domanda": "Cosa impone il Principio di Lealtà?", "risposta": "Comportarsi con lealtà e correttezza in ogni rapporto sportivo.", "riferimento": "RSN Cap. I, Art. 19"},
    {"domanda": "Quale legge punisce la frode in competizione?", "risposta": "La Legge 401/1989.", "riferimento": "RSN Cap. I, Art. 20"},
    {"domanda": "Cosa prevede il Principio di Non Violenza?", "risposta": "Astensione da condotte lesive dell'integrità fisica e morale.", "riferimento": "RSN Cap. I, Art. 21"},
    {"domanda": "Qual è il limite alle dichiarazioni pubbliche dei licenziati?", "risposta": "Non devono ledere la reputazione di organismi o soggetti sportivi.", "riferimento": "RSN Cap. I, Art. 22"},

    # --- ATTIVITÀ SPORTIVA ---
    {"domanda": "Chi approva ogni manifestazione nazionale?", "risposta": "Il Presidente dell'ACI o un suo delegato.", "riferimento": "RSN Cap. II, Art. 25"},
    {"domanda": "Quali documenti disciplinano una gara?", "risposta": "RSN, RDS e Regolamento Particolare di Gara (RPG).", "riferimento": "RSN Cap. II, Art. 26"},
    {"domanda": "Chi controlla l'applicazione dei regolamenti in gara?", "risposta": "Almeno un Ufficiale di Gara designato ACI.", "riferimento": "RSN Cap. II, Art. 27"},
    {"domanda": "Dove vanno iscritte le gare internazionali?", "risposta": "Nel Calendario Internazionale FIA.", "riferimento": "RSN Cap. II, Art. 28"},
    {"domanda": "Dove devono svolgersi le manifestazioni?", "risposta": "Su percorsi omologati o collaudati ACI/FIA.", "riferimento": "RSN Cap. II, Art. 30"},
    {"domanda": "Cosa distingue l'attività agonistica?", "risposta": "Il valore determinante dato alla prestazione.", "riferimento": "RSN Cap. II, Art. 32"},
    {"domanda": "Quali fattori determinano l'agonismo?", "risposta": "Tempo, distanza, abilità di guida e impegno fisico.", "riferimento": "RSN Cap. II, Art. 33"},
    {"domanda": "Che certificato serve per gare agonistiche?", "risposta": "Idoneità sportiva agonistica.", "riferimento": "RSN Cap. II, Art. 34"},
    {"domanda": "I test con vetture da gara sono agonistici?", "risposta": "Sì, sono considerati attività a contenuto agonistico.", "riferimento": "RSN Cap. II, Art. 35"},
    {"domanda": "Cosa sono le gare di abilità?", "risposta": "Slalom, Formula Challenge, Velocità su terra/ghiaccio e Regolarità.", "riferimento": "RSN Cap. II, Art. 36"},
    {"domanda": "Cosa definisce una gara 'a ridotto contenuto agonistico'?", "risposta": "La presenza ridotta dei fattori agonistici (es. regolarità).", "riferimento": "RSN Cap. II, Art. 37"},
    {"domanda": "Che certificato serve per gare non agonistiche?", "risposta": "Idoneità sportiva non agonistica.", "riferimento": "RSN Cap. II, Art. 38"},
    {"domanda": "Chi supervisiona gare valide per titoli FIA?", "risposta": "La FIA.", "riferimento": "RSN Cap. II, Art. 40"},
    {"domanda": "Chi può correre in gare internazionali non titolate FIA in Italia?", "risposta": "Anche licenziati nazionali.", "riferimento": "RSN Cap. II, Art. 41"},
    {"domanda": "Cosa sono i test fuori programma di gara?", "risposta": "Prove di vetture o componenti fuori dalle competizioni ufficiali.", "riferimento": "RSN Cap. II, Art. 42"},
    {"domanda": "Cos'è il 'Volante d'Oro'?", "risposta": "Premio ACI per piloti distintisi a livello internazionale.", "riferimento": "RSN Cap. II, Art. 44"},
    {"domanda": "Dicitura obbligatoria per risultati non ufficiali?", "risposta": "'Con riserva della pubblicazione ufficiale FIA o ACI'.", "riferimento": "RSN Cap. II, Art. 45"},
    {"domanda": "Chi stabilisce i punteggi dei Campionati?", "risposta": "I regolamenti dei singoli Campionati/Trofei.", "riferimento": "RSN Cap. II, Art. 46"},
    {"domanda": "Vittoria di più titoli: quale premio si assegna?", "risposta": "Solo quello di livello maggiore (salvo Under 25/Femminile).", "riferimento": "RSN Cap. II, Art. 47"},
    {"domanda": "Le gare di Regolarità su cosa si basano?", "risposta": "Sul rispetto di tempi prestabiliti o medie imposte.", "riferimento": "RSN Cap. II, Art. 36.4"},

    # --- CALENDARIO SPORTIVO ---
    {"domanda": "Rinvio gara oltre 24h: cosa succede alle tasse?", "risposta": "Vanno rimborsate entro 10 giorni.", "riferimento": "RSN Cap. IV, Art. 50"},
    {"domanda": "Annullamento forza maggiore: l'organizzatore può trattenere quote?", "risposta": "Sì, per spese documentate alla Federazione.", "riferimento": "RSN Cap. IV, Art. 51"},
    {"domanda": "Cos'è il Programma di gara?", "risposta": "Documento informativo ufficiale dopo approvazione RPG.", "riferimento": "RSN Cap. IV, Art. 52"},
    {"domanda": "L'RPG può sostituire il programma?", "risposta": "Sì, se contiene le medesime informazioni.", "riferimento": "RSN Cap. IV, Art. 53"},
    {"domanda": "Cosa deve indicare il RPG sul Parco Chiuso?", "risposta": "Posizionamento esatto e percorso d'accesso.", "riferimento": "RSN Cap. IV, Art. 55"},
    {"domanda": "Cosa deve contenere il piano di sicurezza pubblico?", "risposta": "Indicazioni per l'incolumità degli spettatori.", "riferimento": "RSN Cap. IV, Art. 56"},
    {"domanda": "Chi informa i commissari di percorso dei rischi?", "risposta": "Il Direttore di Gara.", "riferimento": "RSN Cap. IV, Art. 57"},
    {"domanda": "Gare su strade aperte: quale norma si segue?", "risposta": "Il Codice della Strada.", "riferimento": "RSN Cap. IV, Art. 58"},
    {"domanda": "Chi sanziona infrazioni stradali in gara?", "risposta": "Commissari Sportivi o Giudice Unico.", "riferimento": "RSN Cap. IV, Art. 59"},
    {"domanda": "Nulla-osta ministeriale: per quali gare è obbligatorio?", "risposta": "Salite, Rally, Slalom > 3km e gare con chiusura traffico.", "riferimento": "RSN Cap. IV, Art. 60"},
    {"domanda": "Le gare fuoristrada necessitano di nulla-osta ministeriale stradale?", "risposta": "No, non rientrano in tale disciplina specifica.", "riferimento": "RSN Cap. IV, Art. 61"},
    {"domanda": "Termine rimborso tasse per gara annullata?", "risposta": "10 giorni dalla data prevista.", "riferimento": "RSN Cap. IV, Art. 50.2"},
    {"domanda": "Cosa deve indicare il RPG riguardo alle bandiere?", "risposta": "Tipi di bandiere e cartelli di segnalazione usati.", "riferimento": "RSN Cap. IV, Art. 62"},
    {"domanda": "Documenti originali richiesti alle verifiche?", "risposta": "Licenza e documento d'identità.", "riferimento": "RSN Cap. IV, Art. 63"},
    {"domanda": "A cosa si impegna l'organizzatore chiedendo il permesso?", "risposta": "A ottenere tutte le autorizzazioni amministrative e di PS.", "riferimento": "RSN Cap. IV, Art. 64"},
    {"domanda": "Cosa deve contenere il Road Book per i commissari?", "risposta": "Posizioni e attività da svolgere sul percorso.", "riferimento": "RSN Cap. IV, Art. 65"},
    {"domanda": "L'evacuazione incidenti dove va specificata?", "risposta": "Nel piano di sicurezza/RPG.", "riferimento": "RSN Cap. IV, Art. 66"},
    {"domanda": "Chi deve assicurare il passaggio dei mezzi di soccorso?", "risposta": "Il Direttore di Gara tramite i servizi predisposti.", "riferimento": "RSN Cap. IV, Art. 67"},
    {"domanda": "Un RPG non approvato è valido?", "risposta": "No, deve essere approvato dall'ACI.", "riferimento": "RSN Cap. IV, Art. 68"},
    {"domanda": "Qual è la validità di una gara?", "risposta": "Quella indicata specificamente nel programma/calendario.", "riferimento": "RSN Cap. IV, Art. 69"},

    # --- CONCORRENTI E CONDUTTORI ---
    {"domanda": "Chi è il Concorrente?", "risposta": "Titolare di licenza che iscrive la vettura.", "riferimento": "RSN Cap. VII, Art. 80"},
    {"domanda": "Chi è il Conduttore?", "risposta": "Titolare di licenza che guida la vettura.", "riferimento": "RSN Cap. VII, Art. 81"},
    {"domanda": "Età minima licenza conduttore (no kart)?", "risposta": "18 anni, salvo deroghe Under.", "riferimento": "RSN Cap. VII, Art. 82"},
    {"domanda": "Responsabilità meccanici: a chi spetta?", "risposta": "Al Concorrente.", "riferimento": "RSN Cap. VII, Art. 84"},
    {"domanda": "Gara con licenza non rinnovata: conseguenza?", "risposta": "Esclusione e possibili sanzioni disciplinari.", "riferimento": "RSN Cap. VII, Art. 85"},
    {"domanda": "Visto di uscita (Authorization): quando serve?", "risposta": "Per conduttori stranieri in gare nazionali (ove previsto).", "riferimento": "RSN Cap. VII, Art. 86"},
    {"domanda": "Obbligo ricognizione percorso?", "risposta": "Rispettare orari, RPG e Codice della Strada.", "riferimento": "RSN Cap. VII, Art. 87"},
    {"domanda": "Cambio conduttore dopo iscrizione?", "risposta": "Possibile previa approvazione prima delle verifiche.", "riferimento": "RSN Cap. VII, Art. 88"},
    {"domanda": "Due vetture stessa classe: può un concorrente?", "risposta": "Sì, con conduttori diversi.", "riferimento": "RSN Cap. VII, Art. 89"},
    {"domanda": "Responsabilità in solido equipaggio?", "risposta": "Sì, per le infrazioni commesse in gara.", "riferimento": "RSN Cap. VII, Art. 90"},
    {"domanda": "Rifiuto controllo medico in gara?", "risposta": "Esclusione immediata e deferimento.", "riferimento": "RSN Cap. VII, Art. 91"},
    {"domanda": "Chi è il Primo Conduttore nei Rally?", "risposta": "Il designato sulla scheda che effettua la partenza.", "riferimento": "RSN Cap. VII, Art. 92"},
    {"domanda": "Presenza fisica concorrente in gara?", "risposta": "Non obbligatoria, può delegare un rappresentante.", "riferimento": "RSN Cap. VII, Art. 93"},
    {"domanda": "Bandiera gialla: dovere conduttore?", "risposta": "Rallentare, no sorpasso, pronti a fermarsi.", "riferimento": "RSN Cap. VII, Art. 94"},
    {"domanda": "Alcool in gara: limite?", "risposta": "Assoluto divieto (0,00 g/l).", "riferimento": "RSN Cap. VII, Art. 95"},
    {"domanda": "Conduttore sospeso può fare verifiche?", "risposta": "No, è inibito da ogni attività sportiva.", "riferimento": "RSN Cap. VII, Art. 96"},
    {"domanda": "Perdita patente civile: effetti?", "risposta": "Licenza valida solo per circuiti, non per rally.", "riferimento": "RSN Cap. VII, Art. 97"},
    {"domanda": "Chi assegna i numeri di gara?", "risposta": "L'Organizzatore.", "riferimento": "RSN Cap. VII, Art. 98"},
    {"domanda": "Licenza temporanea: validità?", "risposta": "Solo per una singola manifestazione.", "riferimento": "RSN Cap. VII, Art. 99"},
    {"domanda": "Iscrizione a nome azienda: che licenza serve?", "risposta": "Concorrente Persona Giuridica.", "riferimento": "RSN Cap. VII, Art. 80.2"},

    # --- VETTURE ---
    {"domanda": "Cos'è l'omologazione di una vettura?", "risposta": "Certificazione FIA/ACI di conformità e produzione in serie.", "riferimento": "RSN Cap. X, Art. 110"},
    {"domanda": "Documento fondamentale vettura?", "risposta": "Fiche d'omologazione o Passaporto Tecnico.", "riferimento": "RSN Cap. X, Art. 111"},
    {"domanda": "Responsabile conformità tecnica in gara?", "risposta": "Il Concorrente.", "riferimento": "RSN Cap. X, Art. 112"},
    {"domanda": "Gruppi Rally nazionali comuni?", "risposta": "Rally2, Rally3, Rally4, Rally5, N, A, Storiche.", "riferimento": "RSN Cap. X, Art. 113"},
    {"domanda": "Compito CT verifiche ante-gara?", "risposta": "Verifica fiche e dispositivi sicurezza.", "riferimento": "RSN Cap. X, Art. 114"},
    {"domanda": "Pezzi non originali Gruppo N?", "risposta": "Solo se autorizzati da fiche o Allegato J Art. 254.", "riferimento": "RSN Cap. X, Art. 115"},
    {"domanda": "Non conformità tecnica finale?", "risposta": "Rapporto ai Commissari per eventuale esclusione.", "riferimento": "RSN Cap. X, Art. 116"},
    {"domanda": "Funzione Passaporto Tecnico Digitale (PTD)?", "risposta": "Tracciabilità partecipazioni e incidenti.", "riferimento": "RSN Cap. X, Art. 117"},
    {"domanda": "Parabrezza scheggiato ammesso?", "risposta": "Solo se fuori campo visivo e non strutturale.", "riferimento": "RSN Cap. X, Art. 118"},
    {"domanda": "Marcatura componenti: perché?", "risposta": "Evitare sostituzioni (motore, turbo, ecc.).", "riferimento": "RSN Cap. X, Art. 119"},
    {"domanda": "Una vettura, due classi?", "risposta": "No, l'iscrizione è univoca.", "riferimento": "RSN Cap. X, Art. 120"},
    {"domanda": "Cosa definisce la Classe?", "risposta": "Cilindrata, peso o preparazione tecnica.", "riferimento": "RSN Cap. X, Art. 121"},
    {"domanda": "Fiche scaduta: dove corre la vettura?", "risposta": "Gruppo Speciale o Storiche.", "riferimento": "RSN Cap. X, Art. 122"},
    {"domanda": "Scadenza cinture FIA?", "risposta": "5 anni dalla produzione (indicata su etichetta).", "riferimento": "RSN Cap. X, Art. 123"},
    {"domanda": "Sedili: devono essere uguali?", "risposta": "No, ma entrambi omologati e validi.", "riferimento": "RSN Cap. X, Art. 124"},
    {"domanda": "Sistema estinzione automatico: obbligatorio?", "risposta": "Sì, per quasi tutte le categorie moderne.", "riferimento": "RSN Cap. X, Art. 125"},
    {"domanda": "Cosa sono le Varianti (VO, VK)?", "risposta": "Estensioni dell'omologazione originale.", "riferimento": "RSN Cap. X, Art. 126"},
    {"domanda": "Carburante pompa commerciale?", "risposta": "Ammesso se conforme ad Art. 252 Allegato J.", "riferimento": "RSN Cap. X, Art. 127"},
    {"domanda": "Rumore massimo: come si misura?", "risposta": "A 0,5m e 45° (valore da Allegato J).", "riferimento": "RSN Cap. X, Art. 128"},
    {"domanda": "Chi ordina la rimozione sigilli?", "risposta": "I Commissari Sportivi.", "riferimento": "RSN Cap. X, Art. 129"},

    # --- SVOLGIMENTO GARE ---
    {"domanda": "Responsabile operativo sicurezza percorso?", "risposta": "Il Direttore di Gara.", "riferimento": "RSN Cap. XII, Art. 140"},
    {"domanda": "Compito Commissari Sportivi in gara?", "risposta": "Assicurare rispetto regole e ratificare classifiche.", "riferimento": "RSN Cap. XII, Art. 141"},
    {"domanda": "Inizio ufficiale gara?", "risposta": "Con verifiche sportive/tecniche.", "riferimento": "RSN Cap. XII, Art. 142"},
    {"domanda": "Cos'è il Briefing?", "risposta": "Riunione su sicurezza e particolarità percorso.", "riferimento": "RSN Cap. XII, Art. 143"},
    {"domanda": "Penalità ritardo CO (Rally)?", "risposta": "10 secondi per ogni minuto.", "riferimento": "RSN Cap. XII, Art. 144"},
    {"domanda": "Penalità anticipo CO?", "risposta": "Spesso 1 minuto per ogni minuto.", "riferimento": "RSN Cap. XII, Art. 145"},
    {"domanda": "Funzione Parco Chiuso?", "risposta": "Impedire interventi tecnici non autorizzati.", "riferimento": "RSN Cap. XII, Art. 146"},
    {"domanda": "Riparazioni in Parco Chiuso?", "risposta": "No, salvo casi eccezionali vigilati CT.", "riferimento": "RSN Cap. XII, Art. 147"},
    {"domanda": "Chi sospende una Prova Speciale?", "risposta": "Il Direttore di Gara.", "riferimento": "RSN Cap. XII, Art. 148"},
    {"domanda": "Cos'è il Tempo Imposto?", "risposta": "Tempo assegnato a chi non termina prova per cause esterne.", "riferimento": "RSN Cap. XII, Art. 149"},
    {"domanda": "Fine prova speciale: segnale?", "risposta": "Pannello scacchiera su fondo rosso.", "riferimento": "RSN Cap. XII, Art. 150"},
    {"domanda": "Bandiera rossa in prova speciale?", "risposta": "Rallentare drasticamente, passo d'uomo o fermarsi.", "riferimento": "RSN Cap. XII, Art. 151"},
    {"domanda": "Distanza minima partenze?", "risposta": "1 min (Rally), 30s (Slalom) tipicamente.", "riferimento": "RSN Cap. XII, Art. 152"},
    {"domanda": "Chi redige classifiche provvisorie?", "risposta": "Ufficio Cronometristi / Direttore Gara.", "riferimento": "RSN Cap. XII, Art. 153"},
    {"domanda": "Quando la classifica è definitiva?", "risposta": "Dopo 30 min dalla pubblicazione provvisoria.", "riferimento": "RSN Cap. XII, Art. 154"},
    {"domanda": "Aiuto esterno fuori assistenza?", "risposta": "Vietato, pena esclusione.", "riferimento": "RSN Cap. XII, Art. 155"},
    {"domanda": "Cos'è la Zona di Controllo?", "risposta": "Area tra segnale giallo (inizio) e beige (fine).", "riferimento": "RSN Cap. XII, Art. 156"},
    {"domanda": "Casco non allacciato in prova?", "risposta": "Esclusione per sicurezza.", "riferimento": "RSN Cap. XII, Art. 157"},
    {"domanda": "Chi può toccare la vettura ai controlli?", "risposta": "Commissari Tecnici / addetti sigilli.", "riferimento": "RSN Cap. XII, Art. 158"},
    {"domanda": "Funzione Vettura Scopa?", "risposta": "Chiude la gara e ripristina traffico.", "riferimento": "RSN Cap. XII, Art. 159"},

    # --- SANZIONI ---
    {"domanda": "Sanzioni in ordine di gravità?", "risposta": "Ammonizione, Ammenda, Penalità, Sospensione, Radiazione.", "riferimento": "RSN Cap. XVI, Art. 180"},
    {"domanda": "Chi infligge l'ammonizione?", "risposta": "Commissari Sportivi o Giudice Unico.", "riferimento": "RSN Cap. XVI, Art. 181"},
    {"domanda": "Sospensione licenza: cos'è?", "risposta": "Inibizione temporanea da ogni attività sportiva.", "riferimento": "RSN Cap. XVI, Art. 182"},
    {"domanda": "Radiazione: cos'è?", "risposta": "Esclusione definitiva dall'ordinamento sportivo.", "riferimento": "RSN Cap. XVI, Art. 183"},
    {"domanda": "Ammenda non pagata: conseguenza?", "risposta": "Sospensione automatica della licenza.", "riferimento": "RSN Cap. XVI, Art. 184"},
    {"domanda": "Definizione frode sportiva?", "risposta": "Atti diretti ad alterare artificiosamente il risultato.", "riferimento": "RSN Cap. XVI, Art. 185"},
    {"domanda": "Le sanzioni sono pubbliche?", "risposta": "Sì, ACI può pubblicarle su organi ufficiali.", "riferimento": "RSN Cap. XVI, Art. 186"},
    {"domanda": "Prescrizione infrazione disciplinare?", "risposta": "2 anni dalla commissione del fatto.", "riferimento": "RSN Cap. XVI, Art. 187"},
    {"domanda": "Chi risponde dei danni civili in gara?", "risposta": "Conduttore e Concorrente in solido.", "riferimento": "RSN Cap. XVI, Art. 188"},
    {"domanda": "Sanzioni cumulabili?", "risposta": "Sì (es. Esclusione + Ammenda).", "riferimento": "RSN Cap. XVI, Art. 189"},
    {"domanda": "Comportamento antisportivo?", "risposta": "Contrario a lealtà, probità e dignità dello sport.", "riferimento": "RSN Cap. XVI, Art. 190"},
    {"domanda": "Responsabilità concorrente per dipendenti?", "risposta": "Oggettiva e illimitata in ambito sportivo.", "riferimento": "RSN Cap. XVI, Art. 191"},
    {"domanda": "Ufficiale di Gara può essere sanzionato?", "risposta": "Sì, se viola doveri d'ufficio o imparzialità.", "riferimento": "RSN Cap. XVI, Art. 192"},
    {"domanda": "Decisioni Commissari: esecutività?", "risposta": "Immediatamente esecutive.", "riferimento": "RSN Cap. XVI, Art. 193"},
    {"domanda": "Destinazione fondi ammende?", "risposta": "Sicurezza e promozione sportiva ACI.", "riferimento": "RSN Cap. XVI, Art. 194"},
    {"domanda": "Cos'è la diffida?", "risposta": "Richiamo formale a non reiterare irregolarità.", "riferimento": "RSN Cap. XVI, Art. 195"},
    {"domanda": "Sanzioni per post sui social?", "risposta": "Sì, se lesivi di dignità e reputazione sportiva.", "riferimento": "RSN Cap. XVI, Art. 196"},
    {"domanda": "Effetto recidiva?", "risposta": "Aggravamento della sanzione.", "riferimento": "RSN Cap. XVI, Art. 197"},
    {"domanda": "Ratifica radiazione?", "risposta": "Organi di Giustizia 2° grado o Giunta Sportiva.", "riferimento": "RSN Cap. XVI, Art. 198"},
    {"domanda": "Sanzioni CdS in Rally: chi decide?", "risposta": "Il Collegio dei Commissari Sportivi.", "riferimento": "RSN Cap. XVI, Art. 199"},

    # --- RECLAMI E APPELLI ---
    {"domanda": "Chi può presentare reclamo?", "risposta": "Solo il Concorrente.", "riferimento": "RSN Cap. XVII, Art. 210"},
    {"domanda": "Destinatario reclamo prima istanza?", "risposta": "Collegio dei Commissari Sportivi.", "riferimento": "RSN Cap. XVII, Art. 211"},
    {"domanda": "Termine reclamo verifiche ante-gara?", "risposta": "Immediatamente al termine delle stesse.", "riferimento": "RSN Cap. XVII, Art. 212"},
    {"domanda": "Termine reclamo classifiche?", "risposta": "30 minuti dalla pubblicazione.", "riferimento": "RSN Cap. XVII, Art. 213"},
    {"domanda": "Reclamo richiede deposito?", "risposta": "Sì, tassa di reclamo pena inammissibilità.", "riferimento": "RSN Cap. XVII, Art. 214"},
    {"domanda": "Restituzione tassa reclamo?", "risposta": "Solo se il reclamo viene accolto.", "riferimento": "RSN Cap. XVII, Art. 215"},
    {"domanda": "Reclamo collettivo ammesso?", "risposta": "No, deve essere individuale.", "riferimento": "RSN Cap. XVII, Art. 216"},
    {"domanda": "Cos'è il reclamo tecnico?", "risposta": "Richiesta verifica conformità con smontaggi.", "riferimento": "RSN Cap. XVII, Art. 217"},
    {"domanda": "Spese smontaggio reclamo tecnico?", "risposta": "A carico del soccombente.", "riferimento": "RSN Cap. XVII, Art. 218"},
    {"domanda": "Appello contro Commissari Sportivi?", "risposta": "Presso Tribunale Nazionale d'Appello ACI.", "riferimento": "RSN Cap. XVII, Art. 219"},
    {"domanda": "Termine annuncio appello?", "risposta": "1 ora dalla notifica decisione.", "riferimento": "RSN Cap. XVII, Art. 220"},
    {"domanda": "Appello ha effetto sospensivo sempre?", "risposta": "No, mai per sicurezza o esclusione tecnica gara.", "riferimento": "RSN Cap. XVII, Art. 221"},
    {"domanda": "Chi testimonia per reclamo?", "risposta": "Parti, Ufficiali Gara e testimoni ammessi.", "riferimento": "RSN Cap. XVII, Art. 222"},
    {"domanda": "Direttore Gara può fare reclamo?", "risposta": "No, presenta Rapporti ai Commissari.", "riferimento": "RSN Cap. XVII, Art. 223"},
    {"domanda": "Reclamo oltre i termini?", "risposta": "Inammissibile d'ufficio.", "riferimento": "RSN Cap. XVII, Art. 224"},
    {"domanda": "Rinuncia al reclamo?", "risposta": "Possibile, ma tassa può essere trattenuta.", "riferimento": "RSN Cap. XVII, Art. 225"},
    {"domanda": "Classifica sub-judice?", "risposta": "Quando pende una decisione su un reclamo.", "riferimento": "RSN Cap. XVII, Art. 226"},
    {"domanda": "Forma del reclamo?", "risposta": "Scritta, motivata e firmata.", "riferimento": "RSN Cap. XVII, Art. 227"},
    {"domanda": "Procuratore Federale può appellare?", "risposta": "Sì, contro decisioni contrarie ai regolamenti.", "riferimento": "RSN Cap. XVII, Art. 228"},
    {"domanda": "Tassa appello?", "risposta": "Molto superiore alla tassa reclamo.", "riferimento": "RSN Cap. XVII, Art. 229"},

    # --- SANITÀ E ANTI-DOPING ---
    {"domanda": "Obbligo conduttore anti-doping?", "risposta": "Sottoporsi ogni volta che designato.", "riferimento": "RSN Cap. XVIII, Art. 230"},
    {"domanda": "Autorità anti-doping Italia?", "risposta": "NADO Italia / Ministero Salute.", "riferimento": "RSN Cap. XVIII, Art. 231"},
    {"domanda": "Rifiuto test anti-doping?", "risposta": "Equivale a positività accertata.", "riferimento": "RSN Cap. XVIII, Art. 232"},
    {"domanda": "Farmaci terapeutici: cosa serve?", "risposta": "TUE (Therapeutic Use Exemption) approvato.", "riferimento": "RSN Cap. XVIII, Art. 233"},
    {"domanda": "Responsabile allestimento sanitario?", "risposta": "L'Organizzatore via Capo Medico.", "riferimento": "RSN Cap. XIX, Art. 240"},
    {"domanda": "Cos'è il Piano Sanitario?", "risposta": "Documento approvato ACI/ASL per la gara.", "riferimento": "RSN Cap. XIX, Art. 241"},
    {"domanda": "Centro Medico obbligatorio?", "risposta": "Sì, con rianimazione e stabilità traumi.", "riferimento": "RSN Cap. XIX, Art. 242"},
    {"domanda": "Ambulanze in Rally: numero?", "risposta": "In base a lunghezza e numero prove (da RDS).", "riferimento": "RSN Cap. XIX, Art. 243"},
    {"domanda": "Medico può fermare pilota?", "risposta": "Sì, per motivi di sicurezza psicofisica.", "riferimento": "RSN Cap. XIX, Art. 244"},
    {"domanda": "Trasporto ospedale: chi decide?", "risposta": "Il Medico di Gara.", "riferimento": "RSN Cap. XIX, Art. 245"},
    {"domanda": "Scheda Medica conduttore?", "risposta": "Riporta dati vitali e gruppo sanguigno.", "riferimento": "RSN Cap. XIX, Art. 246"},
    {"domanda": "Alcooltest ammesso?", "risposta": "Sì, in ogni momento della gara.", "riferimento": "RSN Cap. XIX, Art. 247"},
    {"domanda": "Limite alcolemia gara?", "risposta": "0,00 g/l.", "riferimento": "RSN Cap. XIX, Art. 248"},
    {"domanda": "Meccanici soggetti anti-doping?", "risposta": "Normalmente no, ma soggetti a norme sicurezza.", "riferimento": "RSN Cap. XVIII, Art. 235"},
    {"domanda": "Positivo alcooltest ante-gara?", "risposta": "Non ammesso alla partenza.", "riferimento": "RSN Cap. XIX, Art. 249"},
    {"domanda": "Dove trovo sostanze vietate?", "risposta": "Sito WADA o NADO Italia.", "riferimento": "RSN Cap. XVIII, Art. 236"},
    {"domanda": "Perdita coscienza in incidente?", "risposta": "Richiede annullamento idoneità temporanea.", "riferimento": "RSN Cap. XIX, Art. 250"},
    {"domanda": "Bandiera rossa per ambulanza?", "risposta": "Sì, esposta in tutte le postazioni fisse.", "riferimento": "RSN Cap. XIX, Art. 251"},
    {"domanda": "Capo Medico al briefing?", "risposta": "Raccomandato per procedure soccorso.", "riferimento": "RSN Cap. XIX, Art. 252"},
    {"domanda": "Soccorso in prova: chi comanda?", "risposta": "Il Capo Medico coordinato con DG.", "riferimento": "RSN Cap. XIX, Art. 253"},

    # --- DETTAGLI AGGIUNTIVI ---
    {"domanda": "Definizione ASN?", "risposta": "Autorità Sportiva Nazionale (ACI per l'Italia).", "riferimento": "RSN Cap. I, Glossario"},
    {"domanda": "Cos'è un RDS?", "risposta": "Regolamento di Settore (es. RDS Rally).", "riferimento": "RSN Cap. II, Art. 26.2"},
    {"domanda": "Validità collaudo percorso?", "risposta": "Definito dal verbale di collaudo tecnico.", "riferimento": "RSN Cap. IV, Art. 70"},
    {"domanda": "Licenza Scuderia: cosa permette?", "risposta": "Iscrivere concorrenti sotto un nome collettivo.", "riferimento": "RSN Cap. VII, Art. 100"},
    {"domanda": "Passaporto Tecnico Nazionale?", "risposta": "Obbligatorio per vetture non FIA.", "riferimento": "RSN Cap. X, Art. 130"},
    {"domanda": "Direttore Gara aggiunto?", "risposta": "Coadiuva il DG nelle funzioni operative.", "riferimento": "RSN Cap. XII, Art. 160"},
    {"domanda": "Ammenda massima prevista?", "risposta": "Definita annualmente nell'Appendice 9 al RSN.", "riferimento": "RSN Cap. XVI, Art. 200"},
    {"domanda": "Reclamo contro decisione DG?", "risposta": "Va fatto ai Commissari Sportivi.", "riferimento": "RSN Cap. XVII, Art. 230"},
    {"domanda": "Controllo medico post-incidente?", "risposta": "Obbligatorio per riprendere la gara.", "riferimento": "RSN Cap. XIX, Art. 254"},
    {"domanda": "Doping: chi gestisce il procedimento?", "risposta": "Procura Nazionale Anti-doping.", "riferimento": "RSN Cap. XVIII, Art. 237"},
    {"domanda": "Responsabilità civile concorrente?", "risposta": "Coperta obbligatoriamente da assicurazione gara.", "riferimento": "RSN Cap. VII, Art. 101"},
    {"domanda": "Estensioni d'omologazione (VO)?", "risposta": "Varianti Opzionali fornite dal costruttore.", "riferimento": "RSN Cap. X, Art. 131"},
    {"domanda": "Tabella Tempi e Distanze?", "risposta": "Documento che definisce il percorso cronometrato.", "riferimento": "RSN Cap. XII, Art. 161"},
    {"domanda": "Potere sportivo delegato?", "risposta": "Dalla FIA all'ACI per il territorio italiano.", "riferimento": "RSN Cap. I, Art. 8.2"},
    {"domanda": "Chi presiede il TNA?", "risposta": "Giuristi nominati dall'ACI.", "riferimento": "RSN Cap. XVII, Art. 231"},
    {"domanda": "Gara in notturna: requisiti?", "risposta": "Specifiche dotazioni di illuminazione e sicurezza.", "riferimento": "RSN Cap. IV, Art. 71"},
    {"domanda": "Licenza preparatore: a cosa serve?", "risposta": "Interventi tecnici certificati sulle vetture.", "riferimento": "RSN Cap. VII, Art. 102"},
    {"domanda": "Diametro flangia turbo?", "risposta": "Specificato dalla fiche d'omologazione del gruppo.", "riferimento": "RSN Cap. X, Art. 132"},
    {"domanda": "Assistenza remota vietata?", "risposta": "Sì, nei rally moderni è proibita.", "riferimento": "RSN Cap. XII, Art. 162"},
    {"domanda": "Chi sanziona il Direttore di Gara?", "risposta": "La Giunta Sportiva o il Collegio Commissari (in gara).", "riferimento": "RSN Cap. XVI, Art. 201"}
]

# COMBINA TUTTI I BLOCCHI IN UN UNICO DATABASE
domande_db = domande_db_251 + domande_db_252 + domande_db_253 + domande_253_8_2016 + domande_db_254 + domande_db_255 + domande_db_260 + domande_db_260d + domande_db_261 + domande_db_262 + domande_db_app5 + domande_app4 + domande_app6 + domande_app7 + domande_rsn_2026

# Un dizionario comodo per il selettore nell'app
mappa_categorie = {
    "TUTTE LE DOMANDE": domande_db,
    "RSN 2026": domande_rsn_2026,
    "Art. 251 - Definizioni": domande_db_251,
    "Art. 252 - Allestimenti": domande_db_252,
    "Art. 253 - Sicurezza": domande_db_253,
    "Art. 254 - Gruppo N": domande_db_254,
    "Art. 255 - Gruppo A": domande_db_255,
    "Art. 260 - Gruppo R": domande_db_260,
    "Art. 260D - Gruppo R3T": domande_db_260d,
    "Art. 261 - Gruppo R4": domande_db_261,
    "Art. 262 - Gruppo RGT": domande_db_262,
    "Appendice 4": domande_app4,
    "Appendice 5": domande_db_app5,
    "Appendice 6": domande_app6,
    "Appendice 7": domande_app7
}