from app.db.question_bank import QuestionBank
from app.models.game_models import Difficulty

INITIAL_QUESTIONS = [
    # =========================================================================
    # EASY (20)
    # =========================================================================

    # Attributi di Qualità e Requisiti Non Funzionali (5)
    (
        "Nell'ambito degli attributi di qualità del software, cosa misura principalmente la modificabilità?",
        [
            "La velocità di risposta sotto carico massimo",
            "La facilità e il costo con cui è possibile apportare cambiamenti al sistema",
            "La capacità di recuperare automaticamente da un guasto hardware",
            "La resistenza agli accessi non autorizzati",
        ],
        1,
        Difficulty.EASY,
        "Attributi di Qualità",
        "La modificabilità valuta quanto rapidamente e in modo sicuro il sistema accoglie modifiche evolutive o correttive.",
    ),
    (
        "Quale formula esprime comunemente la disponibilità (availability) in stato stazionario di un sistema?",
        [
            "MTBF / (MTBF + MTTR)",
            "MTTR / (MTBF + MTTR)",
            "MTBF × MTTR",
            "MTBF - MTTR",
        ],
        0,
        Difficulty.EASY,
        "Attributi di Qualità",
        "La disponibilità indica la frazione di tempo in cui il sistema è operativo rispetto alla somma di tempo medio tra guasti (MTBF) e tempo medio di ripristino (MTTR).",
    ),
    (
        "Quale dei seguenti è un esempio di requisito non funzionale?",
        [
            "L'utente può reimpostare la password tramite email",
            "Il sistema calcola il totale dell'ordine applicando l'IVA",
            "Il tempo di risposta medio delle API deve restare inferiore a 200 ms",
            "L'amministratore può eliminare un account inattivo",
        ],
        2,
        Difficulty.EASY,
        "Attributi di Qualità",
        "I requisiti non funzionali definiscono vincoli e qualità del servizio (come prestazioni, sicurezza o disponibilità) anziché singole funzionalità.",
    ),
    (
        "Che cosa si intende per latenza in un sistema software?",
        [
            "Il numero massimo di utenti registrati nel database",
            "La quantità di spazio su disco occupata dai log",
            "La percentuale di codice coperta dai test",
            "Il tempo che intercorre tra l'arrivo di una richiesta e la produzione della risposta",
        ],
        3,
        Difficulty.EASY,
        "Attributi di Qualità",
        "La latenza misura il ritardo temporale di elaborazione di una richiesta; si distingue dal throughput, che conta quante richieste vengono servite nell'unità di tempo.",
    ),
    (
        "Cosa significa scalare un sistema in modo orizzontale (scale out)?",
        [
            "Aumentare la RAM e la CPU dello stesso server",
            "Aggiungere più nodi o istanze del servizio distribuendo il carico",
            "Ridurre il numero di tabelle nel database relazionale",
            "Sostituire un linguaggio interpretato con uno compilato",
        ],
        1,
        Difficulty.EASY,
        "Attributi di Qualità",
        "Lo scaling orizzontale distribuisce il carico su più macchine o repliche, mentre lo scaling verticale potenzia una singola macchina.",
    ),

    # Design Pattern GoF (5)
    (
        "Quale pattern creazionale GoF garantisce che una classe abbia una sola istanza e fornisce un punto di accesso globale a essa?",
        ["Factory Method", "Builder", "Singleton", "Prototype"],
        2,
        Difficulty.EASY,
        "Design Pattern GoF",
        "Singleton limita l'istanziazione della classe a un unico oggetto condiviso accessibile da un metodo statico o di classe.",
    ),
    (
        "Quale pattern strutturale GoF permette di aggiungere nuove responsabilità a un oggetto in modo dinamico senza creare sottoclassi?",
        ["Decorator", "Adapter", "Flyweight", "Bridge"],
        0,
        Difficulty.EASY,
        "Design Pattern GoF",
        "Decorator avvolge un oggetto mantenendone la stessa interfaccia per estenderne il comportamento a runtime.",
    ),
    (
        "Quale pattern comportamentale GoF incapsula una famiglia di algoritmi rendendoli intercambiabili a runtime?",
        ["Observer", "Command", "Template Method", "Strategy"],
        3,
        Difficulty.EASY,
        "Design Pattern GoF",
        "Strategy disaccoppia la logica algoritmica dal client, consentendo di cambiare strategia senza modificare il chiamante.",
    ),
    (
        "Quale pattern comportamentale definisce una dipendenza uno-a-molti affinché gli oggetti registrati siano notificati automaticamente quando cambia lo stato del soggetto?",
        ["Mediator", "Observer", "Visitor", "Iterator"],
        1,
        Difficulty.EASY,
        "Design Pattern GoF",
        "Observer permette al Subject di inviare notifiche agli osservatori registrati senza dipendere dai loro dettagli interni.",
    ),
    (
        "A quale categoria GoF appartiene il pattern Factory Method?",
        ["Strutturale", "Comportamentale", "Creazionale", "Architetturale"],
        2,
        Difficulty.EASY,
        "Design Pattern GoF",
        "Factory Method fa parte dei pattern creazionali perché delega l'istanziazione degli oggetti a sottoclassi o metodi dedicati.",
    ),

    # Stili Architetturali (4)
    (
        "Quale stile architetturale organizza il sistema in livelli orizzontali in cui ciascun livello fornisce servizi a quello superiore?",
        [
            "Architettura a strati (Layered)",
            "Pipe-and-Filter",
            "Blackboard",
            "Publish-Subscribe",
        ],
        0,
        Difficulty.EASY,
        "Stili Architetturali",
        "L'architettura a strati separa responsabilità come Presentazione, Logica di Dominio e Persistenza in livelli gerarchici.",
    ),
    (
        "In quale stile architetturale i dati attraversano in sequenza componenti indipendenti di trasformazione collegati da canali di flusso?",
        ["Client-Server", "Pipe-and-Filter", "Microkernel", "Repository"],
        1,
        Difficulty.EASY,
        "Stili Architetturali",
        "In Pipe-and-Filter ogni filtro trasforma l'input e lo passa al filtro successivo tramite una pipe, favorendo riutilizzo e parallelismo.",
    ),
    (
        "Qual è il principale vantaggio dello stile architetturale orientato agli eventi (Event-Driven)?",
        [
            "Elimina completamente la necessità di database",
            "Impedisce qualsiasi errore di rete",
            "Garantisce sempre esecuzione sincrona e deterministica",
            "Favorisce il basso accoppiamento tra produttori e consumatori di eventi",
        ],
        3,
        Difficulty.EASY,
        "Stili Architetturali",
        "I produttori pubblicano eventi senza dover conoscere chi li consumerà, rendendo più semplice estendere il sistema con nuovi ascoltatori.",
    ),
    (
        "Nel pattern architetturale MVC (Model-View-Controller), qual è il ruolo del Model?",
        [
            "Renderizzare la grafica HTML sul browser",
            "Gestire i dati, la logica di dominio e lo stato dell'applicazione",
            "Instradare esclusivamente i pacchetti TCP sulla rete",
            "Scrivere i file di configurazione Docker",
        ],
        1,
        Difficulty.EASY,
        "Stili Architetturali",
        "Il Model incapsula lo stato e le regole del dominio, mentre View si occupa della presentazione e Controller gestisce l'input dell'utente.",
    ),

    # Testing del Software (3)
    (
        "Quale livello di testing verifica singole funzioni, metodi o classi in isolamento?",
        [
            "Testing di sistema",
            "Testing di accettazione",
            "Unit testing",
            "Testing di regressione",
        ],
        2,
        Difficulty.EASY,
        "Testing del Software",
        "Lo unit testing valida indipendentemente le unità più piccole del software, spesso sostituendo le dipendenze con mock o stub.",
    ),
    (
        "Qual è lo scopo principale del testing di regressione?",
        [
            "Verificare che le nuove modifiche non abbiano introdotto difetti in funzionalità già esistenti",
            "Misurare le prestazioni massime in produzione",
            "Sostituire completamente la revisione del codice",
            "Generare automaticamente la documentazione UML",
        ],
        0,
        Difficulty.EASY,
        "Testing del Software",
        "Rieseguire i test dopo ogni modifica riduce il rischio di rompere comportamenti precedentemente funzionanti.",
    ),
    (
        "Su cosa si basa il testing black-box (a scatola nera)?",
        [
            "Sulla conoscenza dettagliata di cicli e condizioni interne al codice",
            "Sul numero di righe di commento presenti nei file sorgente",
            "Sull'analisi del grafo di controllo di flusso (CFG)",
            "Sulle specifiche esterne di input e output, senza ispezionare il codice interno",
        ],
        3,
        Difficulty.EASY,
        "Testing del Software",
        "Nel testing black-box i casi di prova vengono derivati dai requisiti e dai contratti d'interfaccia, ignorando l'implementazione interna.",
    ),

    # Metodi Formali e Sistemi Adattivi (3)
    (
        "Nei sistemi software auto-adattivi, quali sono le quattro fasi del ciclo di controllo MAPE-K?",
        [
            "Monitor, Analyze, Plan, Execute su una Knowledge condivisa",
            "Measure, Alert, Patch, Evaluate su un Kernel",
            "Mock, Assert, Profile, Export su una Kanban",
            "Manage, Allocate, Provision, Encrypt su delle Keys",
        ],
        0,
        Difficulty.EASY,
        "Sistemi Adattivi e Metodi Formali",
        "MAPE-K coordina monitoraggio, analisi, pianificazione ed esecuzione condividendo uno stato centrale di conoscenza (Knowledge).",
    ),
    (
        "Nella verifica formale, che cosa afferma una proprietà di safety?",
        [
            "Che prima o poi accadrà sempre qualcosa di desiderabile",
            "Che nulla di indesiderato deve mai accadere durante l'esecuzione",
            "Che il codice utilizza poca memoria RAM",
            "Che ogni modulo ha al massimo cento righe",
        ],
        1,
        Difficulty.EASY,
        "Sistemi Adattivi e Metodi Formali",
        "Le proprietà di safety escludono stati proibiti lungo ogni possibile esecuzione (es. mutua esclusione).",
    ),
    (
        "In un sistema concorrente, quando si verifica una condizione di deadlock?",
        [
            "Quando la CPU raggiunge il 100% di utilizzo per un secondo",
            "Quando un test unitario impiega troppo tempo",
            "Quando due o più processi restano bloccati attendendo risorse detenute l'uno dall'altro",
            "Quando il database supera la dimensione di un gigabyte",
        ],
        2,
        Difficulty.EASY,
        "Sistemi Adattivi e Metodi Formali",
        "Il deadlock crea un'attesa circolare in cui nessuno dei processi coinvolti può progredire autonomamente.",
    ),

    # =========================================================================
    # HARD (20)
    # =========================================================================

    # Attributi di Qualità e Requisiti Non Funzionali (5)
    (
        "In un Quality Attribute Scenario secondo Bass et al., quali sei elementi definiscono un requisito di qualità concreto?",
        [
            "Attore, Caso d'uso, Precondizione, Flusso, Postcondizione, Eccezione",
            "Sorgente dello stimolo, Stimolo, Ambiente, Artefatto, Risposta, Misura della risposta",
            "Componente, Connettore, Porta, Ruolo, Collegamento, Vincolo",
            "Contesto, Problema, Forze, Soluzione, Conseguenze, Pattern correlati",
        ],
        1,
        Difficulty.HARD,
        "Attributi di Qualità",
        "I sei elementi di Bass et al. trasformano obiettivi vaghi (es. 'il sistema è veloce') in requisiti verificabili e misurabili.",
    ),
    (
        "Quale combinazione rappresenta tattiche architetturali tipiche per aumentare la modificabilità?",
        [
            "Replicazione attiva e heartbeat",
            "Autenticazione a più fattori e cifratura",
            "Incapsulamento, aumento della coesione e riduzione dell'accoppiamento",
            "Pianificazione statica e caching aggressivo",
        ],
        2,
        Difficulty.HARD,
        "Attributi di Qualità",
        "Isolare i moduli con alta coesione, interfacce stabili e basso accoppiamento riduce l'effetto a catena delle modifiche.",
    ),
    (
        "Quale compromesso (trade-off) emerge spesso introducendo cifratura end-to-end e controlli di autorizzazione rigorosi su ogni richiesta?",
        [
            "Aumento del tempo di risposta e del consumo computazionale a fronte di maggiore sicurezza",
            "Riduzione automatica della complessità del codice",
            "Eliminazione della latenza di rete",
            "Miglioramento immediato della disponibilità in caso di guasto hardware",
        ],
        0,
        Difficulty.HARD,
        "Attributi di Qualità",
        "Ogni operazione crittografica e verifica di permesso protegge i dati ma aggiunge overhead CPU e latenza sulle richieste.",
    ),
    (
        "Qual è la differenza tra le tattiche di rilevamento guasti Heartbeat e Ping/Echo?",
        [
            "Heartbeat viene usato solo nei database NoSQL, Ping/Echo solo nei frontend",
            "Nel Ping/Echo è il componente monitorato a spegnersi periodicamente",
            "Non esiste alcuna differenza operativa tra le due tattiche",
            "In Heartbeat il componente monitorato invia messaggi periodici al monitor; in Ping/Echo è il monitor a interrogare e attendere risposta",
        ],
        3,
        Difficulty.HARD,
        "Attributi di Qualità",
        "Heartbeat segue un modello push (il servizio segnala che è vivo), mentre Ping/Echo segue un modello pull avviato dal monitor.",
    ),
    (
        "Nel metodo di valutazione architetturale ATAM, che cosa distingue un trade-off point da un sensitivity point?",
        [
            "Un trade-off point influenza contemporaneamente più attributi di qualità, spesso in direzioni opposte",
            "Un trade-off point riguarda solo i costi di licenza software",
            "Un sensitivity point può esistere solo nelle architetture monolitiche",
            "Un trade-off point è sinonimo di bug di compilazione",
        ],
        0,
        Difficulty.HARD,
        "Attributi di Qualità",
        "Un sensitivity point è una decisione critica per un attributo; diventa trade-off point quando impatta più attributi creando un compromesso.",
    ),

    # Design Pattern GoF (5)
    (
        "Qual è la differenza architetturale principale tra i pattern Adapter e Facade?",
        [
            "Adapter semplifica un intero sottosistema; Facade converte una singola interfaccia",
            "Adapter converte un'interfaccia esistente in quella attesa dal client; Facade fornisce un'interfaccia semplificata a un sottosistema complesso",
            "Adapter è comportamentale; Facade è creazionale",
            "Adapter impone ereditarietà multipla; Facade vieta la composizione",
        ],
        1,
        Difficulty.HARD,
        "Design Pattern GoF",
        "Adapter rende compatibili due interfacce diverse; Facade offre un punto d'ingresso unificato e di alto livello sopra più classi.",
    ),
    (
        "Rispetto al pattern Decorator, qual è solitamente l'intento del pattern Proxy?",
        [
            "Aggiungere nuove responsabilità funzionali combinabili liberamente a runtime",
            "Sostituire il database relazionale con file JSON",
            "Controllare l'accesso a un oggetto mantenendone la stessa interfaccia",
            "Creare famiglie di oggetti correlati senza specificarne le classi concrete",
        ],
        2,
        Difficulty.HARD,
        "Design Pattern GoF",
        "Decorator arricchisce il comportamento con strati componibili; Proxy fa da intermediario per gestire accesso, lazy loading o caching.",
    ),
    (
        "In che modo il pattern Template Method differisce dal pattern Strategy?",
        [
            "Template Method usa l'ereditarietà per variare passi di un algoritmo fisso; Strategy usa la composizione per sostituire l'intero algoritmo",
            "Template Method non può contenere metodi astratti",
            "Strategy funziona solo con funzioni ricorsive",
            "Template Method è un pattern creazionale",
        ],
        0,
        Difficulty.HARD,
        "Design Pattern GoF",
        "Template Method fissa lo scheletro nella superclasse lasciando alle sottoclassi alcuni passi; Strategy inietta l'algoritmo tramite oggetto.",
    ),
    (
        "Quando è preferibile usare Abstract Factory rispetto a Factory Method?",
        [
            "Quando serve una sola istanza globale nell'intera applicazione",
            "Quando non esistono sottoclassi nella gerarchia del prodotto",
            "Quando si vuole evitare del tutto l'uso di interfacce",
            "Quando occorre creare famiglie intere di oggetti correlati garantendone la compatibilità",
        ],
        3,
        Difficulty.HARD,
        "Design Pattern GoF",
        "Abstract Factory raggruppa più metodi factory per produrre oggetti coerenti tra loro (ad es. componenti UI dello stesso tema).",
    ),
    (
        "Quale problema risolve il pattern strutturale Composite?",
        [
            "Permette di annullare operazioni eseguite sull'interfaccia utente",
            "Permette di trattare in modo uniforme singoli oggetti foglia e composizioni gerarchiche ad albero",
            "Permette di condividere stato immutabile per ridurre la RAM di milioni di token",
            "Permette di convertire chiamate REST in query SQL",
        ],
        1,
        Difficulty.HARD,
        "Design Pattern GoF",
        "Composite applica la stessa interfaccia a nodi foglia e contenitori, semplificando operazioni ricorsive su strutture parte-tutto.",
    ),

    # Stili Architetturali (4)
    (
        "Perché le architetture a microservizi accettano spesso eventual consistency al posto di transazioni ACID distribuite?",
        [
            "Perché il protocollo HTTP non supporta payload JSON",
            "Perché i database relazionali non funzionano in container",
            "Per preservare autonomia dei servizi e disponibilità in presenza di partizioni di rete",
            "Per eliminare la necessità di scrivere test automatizzati",
        ],
        2,
        Difficulty.HARD,
        "Stili Architetturali",
        "Secondo il teorema CAP e i limiti del two-phase commit, evitare lock distribuiti stretti mantiene i servizi disaccoppiati e disponibili.",
    ),
    (
        "Qual è l'obiettivo centrale dell'architettura esagonale (Ports and Adapters)?",
        [
            "Isolare la logica di dominio da dettagli esterni come UI, database e framework tramite interfacce dedicate",
            "Obbligare il sistema a usare esattamente sei microservizi",
            "Eseguire tutto il codice business dentro trigger SQL",
            "Eliminare qualsiasi astrazione tra controller HTTP e driver JDBC",
        ],
        0,
        Difficulty.HARD,
        "Stili Architetturali",
        "Le porte definiscono i contratti del dominio e gli adapter collegano tecnologie esterne sostituibili, facilitando testabilità e manutenzione.",
    ),
    (
        "In un sistema distribuito, cosa propone il pattern architetturale CQRS?",
        [
            "Unire scrittura e lettura nella stessa stored procedure",
            "Separare il modello dedicato alle operazioni di scrittura (command) da quello ottimizzato per le letture (query)",
            "Usare solo richieste HTTP GET per modificare lo stato",
            "Rimuovere tutti gli indici dal database per velocizzare le select",
        ],
        1,
        Difficulty.HARD,
        "Stili Architetturali",
        "Separare letture e scritture permette di ottimizzare e scalare indipendentemente i due carichi, spesso con viste dedicate per le query.",
    ),
    (
        "A cosa serve il pattern Circuit Breaker in un'architettura a microservizi?",
        [
            "A cifrare i token JWT prima dell'invio",
            "A bilanciare il carico di lettura tra repliche SQL identiche",
            "A comprimere le immagini statiche servite dal frontend",
            "A interrompere temporaneamente le chiamate verso un servizio che fallisce spesso per evitare guasti a cascata",
        ],
        3,
        Difficulty.HARD,
        "Stili Architetturali",
        "Quando gli errori superano una soglia, il circuito si apre fallendo rapidamente e concedendo al servizio remoto il tempo di riprendersi.",
    ),

    # Testing del Software (3)
    (
        "Nel testing white-box (Pezzè & Young), quale criterio di copertura sussume strettamente la copertura delle istruzioni (Statement Coverage)?",
        [
            "Copertura dei rami decisionali (Branch Coverage)",
            "Copertura casuale degli input",
            "Copertura delle sole firme delle funzioni",
            "Smoke testing manuale",
        ],
        0,
        Difficulty.HARD,
        "Testing del Software",
        "La Branch Coverage richiede di eseguire sia l'esito vero sia quello falso di ogni decisione, implicando la copertura di tutte le istruzioni raggiungibili.",
    ),
    (
        "Perché la tecnica black-box Boundary Value Analysis si concentra sui valori limite delle classi di equivalenza?",
        [
            "Perché evita di eseguire il programma con input validi",
            "Perché molti difetti di confronto (es. < invece di <=) si concentrano proprio sui confini degli intervalli",
            "Perché sostituisce automaticamente tutti i test di integrazione",
            "Perché verifica solo la sintassi dei file JSON",
        ],
        1,
        Difficulty.HARD,
        "Testing del Software",
        "Gli errori off-by-one si verificano tipicamente appena sotto, esattamente sopra o al bordo degli intervalli ammessi.",
    ),
    (
        "Come valuta la qualità di una suite di test il mutation testing?",
        [
            "Contando quanti sviluppatori hanno contribuito al repository",
            "Misurando il tempo medio di avvio della pipeline CI",
            "Introducendo piccoli difetti artificiali (mutanti) nel codice e verificando se i test li individuano",
            "Riducendo il numero di assert per velocizzare l'esecuzione",
        ],
        2,
        Difficulty.HARD,
        "Testing del Software",
        "Se i test falliscono quando viene introdotto un mutante, il mutante è 'ucciso'; troppi mutanti sopravvissuti indicano asserzioni deboli.",
    ),

    # Metodi Formali e Sistemi Adattivi (3)
    (
        "Nella verifica formale dei sistemi concorrenti, cosa esegue il Model Checking?",
        [
            "Lancia test casuali direttamente sui server di produzione",
            "Calcola la complessità ciclomatica dei soli file di configurazione",
            "Converte i diagrammi delle classi UML in script di deploy",
            "Esplora esaustivamente lo spazio degli stati finiti di un modello per verificare proprietà in logica temporale",
        ],
        3,
        Difficulty.HARD,
        "Sistemi Adattivi e Metodi Formali",
        "Il model checking verifica algoritmicamente se un modello a transizione di stati soddisfa formule di logica temporale (ad es. LTL o CTL).",
    ),
    (
        "Quale esempio descrive correttamente una proprietà di liveness in logica temporale (es. LTL)?",
        [
            "Ogni richiesta ricevuta prima o poi otterrà una risposta",
            "Due processi non entrano mai contemporaneamente nella sezione critica",
            "Il saldo del conto non diventa mai negativo",
            "La coda dei messaggi non supera mai la capacità massima",
        ],
        0,
        Difficulty.HARD,
        "Sistemi Adattivi e Metodi Formali",
        "La liveness garantisce che 'qualcosa di buono prima o poi accadrà', a differenza della safety che vieta il verificarsi di stati errati.",
    ),
    (
        "Nel ciclo MAPE-K di un sistema auto-adattivo, qual è la responsabilità specifica della fase Plan?",
        [
            "Raccogliere metriche grezze dai sensori di sistema",
            "Stabilire se esiste un'anomalia rispetto agli obiettivi di qualità",
            "Selezionare e strutturare la sequenza di azioni di adattamento da applicare al sistema gestito",
            "Inviare direttamente i comandi agli attuatori senza verificare le alternative",
        ],
        2,
        Difficulty.HARD,
        "Sistemi Adattivi e Metodi Formali",
        "Dopo che Analyze ha rilevato uno scostamento, Plan costruisce il piano di adattamento che Execute applicherà poi tramite gli attuatori.",
    ),
]


def seed_default_questions(bank: QuestionBank) -> int:
    """Inserisce le domande base solo se il database è ancora vuoto."""
    if bank.get_question(Difficulty.EASY) is not None or bank.get_question(Difficulty.HARD) is not None:
        return 0
    count = 0
    for text, options, correct_idx, diff, topic, explanation in INITIAL_QUESTIONS:
        bank.add_question(text, options, correct_idx, diff, topic, explanation)
        count += 1
    return count
