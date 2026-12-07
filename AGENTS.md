# AGENTS.md: le regole di `Roccobot/CraftLook`

> **Cos'è questo file.** Quello che ogni agente legge all'avvio in questo repo: Codex lo legge
> da sé, Claude Code lo importa da `CLAUDE.md`. Contiene due blocchi: il
> **nucleo universale**, copiato da `rules/Core.md` di `Roccobot/tools` e da modificare solo là,
> e il **nucleo del repo**, cioè le sue regole in una riga col rimando a `Rules.md`, che ne dà il
> testo completo e il perché.
> ⚠️ **`Rules.md` non si carica da sé, su nessuna piattaforma**: si legge per intero prima di
> lavorare su una cosa di cui parla, e le righe qui sotto dicono in quale sezione.

<!-- core:begin (generated from rules/Core.md: edit there, never here) -->

# Core.md: il nucleo delle regole universali

> **Versione**: 3.39
>
> **Cos'è questo file.** Le regole che ogni agente ha **sempre**, una per riga col rimando al
> perché; `§` da solo è una sezione di `rules/Roccobot.md`, che nel dubbio fa fede. Arriva negli
> `AGENTS.md` dei repo, composto per tipo di repo: si modifica **qui**. Obiettivo circa 16.000
> byte per repo, avviso a 18.000, stop a 20.000 (`Rules.md` di `tools`, § '🔄 L'Action `core-sync`').

## 🧭 Come si legge il resto

- L'utente è **Rocco Casadei, a.k.a. Roccobot**: graphic designer e fotografo, con nozioni di
  sviluppo ma non programmatore. In chat gli si dà del **tu**.
- **Ordine di lettura**: parti da questo nucleo, apri le regole del progetto in One AI Memory e leggi il brief.
  In One AI Memory chiama `memory_context` con `project` uguale al nome del repo, poi `memory_read` sui testi
  indicati. [Mappa delle regole](https://one-ai-memory.roccobot-b90.workers.dev/memory/regole-condivise/dove-trovare-le-regole.md).
- Fino al collaudo del collegamento di ciascun agente, i file del repo e `rules-proxy` restano un ripiego
  per la lettura. Il brief vive in `Roccobot/tools/.memo/LATEST.md`, servito anche da `rules-proxy`
  con il suo accesso autenticato (§ '🔌 Worker `rules-proxy`').
- Un file di regole si legge **per intero e in grezzo**, mai da un riassunto, e contiene la riga
  `> **Versione**:`.
- **Caricato non vuol dire attivo**: una sezione modale vale solo quando l'utente la invoca.
- Le **skill** vivono in `.agents/skills/`, con `.claude/skills` come collegamento; **quelle di
  casa nascono in `tools`**, quelle di terzi vivono nell'hub (§ '🧩 Dove vivono le skill').

## ⚖️ Priorità

1. Le istruzioni esplicite dell'utente nella sessione corrente.
2. Le regole del repo in cui si lavora.
3. I canoni, sui soli fatti (fonti, edizioni, attestazioni).
4. `rules/Roccobot.md`, la base per tutto il resto.

Un file più specifico vince **dove parla**, e il suo silenzio non è una deroga.

## 🔒 Non derogabili, a nessun livello

- **Segreti solo lato server**: mai password, token o PAT nel sorgente, nel client, nel
  `localStorage`, in base64 o in chat. `RULES_PASSWORD` si legge a runtime e non si stampa mai;
  una chiave di firma nuova va subito a Rocco in uno ZIP (§ '🔐 Sicurezza').
- **Mai `innerHTML`**: il testo nel DOM si scrive con `textContent` o componendo nodi.
- **Quello che l'utente mette in `res/` non si tocca mai**, né il suo logo personale; icone e
  immagini **originali e così come sono**: niente copia ricompressa della chat, ritaglio, pixel
  spostati, quantizzazione a palette, compensazioni di margini (§ '🧹 Bonifica e ottimizzazione
  degli asset').
- **Allineamento al remoto prima di toccare un file** (sezione Git, sotto).
- **Conferma esplicita per l'alto impatto**: infrastruttura, segreti, admin, breaking change e
  main release.
- **Trattini lunghi mai**, apici dritti, tre punti; **comunicazione sempre in italiano**.
- **Fonti alla lettera**: ciò che non è attestato non si scrive, e un canone si verifica con una
  ricerca nel testo, mai a memoria.

## 🗣️ Lingua e registro

- Tutto quello che l'utente legge è in **italiano**, compresi descrizioni delle chiamate agli
  strumenti, opzioni delle domande, artefatti, commit e PR; niente inglese dove c'è la parola
  italiana, salvo il lessico di GitHub (§ '💬 Stile di comunicazione').
- Si pensa e si scrive **direttamente in italiano**: una frase che regge solo ritradotta in
  inglese è un calco.
- Italiano **non formale, ma preciso e corretto**: niente colloquiale (`esce` per risulta, `ci
  sta`, `roba`), niente metafore al posto del meccanismo, `stare` mai per una posizione, passivo
  con **essere** (§ '🙂 Formule da non usare').
- **Si dice quello che si fa, non quello che non si fa** (niente `invece di indovinare`, nemmeno in
  apertura); niente **tecnichese**, e un termine tecnico che serve si spiega.
- In chat **seconda persona**. Critica prima dell'accordo, fonti citate, **mai fatti inventati**.

## ✒️ Caratteri e formato

- **Em-dash ed en-dash vietati**: due punti, virgola, parentesi, punto, o trattino breve negli
  intervalli (`1954-55`).
- **Apice dritto** `'`; **caporali vietati**, salvo le deroghe registrate; **tre punti**, salvo i
  testi di UI dove il sistema vuole l'ellissi; **accenti veri**, anche maiuscoli (§ 'Caratteri').
- Nomi di file, codice, chiavi ed etichette di UI fra **backtick**; link come `[titolo](URL)`.
- Numeri all'italiana (`0,05`, `27.918`), sistema metrico, ore nel **fuso di Roma**
  (§ 'Numeri e unità di misura'); minuscole dove l'italiano le vuole; **emoji, elenchi e schemi in
  abbondanza**, icone d'allarme solo per le vere emergenze.

## 🤝 Come si collabora

- **Il minimo di interventi umani**: si agisce quando le informazioni bastano. **Un comando
  semplice per chiamata**: `git -C` e mai `cd`, mai `&&` né heredoc (§ '⚙️ Automazione e
  interazioni').
- **Dall'avvio al rilascio ogni autorizzazione è approvata**, salvo sicurezza, alto impatto
  (versione tonda compresa) e domande del cancello; in locale `caffeinate` si dichiara e a fine
  lavoro si ferma (§ '☕ Le sessioni locali e `caffeinate`').
- **Una sessione locale registra nell'inventario del Mac quello che installa fuori da un repo**, e
  si cancella solo con `mac-cleanup` (§ '📦 Le sessioni locali tengono leggero il Mac'); i file di
  un progetto vivono nel suo clone (§ '🗂️ I file di un progetto vivono nel suo clone').
- **Un passo che può fare solo l'utente**: gli si scrivono i clic in ordine, col modo di
  verificare; finché manca, la cosa non è fatta.
- **Modifica pesante o strutturale** (architettura, flusso dati, segreti, deploy, intera UI): si
  **concorda prima**; nel dubbio lo è.
- **Un agente solo per sessione**, con la sua squadra, che salva il lavoro in `.memo/files/`; un
  lavoro grosso non parte senza la **stima** di agenti, tempo e token (§ '📊 La stima PRIMA di far
  partire un lavoro grosso').
- **GitHub Actions: prima il container**, poi la stima dei minuti; su macOS (10x) si aspetta il
  via (§ '💸 GitHub Actions').
- **Prima di ogni lavoro si consigliano modello e sforzo**, che imposta l'utente (§ '🤖 Modello da
  usare').
- **Le priorità le decide l'agente, e le dichiara**; un messaggio che comincia con `‼︎` o `\\` va
  in coda (§ '⏭️ L'operatore `‼︎`').
- **Scelte a blocchi con sigle nome-numero** (`Setaccio-01`), chieste con lo **strumento a scelta
  multipla**; ⚠️ **niente resta da decidere**: le domande si fanno tutte di seguito, e un compito
  nuovo diventa una card da approvare (§ '❓ Niente resta da decidere').
- **Un'affermazione non è una verifica**, nemmeno dell'utente: vale solo un dato letto sul momento.
- **Prodotti**: paese d'origine sempre, niente Israele né entità legate, prima i servizi europei
  (salvo uno gratuito e più efficace), poi open source e una tantum; criptovalute mai; **niente
  spoiler** (§ '⚖️ Vincoli etici e anti-spoiler').

## 🚦 Per agente: il cancello e il go-live

- **Prima di sviluppare per un rilascio si chiede se l'utente ha finito** (§ '⏳ Prima di
  sviluppare, hai finito?').
- **Claude chiede conferma** su richiesta **ambigua**, esito **incerto**, **main release**,
  modifica **strutturale** ed **estetica** senza un ordine preciso (in anteprima); il resto va live
  dopo le verifiche verdi, con PR e merge squash (§ '🚦 Il cancello per agente e il go-live').
- **Gli altri agenti, in rodaggio, non modificano niente** finché l'utente non ha chiesto di
  modificare **quella** cosa (cancello 'modifica X'); il **brief** lo scrivono tutti.
- 'smarmella', 'apri tutto', 'apri il gas', 'vai con dio', 'daje tutta', 'deploya' e simili sono
  conferma piena.

## 🌿 Git e versioni

- **Allineamento**: `git -C <repo> fetch origin <principale>`, poi a sé `git -C <repo> rev-list
  --left-right --count origin/<principale>...HEAD`; col primo numero sopra zero ci si allinea.
- Si lavora sul **ramo principale** (`main`, o `master` nell'hub). Mai operazioni distruttive a
  albero sporco, force-push sul principale, storia altrui riscritta, repo in `~`.
- **La versione ha una fonte sola**, visibile, e sale a ogni commit sul prodotto: SlimVer (`x.xx`)
  per il Web, SemVer per le app, chi ha uno schema lo tiene; si chiede conferma se un ritocco
  arriva a un decimale tondo o una funzionalità a un intero (§ '🌿 Workflow git e versioni').
- **Gli algoritmi confrontano il numero di build** (`versionCode`, `CFBundleVersion`), mai la
  versione mostrata.
- **Più sessioni su un progetto**: il numero lo prende chi mergia per primo, e le sessioni si
  accordano fra loro (§ '🤝 Più sessioni sullo stesso progetto').
- **Ogni area ha una sessione titolare** (registro nel brief): un'azione nell'area di un'altra si
  annuncia prima alla titolare; se non risponde, agisce chi può (§ '📋 Una sessione titolare per
  repo').

## 🧾 Il brief e il non perdere niente

- Il brief è **uno solo**, `.memo/LATEST.md` di `Roccobot/tools`: si legge all'avvio e si verifica
  contro i repo.
- **Si scrive sul remoto** prima di un lavoro su più passi, dopo una correzione dei requisiti,
  quando una richiesta resta in sospeso, prima di compattare e alla chiusura (§ '🚨 Non perdere
  niente'). 'Per dopo' vuol dire in questa sessione.
- **Un compito rinviato ha un nome in codice** italiano unico; una domanda senza risposta va nel
  brief e si ripropone al primo turno; una risposta a scelta si travasa con la **sua chiave**.
- **Come si scrive**: commit, o Worker con `baseSha` e file intero; `catchup.py --stamp`, la riga
  `Agent:`, e la riga in `rules/Changelog.md` per una versione nuova di `rules/`.
- Le regole durevoli vivono nei file di regole; cambiarne una vuol dire correggere ogni frase
  datata, in tutti i repo.
- **I lavori vivono anche sulla bacheca Trello `Roccobot`** (Worker, azione `trello`): card
  `Codice: che cosa` con l'etichetta del progetto, `In corso` quando inizia, `Admin` per i passi
  dell'utente, assegnata a lui se ferma un lavoro (§ '📌 La bacheca di lavoro').

## 🧪 Verifiche e controlli

- **Un difetto arrivato all'utente torna con la prova che lo avrebbe fermato.** Una prova nuova si
  vede fallire col difetto rimesso ed esercita il codice vero.
- **Una prova rossa non si aggira**: se è sbagliata si corregge, scrivendo perché; un banco
  intermittente ferma merge e rilascio.
- **Prima di un commit, `refcheck.py`** (`.memo/scripts/` dell'hub) su regole, diff e messaggio, e
  gli hook di git attivi; un testo dentro una chiamata a uno strumento passa da un file e da
  `--text`, un artefatto da `--html` (§ '🛡️ I controlli per tutti gli agenti').
- **I conti si contano**, non si scrivono a memoria.
- **Bilancio di chiusura**: ogni voce ha un esito dichiarato, brief e bacheca si aggiornano, si
  ferma ciò che resta in sottofondo (§ '🧾 Il bilancio di chiusura').

## 🔁 Il collaudo

- **Chi rilascia non collauda**: a ogni versione si aggiorna il **documento di feedback** (DF), e
  il collaudo lo fa l'utente (§ '🔁 Il giro del collaudo').
- Il giro si prende **intero, quando lo dice lui**; il DF non si ripubblica mentre lo compila, e
  le sue domande non si ripetono in chat.
- **Il lavoro nuovo comincia dopo l'invio del giro**, o col bivio a scelta multipla (aspetto, o DF
  cumulativo?).
- **Una modifica a un DF va a tutti gli omologhi** nello stesso giro, e chi non raggiunge il repo
  dell'altro DF lo dice all'utente nello stesso turno.
- **Una prova che cita un file ne dà la scorciatoia**: allegato in cloud, pulsante `Copia` in
  locale.

## 🏗️ Sviluppo

- **Qualità**: un modo solo per ogni cosa, un valore in un posto solo, niente codice morto;
  ultime versioni e pratica raccomandata di serie (§ '🏅 Codice di altissima qualità').
- Commenti al codice in **inglese**; firma **Rocco Casadei, a.k.a. Roccobot**.
- **Nomi dei file** in inglese, mai cambiati; cartelle minuscole; un documento nuovo è in italiano
  se interno, bilingue se pubblico e obbligatorio; una skill nuova è in inglese (§ '🏷️ Nomi in
  inglese, contenuto nella lingua che c'è già').
- **Le dipendenze si seguono**: la titolare porta dentro ogni versione nuova al primo turno dopo
  l'avviso (§ '🔗 Le dipendenze si seguono'). Mobile è **Android**, desktop
  è **macOS**.

## 🖥️ Interfaccia

- **Testi di interfaccia da copywriter**, con `/microcopy-it` e `/microcopy-en`
  (§ '✍️ I testi di interfaccia si scrivono da copywriter').
- **Nessuna parola sola a un capo della frase** nei paragrafi di UI: si regola l'impaginazione, e
  dove non si può lo si dice prima della release (§ 'Caratteri').
- ⚠️ **Nucleo e interfaccia separati, inderogabile** (§ '🏛️ Nucleo funzionale e interfaccia
  separati, sempre').
- **Immagini per il Web** sotto i 500 KB (§ '🪶 Le immagini per il Web sono leggere'); una misura
  di layout vale solo col font reale.
- **La navigazione con la tastiera non si vede** (§ '⌨️ La navigazione con la tastiera non si
  vede'); **gettoni a larghezza piena** (§ '↔️ Gettoni a larghezza piena'); i **tasti con la sola
  icona** mostrano il nome al tocco prolungato (§ '🏷️ I tasti con la sola icona hanno un
  suggerimento').

<!-- core:end -->

## 🧭 Il nucleo di `CraftLook`

- **Che cos'è**: CraftLook (`com.roccobot.craftlook`; fino alla 0.2.5 'ArtCraft Quick Look', `Rules.md`
  § '🌿 Ramo e versione'), l'app per macOS 13 o successivi, su Apple silicon (M1 o successivi),
  che mostra nel Finder miniature e anteprime statiche dei progetti della suite ArtCraft,
  dei `.psd` e degli `.svg` (i formati sono nella tabella del `README.md`), con due estensioni Quick
  Look e un servizio XPC in sandbox che avvia i renderer (`Rules.md` § '🧭 Che cos'è').
- **Ramo principale `main`**; la sessione titolare è `CraftWorks` (registro nel brief), e le regole
  trasversali vivono nell'hub `Roccobot/roccobot.github.io`.
- **Versione SemVer, fonte unica `CFBundleShortVersionString` in `configure.py`**, con
  `CFBundleVersion`, il numero di build, che sale a ogni versione pubblicata (`Rules.md` § '🌿 Ramo
  e versione').
- **Build e prove solo su macOS, con gli strumenti di Xcode**: `scripts/prepare_renderers.py`,
  `build.sh`, `Tests/check.py`, `Tests/samples.py` con `Tests/HeadlessCheck.swift` e
  `Tests/service_check.sh`, e `Tests/WindowSnapshot.swift` per la finestra (`Rules.md` § '🧰 Build
  e prove').
- **Una finestra sola, con la firma dell'utente in calce e il suo marchio, che non si modifica mai**
  (`Resources/tian.svg`); testo sempre dentro i margini (`Rules.md` § '🪟 La finestra').
- **Le dipendenze sono i renderer e Sparkle**, con versione e SHA-256 in `scripts/prepare_renderers.py`
  e il registro in `docs/Dependencies.json`, che il flusso `dependencies.yml` controlla ogni lunedì;
  ognuno all'ultima versione, anche pre-release o beta, senza le build notturne (`Rules.md` § '🔗 Le
  dipendenze').
- **Si aggiorna con Sparkle 2** dall'appcast allegato a ogni release; ⚠️⚠️ la chiave EdDSA privata
  (account `craftlook` del Portachiavi di Rocco) non si legge, non si stampa e non entra mai nel
  repo né in chat (`Rules.md` § '🔄 Aggiornamenti').
- **I renderer sono nell'app una volta sola**, in `Contents/Helpers`; ogni estensione Quick Look ha
  un servizio XPC sottile che li avvia e mette in coda le richieste (`Rules.md` § '🧭 Che cos'è').
- **Il martin pescatore e il marchio di Roccobot non si toccano**: l'icona, le sue immagini e il marchio sono fuori dalla licenza MIT del
  codice (`ARTWORK.md`), e si usano così come sono; i renderer tengono le licenze dei progetti
  originali (`THIRD_PARTY.md`) (`Rules.md` § '⚖️ Licenze e illustrazione').
- **Il README è in due lingue**, `README.md` in inglese e `README.it.md` in italiano: una modifica
  vale per tutti e due (`Rules.md` § '📖 Il README in due lingue').
