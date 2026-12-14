# FM1 TONIC

Ispirato a Microtonic VST di Sonic Charge, FM1 TONIC è un sintetizzatore di batteria a 8 voci in cui ogni suono è sintetizzato da zero, senza alcun sample. Unisce un profondo motore di percussioni a un sequencer da 1 a 64 step (con accent, fill e 16 pattern per progetto), un mixer integrato con level e pan, reverb, delay e un compressore master. Con 30 project place (2 preset dimostrativi + 28 posti tuoi) e un flusso di lavoro pensato per il live, passa senza sforzo da beat ritmici e incisivi a texture ambient in evoluzione.

## Caratteristiche

**Suono**

- Sintetizzatore di batteria a 8 voci: ogni track ha il suo oscillator, pitch mod, noise, mix, EQ e distorsione.
- Level e pan per track, e reverb send e delay send per track (più low cut e high cut nell'engine Enhanced).
- Engine Enhanced o Classic (Classic = solo le impostazioni di base del suono, senza gli extra di FM1 TONIC).
- Randomizer di track: un nuovo suono casuale per la track selezionata, oppure per tutte e 8 le track insieme (RANDOM ALL VOICES).
- ALTER: una piccola modifica a un suono, per una track o per tutte e 8 insieme (RANDOM cambia tutto, ALTER solo un poco).
- Morph di suono A / B: ogni track conserva due suoni, A e B, e un cursore unico fonde tutte e otto le track tra i due; ogni track può essere bloccata su A o su B.
- Choke groups (per esempio hi-hat chiuso e aperto).
- Compressore sidechain: una traccia (l'ingresso, per esempio il kick) abbassa le tracce che scegli, con un threshold da 0 dB fino a -INF.

**Sequencer**

- Sequencer a 64 step, 16 pattern per progetto (più un banco di pattern 2, pattern 17-32, in beta: FUNC + SELECT; un progetto salvato conserva ancora solo i pattern 1-16). Lunghezza fissa di 8, 16, 32 o 64 step, oppure lunghezza libera da 1 a 64.
- Song mode: battute con ripetizioni (da x1 a x16 o LOOP), che si modificano nella schermata SONG.
- Accent globale (da +1 a +10) e accent per track, fill con retrig (2x, 4x, 8x) e trig % (chance) su ogni step.
- Parameter lock (limitato: 3 knob per track in ogni pattern).
- Record automation (limitato: 3 knob per track).
- Registrazione dal vivo, quantized o unquantized. Swing, quantization e tempo.
- Tastiera (ARP): suona una track come una tastiera, e registra le note negli step (un piano roll).
- Copia e incolla di un pattern, del suono di una track, degli step di una track in un pattern, e di un pattern al volo mentre la canzone suona.
- Mute e solo (su PERFORM e sul mixer di GLO; il modo resta attivo quando lasci la pagina).
- Tenere premuto SEQ (pressione lunga) ferma ogni suono che sta ancora suonando.
- Undo e redo.

**Mix ed esecuzione**

- Mixer master: level e pan di ogni track (il punto rosso indica il centro).
- Compressore master.
- Pagina Performance: 2 effetti master (reverb e delay), un low cut e ALL FX OFF, con il pattern in riproduzione su un pad rialzato e il pattern successivo su un pad viola lampeggiante (GLO > PERFORM LOOK).
- Pagina Memory: quanta memoria del progetto è occupata.
- Indicatore della batteria (tre livelli, in alto a destra) e un avviso LOW BATTERY a schermo intero.

**Progetti e salvataggio**

- 30 project places: 2 preset dimostrativi (posti 1 e 2) e 28 tuoi.
- Autosave e quick save.
- Nome del progetto: GENERATE o MANUAL. Rinomina del progetto.
- Backup e ripristino dalla pagina web. Esportazione e importazione di preset `.mtpreset`.
- I preset funzionano nei due sensi: carica preset `.mtpreset` da Patternarium e Microtonic, ed esporta i tuoi di nuovo per il Microtonic VST (provato; il suono è molto simile, non identico).

**Schermo, luci e impostazioni**

- Indicatore LED 4/4 (tasti bianchi 1, 5, 9 e 13), luce dei tasti on oppure off.
- Casella del valore (un knob che giri mostra il suo nome e il suo valore in una casella), zoom knob (il knob che giri si ingrandisce del 35 %), tema colore.
- Volume di uscita NORMAL o LOUD. USB audio.

**MIDI**

- Selettore del canale MIDI, notes out on oppure off, clock out on oppure off.
- Control change (CC): 27 parametri del suono, per la track selezionata o per canale MIDI.
- Pannello remoto: suona i tasti dello stesso FM-1, premi i suoi pulsanti e gira i suoi knob da una tastiera esterna, da un Digitakt o da un Arturia BeatStep Pro.

## 1. Il pannello

![Il pannello di FM1 TONIC: knob MASTER, SELECT, PRESETS, ALGORITHM e KNOB 1 a 4; pulsanti FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- e OCT+; tasti neri TRACK 1 a 8, ACCENT, FILL, FUNC; tasti bianchi 1 a 16](img/fm1-tonic-panel.svg "")

- **Knob.** MASTER è il volume. SELECT cambia pagina (in una lista: su e giù; su SEQ e ARP: la traccia). PRESETS sceglie uno dei 30 posti. KNOB 1 a 4 regolano i quattro valori della pagina sullo schermo (quello che giri viene ingrandito). ALGORITHM passa a una seconda pagina, a seconda della pagina (su SEQ e ARP cambia la pagina di step; le tabelle delle pagine lo indicano). Un piccolo triangolo blu in un angolo in basso dello schermo significa che dietro ALGORITHM c'è una seconda pagina: triangolo destro = gira ALGORITHM a destra, triangolo sinistro = giralo a sinistra per tornare indietro.
- **Tasti neri.** Da 1 a 8 sono TRACK 1 a 8, 9 è ACCENT, 10 è FILL, 11 è FUNC.
- **Tasti bianchi da 1 a 16** sono i 16 step della traccia selezionata. Un pattern può avere fino a 64 step, mostrati 16 alla volta (vedi SEQ). I tasti sono bianchi, e la linea blu dentro ogni tasto è la sua luce: è l'unica parte che si accende o lampeggia (un trig, lo step in corso, il LED 4/4).
- **OCT- / OCT+** spostano di un'ottava l'altezza della traccia selezionata (su ARP: l'ottava della tastiera). In una domanda, OCT+ = YES, OCT- = NO. Nella schermata SONG: OCT- cancella la riga, OCT+ aggiunge una riga.
- **La barra in alto (l'header).** Nella maggior parte delle pagine è tranquilla: a sinistra la **barra A / B** e a destra la **batteria**. La barra A / B è una barra spessa che parte sempre dal centro: il riempimento blu va a sinistra (più suono A) o a destra (più suono B), un segnalino mostra dove finisce, e una grande A e una grande B stanno ai due lati (il lato che suona è la lettera luminosa). Mentre il sequencer suona, la barra pulsa con il tempo. **Tieni premuto FUNC** per vedere i tre chip: [P1] il pattern in riproduzione (in modo song S e il numero della battuta; un pattern in attesa di partire lampeggia dentro, per esempio P1>2), [PATTERN BANK 1 / 2] e [TRACK n] la traccia selezionata (nel banco 2 i chip sono rossi), insieme al tempo, al simbolo play e a un punto rosso REC mentre registri (lampeggia come il pulsante REC). Le pagine PERFORM e ARP tengono sempre il loro header completo. Un pulsante che premi mostra il suo messaggio sopra l'header per un attimo. Il nome della pagina non è scritto nella barra.

### Indice

1. Il pannello {#s1}
  - Elenco completo delle funzioni
2. Il percorso del segnale {#s2}
3. Le pagine, pulsante per pulsante {#s3}
  - Combinazioni di pulsanti
  - Promemoria del tema
4. Suonare {#s4}
  - I pattern
  - Promemoria dei pattern
  - Copia e incolla tutto
  - Promemoria di copia e incolla
  - Casuale e alter
  - Promemoria del casuale e dell'alter
  - Modo di registrazione e sequencer
  - Modo song
  - Promemoria del modo song
5. Preset e salvataggio {#s5}
  - Salvare
  - Promemoria del salvataggio
6. Luci, MIDI e USB {#s6}
  - Control changes (CC)
7. Installare, backup, ripristino {#s7}
8. L'engine {#s8}
  - Ricette di suoni
9. Crediti {#s9}

---

**Come leggere le tabelle delle pagine.** Ogni pulsante ha una tabella, con una riga per pagina. Il testo normale è ciò che il controllo fa da solo. {r:Rosso} è ciò che fa con **FUNC** premuto, {o:arancione} è ciò che fa con **FILL** premuto (alla maniera del Digitakt).

**Ciò che vale in ogni pagina** (le tabelle seguenti non lo ripetono):

| Tasti | Che cosa fa |
|---|---|
| Tasto nero da 1 a 8 | Seleziona la traccia e la suona (anche durante la riproduzione). |
| Tasto bianco da 1 a 16 | Gli step: un tocco = trig attivo, un altro tocco = spento. Un pattern ha fino a 64 step, mostrati 16 alla volta. |
| Tasto bianco tenuto + ACCENT / FILL | Quello step riceve un accent / un fill (di nuovo = tolto). |
| ACCENT o FILL tenuto | I trig della traccia che hanno quell'accent / fill lampeggiano sui tasti bianchi (gli altri trig restano accesi). |
| {r:FUNC + tasto nero da 1 a 8} / {o:FILL + tasto nero da 1 a 8} | Mette la traccia in mute / in solo (di nuovo = torna normale). |
| {r:FUNC + tasto bianco} | Cambia pattern (durante la riproduzione: alla fine della battuta). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Copia il pattern / lo incolla (chiede PASTE PATTERN?) / lo cancella (chiede CLEAR PATTERN?). OCT+ = sì, OCT- = no. |
| {r:FUNC + tasto nero da 1 a 8 tenuto, poi ACCENT / FILL / PLAY} | Copia il suono di quella traccia / lo incolla / cancella il pattern di quella traccia (chiede conferma). |
| {r:FUNC + SEQ} | Modo song acceso / spento (chiede conferma). |
| {r:FUNC + SELECT} | Banco di pattern 1 / 2 (pattern 1-16 / 17-32). Beta. |
| {r:FUNC + ARP} | Cancella la song (chiede conferma). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Salvataggio rapido nel posto caricato / rinomina il progetto. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + un knob | Quel knob torna al valore di default. |
| GLO + ACCENT / GLO + FILL | Annulla / ripeti (in qualsiasi pagina). |
| REC + PLAY, poi tasti e knob | Registrazione dal vivo: i tasti neri da 1 a 8 scrivono trig, i knob scrivono automazione (3 knob per traccia). |
| PLAY | Avvia e ferma il pattern. |
| OCT- / OCT+ | L'altezza della traccia un'ottava sotto / sopra. In una domanda: NO / YES. Nella schermata SONG: OCT- cancella la riga, OCT+ aggiunge una riga. |

Eccezioni: su PERFORM, sulla pagina dei pattern e sul mixer GLO i tasti neri sono pulsanti di mute; su ARP ogni tasto è un tasto di tastiera. Sono tutte nell'elenco seguente.

**Dove i tasti fanno altro.** I tasti del pannello (tasti neri da 1 a 8 = tracce, ACCENT, FILL, FUNC, tasti bianchi da 1 a 16 = step) e le scorciatoie qui sopra valgono in ogni pagina di questo manuale, tranne nelle pagine di questo elenco, dove i tasti hanno un altro compito:

| Pagina | Che cosa fanno lì i tasti |
|---|---|
| **ARP** | Ogni tasto, bianco e nero, è un tasto di tastiera che suona la voce selezionata. |
| **PERFORM, PATTERN** (SEQ, 2ª pressione), **MIXER GLO** | I tasti neri da 1 a 8 sono pulsanti di mute (di solo nel modo SOLO), non selezionano la traccia. I tasti bianchi da 1 a 16 scelgono il pattern successivo. FUNC e FILL, toccati, passano dal modo MUTE al modo SOLO. |
| **SIDECHAIN** (SENDS, ALGORITHM a destra) | I tasti neri da 1 a 8 scelgono quali tracce abbassa il compressore sidechain. |
| **CHOKE** (EDIT, ALGORITHM a destra) | I tasti neri da 1 a 8 scelgono quali tracce fanno parte del gruppo choke. |
| **Schermate SONG e PATTERNS** (modo song) | I tasti bianchi da 1 a 16 scrivono un pattern nella battuta. FILL cancella la battuta. |
| **Modo copia-incolla** (dopo FUNC + ACCENT) | I tasti bianchi da 1 a 16 sono i posti dove incollare. |
| **FUNC tenuto** | I tasti bianchi da 1 a 16 sono i pattern da 1 a 16 (i pattern da 17 a 32 nel banco 2, vedi FUNC + SELECT); i tasti si accendono dove un pattern o una traccia ha delle note. |

**Cose che esistono solo in alcune pagine.**

| Pagina | Tasti | Che cosa fa |
|---|---|---|
| Pagine del suono: MIXER, SEL, ENV, LFO, EDIT, VELOCITY | Tasto bianco tenuto + knob da 1 a 4 | **P-lock**: quello step riceve un suo valore del knob. Tasto bianco tenuto + SAVE + lo stesso knob lo toglie. Una traccia conserva 3 knob con p-lock per pattern. |
| Ogni pagina tranne PERFORM, il mixer GLO, HOME, SONG, COMP e le liste | Tasto bianco tenuto + SELECT | La **chance** di quello step: da 5 a 100 %, poi 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | La frequenza dell'oscillatore un'ottava sotto / sopra. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, tocco su EDIT}, EDIT o LFO tenuto + {r:FUNC + ACCENT / FILL / PLAY} | Entra / esce dal gruppo choke; DELETE AUTOMATION?; copia / incolla / azzera questa pagina della traccia. |
| SEQ | Knob, SELECT, ALGORITHM, {o:FILL + SEQ} | Vedi la tabella di SEQ nel capitolo 3. |
| GLO > VELOCITY | {o:FILL + knob 4}; tasto nero 8 tenuto + knob 4 | Un nuovo suono casuale per TUTTE le tracce; ALTER di tutte le tracce (una piccola modifica). |
| SEL | {r:FUNC + knob 4}; un tasto traccia (nero da 1 a 8) tenuto + knob 4 | Un nuovo suono casuale per la traccia selezionata; ALTER di quella traccia (una piccola modifica). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (oppure HOME tenuto + SELECT) | Il tempo. |

### Elenco completo delle funzioni

Tutto ciò che FM1 Tonic sa fare, in un solo posto. Il capitolo 3 spiega come.

**L'engine del suono (8 voci)**

- 8 voci di sintetizzatore di batteria; ogni suono è creato da zero, senza sample.
- Oscillatore: seno, triangolo o dente di sega, da 20 Hz a 20 kHz, con attack e decay.
- Pitch mod: forma decay, seno o casuale, con quantità e velocità.
- Rumore: un filtro (passa basso, passa banda o passa alto) con frequenza e Q, e un inviluppo del rumore (esponenziale, lineare o clap) con attack e decay.
- Mix oscillatore / rumore, EQ (frequenza e guadagno) e distorsione.
- Accenti di velocity che cambiano il suono: quanto la velocity muove l'oscillatore, il rumore e il pitch mod.
- Per traccia: livello, pan, low cut e high cut.
- Engine Enhanced o Classic (Classic = solo le impostazioni di base del suono).
- Un suono casuale per una traccia o per tutte e 8 insieme; il casuale non arriva mai alla distorsione massima.
- ALTER: una piccola modifica a un suono (circa il 6 % di ogni intervallo; level, pan, send e scelte non vengono toccati), per una traccia o per tutte e 8 insieme.
- Morph di suono A / B: due suoni per ogni traccia e un cursore unico che fonde tutte e otto le tracce tra i due (il cursore è la barra A / B nell'header); una traccia può essere bloccata su A o su B.
- Gruppi di choke (un hi-hat chiuso ferma uno aperto).
- 13 Ricette di suoni come punto di partenza: kick, snare, closed hat, open hat, clap, tom, zap, rimshot, sub bass, conga, clave, synth keys, japan suspense.

**Effetti**

- Tre effetti in send, con un send su ogni traccia: reverb, delay e chorus.
- Reverb: decay, tono, low cut e livello di ritorno.
- Delay: tempo (con valori di terzina e puntati), feedback, tono, usura del nastro, low cut, livello di ritorno e ping-pong.
- Chorus: un chorus ampio e pieno, con il suo send su ogni traccia, mostrato con rombi blu.
- Compressore sidechain: una traccia di ingresso (per esempio il kick) abbassa le tracce che scegli; soglia da 0 dB fino a -INF; indicatore di livello in tempo reale della traccia di ingresso.
- Compressore master con attack, release, soglia e make-up, e un ago che mostra la riduzione di guadagno.
- Low cut master.

**Esecuzione**

- Pagina PERFORM: dry / wet di reverb e delay, low cut master e ALL FX acceso / spento, il cursore SOUND MORPH, e il pattern in riproduzione mostrato su un pad rialzato (o come un numero grande: GLO > PERFORM LOOK).
- Tenere premuto SEQ (pressione lunga) smorza ogni suono che sta ancora suonando.
- Scegli il pattern successivo con i tasti bianchi mentre la canzone suona.
- Mute e solo (più solo insieme) su PERFORM e sul mixer; la modalità resta attiva quando esci dalla pagina.
- Copia e incolla di un pattern al volo mentre suona.
- Suona le voci con i tasti neri mentre la sequenza gira.

**Mixer**

- Mixer master con livello e pan di tutte e 8 le tracce, animazione del colpo e il segno rosso del pan al centro.

**Sequencer**

- Sequencer a 64 step, 16 pattern per progetto; lunghezza fissa di 8, 16, 32 o 64 step, oppure libera da 1 a 64.
- Banco pattern 2 (pattern da 17 a 32), in beta: un progetto salvato conserva ancora solo i pattern da 1 a 16, quindi i pattern da 17 a 32 si perdono quando salvi e carichi.
- Modo song: battute con ripetizioni (x1 a x16 o LOOP), modificate nella schermata SONG.
- Accento (globale da +1 a +10 e per traccia), fill con retrig (2x, 4x, 8x) e trig % (probabilità) su ogni step.
- Parameter lock e automazione registrata, limitati a 3 knob per traccia in ogni pattern.
- Registrazione dal vivo, quantizzata o non quantizzata; quantizzazione, swing (globale o per pattern) e tempo.
- Keyboard piano roll: suona una traccia come una tastiera e registra le note negli step, mostrate come un piano roll.
- Copia, incolla e cancella di un pattern, del suono di una traccia o degli step di una traccia in un pattern; cancella tutti i pattern; annulla e ripeti.

**Progetti e preset**

- 30 posti progetto (2 preset demo e 28 tuoi), con salvataggio automatico e salvataggio rapido.
- Nomi dei progetti: generati o scritti a mano.
- Backup e ripristino dalla pagina web.
- Preset `.mtpreset` nei due sensi: caricali ed esporta i tuoi.

**Schermo e impostazioni**

- Temi di colore, compresa la skin Grigiotonic con knob orizzontali e la skin scura Nerotonic; il colore si sceglie a parte (SCREEN COLOUR: ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) e vale per entrambe.
- Casella del valore: un knob che giri mostra il suo nome e il suo valore in una casella (K1 e K2 nella metà bassa dello schermo, K3 e K4 nella metà alta), la stessa casella che hanno gli slider. Con GLO > ZOOM KNOB su YES, anche il knob K3 o K4 che giri si ingrandisce del 35 % dove si trova.
- PERFORM LOOK: il pattern su pad rialzati (predefinito) oppure il numero grande.
- Pagina Memory: quanto è piena la memoria del progetto.
- Indicatore della batteria e avviso LOW BATTERY.
- LED 4/4, luce dei tasti, volume di uscita NORMAL o LOUD, audio USB.

**MIDI**

- Canale MIDI, notes out e clock out.
- Control changes: 27 parametri del suono (compreso CC 114 = send del chorus), per traccia scelta o per canale MIDI, e CC 115 = il cursore A / B.
- Pannello remoto: suona i tasti dell'FM-1, premi i suoi 14 pulsanti e gira i suoi knob da una tastiera MIDI esterna, da una groovebox o da un controller a pad (Arturia BeatStep Pro).


## 2. Il percorso del segnale

![L'engine di FM1 TONIC: ognuna delle 8 tracce ha un modulatore di pitch e un oscillator, un filtro di noise e un envelope di noise, un mix, una distorsione e un EQ, poi cut, level e pan; le 8 tracce passano per il sidechain, il low cut master e il compressore fino al volume master; reverb, delay e chorus sono effetti di send](img/fm1-engine.svg "Tutto il percorso del segnale. La piccola parola in ogni riquadro è il pulsante che apre quella pagina.")

Ogni traccia costruisce il suo suono da zero con l'engine di batteria di FM1 TONIC: un modulatore di pitch e un oscillator, un filtro e un envelope di noise, un mix, una distorsione e un EQ, poi i cut, il level e il pan della traccia; le 8 tracce passano per il sidechain, il low cut master e il compressore fino a MASTER, con reverb, delay e chorus come effetti di send. Il capitolo 8 spiega ogni impostazione.

**Enhanced e classic.** GLO > settings > Tonic Engine è su **enhanced** di default. In **classic** gli extra di FM1 TONIC (i cut di traccia, i send, il sidechain) sono in grigio e non fanno nulla, così il suono usa solo le impostazioni che può portare un file `.mtpreset`. I loro valori vengono conservati e tornano con enhanced. Level e pan restano disponibili in classic. Il modo è globale, non si salva in un preset.

## 3. Le pagine, pulsante per pulsante

Una pagina con valori di **traccia** (i knob da 1 a 4 delle pagine del suono) appartiene alla traccia selezionata: cambia traccia con un tasto nero da 1 a 8 e i valori cambiano. EDIT o LFO tenuto + {r:FUNC + ACCENT / FILL / PLAY} copia, incolla e azzera **questa pagina** della traccia (solo nelle pagine di traccia).

**Si torna dove si era.** Ogni pulsante con più di una pagina (FX, HOME, GLO, SEQ, EDIT) ricorda la pagina in cui eri. Vai alla pagina di un altro pulsante, poi premilo di nuovo da dove vuoi: torni alla pagina che avevi lasciato, con la sua schermata SIDECHAIN o CHOKE se era aperta.

### FX

Pressione = MIXER → SENDS → MIXER. Tenuto (mezzo secondo) = REVERB. Da un'altra pagina, FX torna all'ultima pagina FX che hai lasciato.

| Pagina | Knob 1 · 2 · 3 · 4 | Anche in questa pagina |
|---|---|---|
| **MIXER** (1ª pressione) | mix OSC / NOISE · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = piatto) | Tasto bianco tenuto + knob: p-lock. SAVE + knob: dimentica quel lock o quel movimento. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (in dB, come quello di un compressore: tutto a destra = 0.0 dB = niente viene abbassato, verso sinistra scende fino a -59 dB, e l'ultimo passo a sinistra è -INF; girarlo apre la schermata SIDECHAIN) | ALGORITHM a destra: anche la schermata SIDECHAIN (sotto), dove scegli l'input. I send funzionano qualunque cosa dicano i D/W di PERFORM e ALL FX. Il send del chorus mostra rombi blu che escono da dietro quello centrale mentre lo alzi. |
| **SIDECHAIN** (SENDS, ALGORITHM a destra) | THRESHOLD · INPUT (traccia da 1 a 8) | Tasti neri da 1 a 8: blu = abbassata dal sidechain, grigio = no, viola = l'input. L'input non può essere abbassato. Finché non scegli, non viene abbassato nulla. La barra blu accanto al threshold è il livello dal vivo della traccia di input (un segno piccolo tiene il picco); la barra viola a destra è quanto il sidechain abbassa adesso. ALGORITHM a sinistra o HOME: indietro. |
| **REVERB** (FX tenuto) | DECAY · TONE | ALGORITHM a destra: REVERB 2. |
| **REVERB 2** | LOW CUT (di ciò che entra nel reverb) · RETURN (livello nel mix) | ALGORITHM a sinistra: indietro. |
| **DELAY** (tenendo anche HOME) | TIME (1/32 ... 1/2, con valori T e puntati) · FEEDBACK · TONE · TAPE (il primo ottavo = digitale pulito, poi tape con sempre più usura) | ALGORITHM a destra: DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM a sinistra: indietro. |

Il sidechain è un compressore con un ingresso laterale: ascolta la traccia di input e abbassa le tracce scelte finché l'input è più forte del threshold (fissi: ratio 4:1, soft knee, attack 1 ms, release 30 ms). Un kick lungo abbassa a lungo; un input in mute non abbassa; vengono abbassati anche i send delle tracce. Un kick normale comincia ad abbassare a circa -10 dB e abbassa forte da -25 dB in giù, quindi quasi tutto il lavoro si fa nei tre quarti di sinistra del knob; a -INF tutto ciò che suona l'input abbassa il più possibile per il compressore. Un punto rosso indica una traccia abbassata dal sidechain, un punto viola l'input; il punto segue la riduzione di guadagno reale (con il knob tutto a destra niente viene abbassato e il punto resta scuro). Un solo sidechain per tutte le tracce, salvato con il preset (un preset fatto con una versione precedente conserva i suoi numeri ma suona diverso: il vecchio valore era una profondità, ora è un threshold).

### HOME

Pressione = MIXER 2 → PERFORM → MIXER 2. Tenuto = DELAY.

| Pagina | Knob 1 · 2 · 3 · 4 | Anche in questa pagina |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, mai spento) · HIGH CUT (da 20 kHz fino a 1 kHz) | I due cut sono in grigio in classic. |
| **PERFORM** (2ª pressione) | REVERB D/W · DELAY D/W (0-100 %, 0 all'accensione) · MASTER LOW CUT (20-663 Hz) · ALL FX (a destra acceso, a sinistra spento) | Il pattern in riproduzione appare su un pad blu rialzato (P1). Quando un pattern è in coda, il pad scivola a sinistra e a destra lampeggia un pad viola con il pattern successivo (con GLO > PERFORM LOOK = NUMBER si vede invece il numero grande, e un riquadro viola con scritto PATTERN n). Il cursore SOUND MORPH sta sotto il pattern, sopra i knob. ALGORITHM: sposta il cursore SOUND MORPH (la barra A / B) a passi grandi; ACCENT + ALGORITHM: a passi fini. SELECT: passa a REVERB e DELAY (non sposta il cursore). Tasti neri da 1 a 8: mute. Tasti bianchi da 1 a 16: pattern successivo (in modo song non fanno nulla: decide la song, e il riquadro viola mostra la battuta successiva della song). {r:FUNC tocco}: modo MUTE, oppure toglie tutti i mute. {o:FILL tocco}: modo SOLO, oppure toglie tutti i solo. Niente p-lock. |

ALL FX spento silenzia i due send D/W di PERFORM e il low cut master; i send propri delle tracce continuano a funzionare. Mute e solo sono condivisi da PERFORM, dalla pagina dei pattern e dal mixer GLO; i solo non si salvano e finiscono quando si carica un preset. Il modo scelto (MUTE o SOLO) resta quando lasci la pagina e torni. Sui tasti neri una traccia in mute lampeggia e una traccia in solo lampeggia più in fretta; il tasto bianco del pattern in riproduzione lampeggia lentamente; i tasti non lampeggiano a ogni colpo su PERFORM, sulla pagina dei pattern e sul mixer di GLO. Le pagine degli effetti sono globali (tutte le tracce le condividono): su REVERB, DELAY, REVERB 2 e DELAY 2 SELECT scorre tutte e quattro; su PERFORM SELECT passa a REVERB e ALGORITHM sposta il cursore SOUND MORPH.

### SEL, ENV, LFO, EDIT (le pagine della voce)

Tutte e quattro sono pagine di traccia: p-lock e chance funzionano qui.

| Pulsante | Knob 1 · 2 · 3 · 4 | Anche in questa pagina |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = nessuno) · RATE · RANDOM | FUNC + knob 4 (il pulsante viola): la traccia selezionata riceve un nuovo suono casuale (solo le 21 impostazioni del suono; il casuale non arriva mai alla distorsione massima, e più il livello della traccia è sopra il suo default più quel tetto si abbassa (1 per 1); a mano puoi sempre girare fino in fondo). Il knob 4 da solo mostra solo un promemoria. **ALTER**: tieni premuto un tasto traccia (tasti neri da 1 a 8) e gira il knob 4: una piccola modifica al suono di quella traccia (circa il 6 % di ogni intervallo; level, pan, send e scelte restano). Finché tieni il tasto il pulsante viola dice ALTR invece di RNDM. Con il sequencer fermo senti il suono alterato, come con il singolo casuale; mentre il pattern suona lo senti nel pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ spostano la frequenza di un'ottava. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · pulsante CHOKE · ATTACK · DECAY | {r:FUNC + knob 2 a destra}: la traccia entra nel gruppo choke; a sinistra: esce. Il knob 2 da solo mostra solo un messaggio. ALGORITHM a destra: la schermata CHOKE. {r:FUNC, tocco su EDIT}: DELETE AUTOMATION? (OCT+ sì, OCT- no). |
| **CHOKE** (EDIT, ALGORITHM a destra) | - | Tasti neri da 1 a 8: blu = nel gruppo. Un colpo di una traccia del gruppo ferma subito le altre, come un hi-hat chiuso ferma uno aperto. ALGORITHM a sinistra: indietro. Salvato con il preset. |

DELETE AUTOMATION elimina i p-lock e il movimento registrato della traccia selezionata nel pattern in riproduzione (le altre tracce, gli altri pattern e le chance restano; l'undo funziona). Tenere FUNC + EDIT e poi premere ACCENT, FILL o PLAY è la copia della pagina, non una cancellazione.

### GLO

Pressione = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM right on GLOBAL).

| Pagina | Knob 1 · 2 · 3 · 4 | Anche in questa pagina |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (quanto la velocity muove ciascuno) · RANDOM ALL | {r:FILL + knob 4}: un nuovo suono casuale per TUTTE le 8 tracce, sicuro come il casuale di una traccia (livello e pan restano, la distorsione non arriva mai al massimo). Il knob 4 da solo mostra solo un promemoria. Nessun annulla. Pagina di traccia: i p-lock funzionano. Il pulsante RANDOM ALL è un rombo (il RANDOM singolo su SEL è tondo), così i due non si confondono. **ALTER ALL**: tieni premuto il tasto nero 8 (traccia 8) e gira il knob 4: una piccola modifica a tutti gli 8 suoni (il pulsante dice ALTR, e non suona nulla). |
| **MIXER** | LEVEL delle quattro tracce mostrate | Otto slider alti; SELECT passa dalle tracce da 1 a 4 a quelle da 5 a 8 e, come dice il suggerimento blu sullo schermo, alterna level / pan (pan al centro = rosso). Un colpo accende il suo slider. I tasti sono quelli di PERFORM: {r:FUNC tocco}: modo MUTE, o riattiva tutto; {o:FILL tocco}: modo SOLO, o cancella tutti i solo; i tasti neri da 1 a 8 mettono quella traccia in mute (modo MUTE) o in solo (modo SOLO), e una traccia che il solo zittisce è grigia; tasti bianchi da 1 a 16: pattern successivo (non in modo song). Un punto rosso sotto uno slider = abbassata dal sidechain, viola = input del sidechain. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Compressore master, ratio 4:1, un ago mostra la riduzione di guadagno. Default: niente compresso (0.0 dB / 0.0 dB). Si conserva solo con SAVE. |
| **GLOBAL** (GLO, after COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM a destra: la pagina MEMORY. GLO ancora: la lista SETTINGS. Il TEMPO è il numero grande su un pad rialzato al centro della pagina. Il knob 4 non è usato. SWING non è più in questa pagina: è su SEQ (knob 4), un solo valore per tutti i pattern (a meno che l'impostazione SWING sia PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM right) | - | Una batteria mostra quanto è piena la memoria del progetto (pattern, song, movimento, note ARP). Viola dal 90 %, FULL al 100 %: a quel punto un salvataggio viene rifiutato. ALGORITHM a sinistra: torna a GLOBAL. GLO ancora: la lista SETTINGS. |
| **SETTINGS** | lista (SELECT sposta) | Righe: clock out, notes out, canale MIDI del Tonic, output level, USB audio, key light, 4/4 LED, colour theme (GRIGIOTONIC o NEROTONIC), screen colour, perform look (squares / number), zoom knob, Tonic Engine, name projects, swing, save, autosave, clear pattern, factory reset, performance, cores, about, battery. Quelle meno ovvie sono spiegate subito sotto. Le modifiche si conservano da sole circa un secondo e mezzo dopo che smetti di toccare (il sequencer deve essere fermo). |

Il casuale e l'alter sono spiegati per intero, con un promemoria, nel capitolo 4 (Casuale e alter).

#### Impostazioni GLO: quelle meno ovvie

Le impostazioni sono nella lista GLO (SELECT sposta su e giù, ALGORITHM cambia il valore). I default sono in grassetto.

| Impostazione | Scelte | Che cosa fa |
|---|---|---|
| **OUTPUT** | NORMAL / **LOUD** | LOUD (l'impostazione di fabbrica) rende le uscite dell'FM-1 più forti di 6 dB (il fondo scala del codec) e aggiunge altri 6 dB di guadagno prima del limiter master, che impedisce ai picchi di saturare (con LIMIT su ON). NORMAL conserva 6 dB di headroom: usalo se il suono è troppo forte e tieni d'occhio il compressore e il limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB: il computer riceve ciò che sentono le cuffie, dopo il knob MASTER. FULL: il computer riceve sempre il livello pieno, e MASTER cambia solo le uscite dell'FM-1 (speaker, cuffie, line out). Usa FULL per registrare a livello pieno e ascoltare comunque piano. |
| **GLOBAL ACCENT** | **+3**, da +1 a +10 | Quanto è forte l'accento della riga di accento TOTALE (la traccia AC su SEQ): +10 = pieno (ogni traccia che suona su quel passo va a velocity massima), +3 = tre decimi dell'aumento rispetto a un passo normale, +1 = un decimo. L'accento proprio di una traccia resta pieno. Salvato con il progetto. |
| **4/4 LED** | OFF / **ON** | ON (l'impostazione di fabbrica): i tasti bianchi 1, 5, 9 e 13 brillano appena per segnare i quattro movimenti della battuta (non su PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (il predefinito, anche per i vecchi progetti): sulla pagina PERFORM e sulla pagina dei pattern (SEQ, 2ª pressione) il pattern è un pad blu rialzato (P1); quando metti in coda un altro pattern il pad scivola a sinistra e a destra lampeggia un pad viola con il pattern successivo. NUMBER: il numero grande del pattern e un riquadro viola con scritto PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (l'impostazione di fabbrica, anche per i progetti vecchi): il knob che giri su K3 o K4 si ingrandisce del 35 % dove si trova, e anche il knob pan girato del GLOBAL MIXER si ingrandisce del 90 %. NO: i knob mantengono la loro dimensione. La casella del valore si vede in tutti e due i casi. I knob K1 e K2 stanno sotto la casella del valore (metà bassa), quindi solo K3 e K4 mostrano l'ingrandimento. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE inventa il nome di un progetto salvato (ALGORITHM = un altro). MANUAL: la schermata del nome è un editor di lettere (vedi il capitolo 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (l'impostazione di fabbrica): un solo swing per tutti i pattern; girare SWING su SEQ o su GLOBAL lo imposta su tutti i pattern. PER PATTERN: ogni pattern tiene il suo swing e il knob cambia solo il pattern in riproduzione. Passando a GLOBAL lo swing del pattern in riproduzione viene copiato su tutti; un vecchio progetto con swing diversi si carica con lo swing del pattern 1 per tutti. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC mette in grigio e silenzia gli extra di FM1 TONIC (cut di traccia, send, sidechain) così il suono usa solo le impostazioni che può portare un file `.mtpreset` (capitoli 2 e 8). |
| **2ND CORE** | **ON** / OFF | Il chip dell'FM-1 ha due core e Tonic divide tra loro il calcolo del suono. Ha effetto alla prossima accensione. Se l'FM-1 va in crash con due core, si porta da solo su OFF; rimettilo su ON qui. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | La skin: GRIGIOTONIC è quella grigio chiaro, NEROTONIC quella scura (sfondo nero, parole bianche). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | Il colore della luce della skin, per GRIGIOTONIC e NEROTONIC: rosso, arancio, giallo, verde, blu (predefinito) o viola. Ogni skin accetta ogni colore. |

#### Promemoria del tema

| PULSANTI | COSA FA |
|---|---|
| {r:GLO} x5 | lista impostazioni |
| {r:SELECT} | vai a THEME |
| {r:ALGORITHM} | scegli la skin |

### SEQ e ARP

| Pagina | Knob 1 · 2 · 3 · 4 | Anche in questa pagina |
|---|---|---|
| **SEQ** (1ª pressione) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (da 1 a 64) · SWING | Tasti bianchi: gli step. SEQ e ARP mostrano un grande chip TRACK con la traccia selezionata (la pagina dei pattern, SEQ 2ª pressione, non lo ha); durante la registrazione un punto rosso e REC stanno dentro. ALGORITHM: le pagine di step (16 alla volta; solo con AUTOSCROLL spento, con AUTOSCROLL acceso qui non fa nulla): la pagina (1-16, 17-32 ...) appare grande sul terzo knob per un attimo, poi il knob torna FREE LEN. La pagina non resta mai su step che non esistono: se il loop si accorcia sotto la pagina in cui eri, torna all'ultima pagina che la lunghezza ha. SELECT: la traccia (da 1 a 8, poi AC = l'accent globale). Tieni uno step + ACCENT / FILL: flag (accent = blu scuro, fill = giallo, entrambi = verde). {r:FUNC + SEQ}: modo song acceso / spento (conferma con OCT+). {o:FILL + SEQ}: la schermata SONG. **Tieni premuto SEQ** (circa 0,6 s): ogni suono che sta ancora suonando si spegne, il sequencer si ferma, la pagina non cambia. |
| **PATTERN** (SEQ, 2ª pressione) | SONG ON / OFF | Tasti neri da 1 a 8 mute, tasti bianchi da 1 a 16 scelgono il pattern successivo (non in modo song). Un tasto scuro = pattern vuoto, luce bassa = ha delle note, lampeggio lento = quello attuale, lampeggio veloce = il prossimo (in coda). {r:FUNC tocco} e {o:FILL tocco} come su PERFORM. SEQ di nuovo: indietro. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (da -3 a +3; anche OCT- / OCT+) | La schermata SEQ, ma ogni tasto (bianco e nero) suona la voce selezionata come una tastiera. I tasti C (fiochi) suonano l'altezza propria della voce all'ottava 0. SELECT: la voce (da 1 a 8). ALGORITHM: le pagine di step (AUTOSCROLL spento), mostrate sul terzo knob. AUTOSCROLL è la stessa impostazione di SEQ. Con REC + PLAY ogni tasto registra il colpo e la sua nota (pattern da 1 a 16); la durata della nota non viene registrata, una nota registrata suona con la lunghezza propria del suono. SEQ: indietro. {r:FUNC + ARP}: cancella la song (DELETE SONG?). |

Allungare un pattern copia ciò che c'è nella nuova parte (da 8 a 16 copia gli step da 1 a 8 negli step da 9 a 16); accorciarlo lo accorcia soltanto.

### PLAY, REC, SAVE

| Pulsante | Che cosa fa |
|---|---|
| **PLAY** | Avvia e ferma. PLAY avvia e ferma soltanto. {r:FUNC + PLAY}: cancella il pattern (chiede conferma); tienilo premuto per 1 secondo e CLEAR PATTERN? diventa CLEAR ALL PATTERNS? (dopo YES il sequencer va al pattern 1). |
| **REC** | REC poi PLAY: registrazione dal vivo. Ogni tasto nero da 1 a 8 scrive un trig della sua traccia sullo step più vicino; ogni knob del suono che giri viene registrato come automazione. Non su PERFORM e sulla pagina dei pattern. {r:FUNC + REC}: QUANTIZED REC (default) / UNQUANTIZED REC (il colpo conserva il suo tempo esatto, dentro lo step); durante la riproduzione accende anche la registrazione. |
| **SAVE** | Vedi il capitolo 5. {r:FUNC + SAVE}: salvataggio rapido. {r:FUNC + HOME}: rinomina. |

### Combinazioni di pulsanti

Tutte le combinazioni di pulsanti e tasti, raggruppate per il pulsante che tieni premuto per primo. Tasto nero 9 = ACCENT, 10 = FILL, 11 = FUNC. {r:Rosso} = FUNC tenuto, {o:arancione} = FILL tenuto. L'ultima colonna dice dove funziona. **«Ogni pagina» vuol dire ogni pagina tranne ARP e PERFORM**: su ARP FUNC, ACCENT e FILL sono tasti di tastiera, e su PERFORM FUNC e FILL sono i tasti dei modi MUTE e SOLO, quindi le loro combinazioni lì non funzionano. L'unica eccezione è FUNC + PLAY (cancella il pattern), che funziona anche su ARP con il tasto nero 11 tenuto. GLO + ACCENT / FILL e le combinazioni fatte solo di pulsanti e knob (HOME + SELECT, ENV + un knob ...) funzionano.

**FUNC tenuto (tasto nero 11)**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| {r:FUNC + tasto nero da 1 a 8} | Mette la traccia in mute (di nuovo = riattiva). Agisce quando rilasci il tasto. | «Ogni pagina» |
| {r:FUNC + tasto bianco da 1 a 16} | Passa a quel pattern (durante la riproduzione: alla fine della battuta). | «Ogni pagina»; non nella schermata SONG né in modo song (decide la song) |
| {r:FUNC + ACCENT} | Copia il pattern. Lo schermo dice PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, ogni tasto pattern lampeggia (un pattern vuoto più debole) e SEQ lampeggia: premi un tasto pattern e la copia finisce lì, quel pattern diventa quello attuale. Tocca FUNC da solo prima di scegliere per restare nel modo e incollare più volte. SEQ esce dal modo e apre la pagina del sequencer; anche {r:FUNC + ACCENT} di nuovo o qualsiasi altro pulsante lo chiude. | «Ogni pagina» |
| {r:FUNC + FILL} | Incolla il pattern copiato quando rilasci FILL. Chiede PASTE PATTERN? (OCT+ = sì, OCT- = no). | «Ogni pagina» |
| {r:FUNC + FILL tenuto + tasto bianco} | Incolla subito il pattern copiato in quel posto (senza domanda). | «Ogni pagina» |
| {r:FUNC + PLAY} | Cancella il pattern (chiede CLEAR PATTERN?). Non avvia la musica. Tenuto per 1 secondo diventa CLEAR ALL PATTERNS? (OCT+ = sì; dopo YES il sequencer va al pattern 1). | «Ogni pagina», anche ARP (lì tieni il tasto nero 11, un tasto di tastiera su ARP: PLAY non avvia / ferma finché è tenuto) |
| {r:FUNC + tasto nero da 1 a 8 tenuto, poi ACCENT} | Copia il suono di quella traccia (non i suoi step). | «Ogni pagina» |
| {r:FUNC + ACCENT} tenuto, un tasto nero da 1 a 8 tenuto, poi un tasto bianco | Copia solo quella traccia di quel pattern (lo schermo dice, per esempio, T3 P5 COPIED) e avvia il modo copia-incolla: i tasti bianchi lampeggiano e lo schermo dice PRESS PATTERN TO PASTE. Un tasto bianco incolla poi solo quella traccia (step, accent, fill, spostamenti in ritardo, note, movimento e chance) in quel pattern; le altre tracce del pattern restano. | «Ogni pagina» |
| {r:FUNC + tasto nero da 1 a 8 tenuto, poi FILL} | Incolla il suono copiato in quella traccia (anche mute, volume e pan; la traccia non viene messa in mute). Nessuna domanda. | «Ogni pagina» |
| {r:FUNC + tasto nero da 1 a 8 tenuto, poi PLAY} | Cancella il pattern di quella traccia (chiede CLEAR TRACK PATTERN?). | «Ogni pagina» |
| {r:FUNC + EDIT o LFO tenuto, poi ACCENT} | Copia questa pagina della traccia selezionata (solo i suoi parametri). | Pagine con parametri di traccia (non GLO, HOME, SEQ) |
| {r:FUNC + EDIT o LFO tenuto, poi FILL} | La incolla nella traccia selezionata, nella stessa pagina. | Pagine con parametri di traccia (non GLO, HOME, SEQ) |
| {r:FUNC + EDIT o LFO tenuto, poi PLAY} | Riporta questa pagina della traccia ai valori all'accensione. Nessuna domanda; l'undo la ripristina. | Pagine con parametri di traccia (non GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, premuto da solo | DELETE AUTOMATION?: elimina i p-lock e il movimento registrato della traccia selezionata nel pattern in riproduzione (chiede conferma). | «Ogni pagina» |
| {r:FUNC + SEQ} | Modo song acceso / spento (chiede conferma: OCT+ = sì). | «Ogni pagina» |
| {r:FUNC + SELECT (gira a destra / a sinistra)} | Cambia i pattern che i tasti bianchi raggiungono: destra = banco 2 (pattern 17-32), sinistra = banco 1 (pattern 1-16). La barra in alto dice PATTERN BANK 1 / 2, rossa nel banco 2. Beta: un progetto salvato conserva ancora solo i pattern 1-16, quindi i pattern 17-32 si perdono quando salvi e carichi. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG?: cancella l'intera song e esce dal modo song (chiede conferma). | «Ogni pagina» |
| {r:FUNC + HOME} | Rinomina il progetto e lo salva nello stesso posto. | «Ogni pagina» |
| {r:FUNC + SAVE} | Salvataggio rapido nel posto caricato. Nessuna domanda. | «Ogni pagina» |
| {r:FUNC + REC} | Alterna QUANTIZED REC / UNQUANTIZED REC. Durante la riproduzione accende anche la registrazione. | «Ogni pagina» |
| {r:FUNC + OCT- / OCT+} | Niente. | |
| {r:FUNC + knob 2 (gira a destra / a sinistra)} | La traccia selezionata entra nel / esce dal gruppo choke. | Solo EDIT, pagina NOISE ENVELOPE |
| {r:FUNC + knob 4} | Un nuovo suono casuale per la traccia selezionata. | Solo SEL (PITCH MOD) |

**FILL tenuto (tasto nero 10)**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| {o:FILL + tasto nero da 1 a 8} | Mette quella traccia in solo (un altro tasto sposta il solo, lo stesso tasto lo termina). | «Ogni pagina» |
| {o:FILL + SEQ} | Torna alla schermata SONG da qualsiasi pagina (in modo song; altrimenti NOT IN SONG MODE). | «Ogni pagina» |
| {o:FILL}, premuto e rilasciato da solo | Cancella la battuta sul cursore (senza domanda). | Solo la schermata SONG |
| {o:FILL} + un tasto bianco tenuto (o prima FILL, poi i tasti bianchi) | Quello step riceve un fill (la traccia suona 2x, 4x o 8x su di esso); di nuovo = spento. | Pagine dove i tasti bianchi sono step |
| {o:FILL} tenuto | I trig della traccia selezionata che hanno un fill lampeggiano sui tasti bianchi (gli altri trig restano accesi). | Pagine dove i tasti bianchi sono step |
| {o:FILL + knob 4} | Un nuovo suono casuale per TUTTE le tracce. | Solo GLO > VELOCITY |
| {r:FUNC + FILL} | Incolla. Vedi l'elenco FUNC qui sopra. | |

**ACCENT tenuto (tasto nero 9)**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| Tasto bianco tenuto + ACCENT (o prima ACCENT, poi i tasti bianchi) | Quello step riceve un accent (forte); di nuovo = spento. | Pagine dove i tasti bianchi sono step |
| ACCENT tenuto | I trig della traccia selezionata che hanno un accent lampeggiano sui tasti bianchi (gli altri trig restano accesi). | Pagine dove i tasti bianchi sono step |
| {r:FUNC + ACCENT} | Copia. Vedi l'elenco FUNC qui sopra. | |

**GLO tenuto**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| GLO + ACCENT | Annulla. | «Ogni pagina», anche ARP |
| GLO + FILL | Ripeti. | «Ogni pagina», anche ARP |

**HOME tenuto**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| HOME + SELECT | Il tempo. | «Ogni pagina» |
| HOME tenuto da solo (mezzo secondo) | La pagina DELAY. | «Ogni pagina» |
| HOME + tasto bianco | Niente. | |

**FX tenuto**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| FX tenuto da solo (mezzo secondo) | La pagina REVERB. | «Ogni pagina» |

**ENV tenuto**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| ENV + un knob | Quel knob torna al valore all'accensione. | Pagine con knob |
| ENV + tasto bianco | L'accent di quello step acceso / spento. | Pagine dove i tasti bianchi sono step |
| ENV + tasto nero da 1 a 8 | Suona quella traccia forte. In registrazione: lo step riceve un accent. | «Ogni pagina» |

**SAVE tenuto**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| SAVE + un knob | Il movimento registrato di quel knob viene dimenticato. | Pagine con knob |
| Tasto bianco tenuto + SAVE + lo stesso knob | Toglie il p-lock di quel knob su quello step. | Pagine del suono |

**Un tasto bianco tenuto (uno step)**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| Tasto bianco tenuto + knob da 1 a 4 | **P-lock**: quello step riceve un suo valore del knob (3 knob con lock per traccia e pattern). | Pagine del suono: MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| Tasto bianco tenuto + SELECT | La chance di quello step: da 5 a 100 %, poi 1:2, 2:2, 1:3 ... 8:8. | «Ogni pagina» tranne PERFORM, il mixer GLO, HOME, SONG, COMP e le liste |
| Tasto bianco tenuto + ACCENT / FILL | Flag di accent / fill. | Vedi ACCENT e FILL qui sopra |

**Un tasto nero tenuto (tasto traccia da 1 a 8)**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| Tasto nero da 1 a 8 tenuto + knob 4 | **ALTER**: una piccola modifica al suono di quella traccia (il pulsante dice ALTR invece di RNDM; con il sequencer fermo la senti). | Solo SEL (PITCH MOD) |
| Tasto nero 8 tenuto + knob 4 | **ALTER ALL**: una piccola modifica a tutti gli 8 suoni (silenziosa). | Solo GLO > VELOCITY |

**Trasporto e altro**

| Tasti | Che cosa fa | Dove |
|---|---|---|
| REC + PLAY, poi tasti e knob | Registrazione dal vivo: i tasti neri da 1 a 8 scrivono trig, i knob scrivono automazione. | Non su PERFORM e sulla pagina dei pattern |
| SEQ, tenuto (0,6 s) | Ogni suono che sta ancora suonando si spegne, il sequencer si ferma (SOUNDS STOPPED). La pagina non cambia. | «Ogni pagina» |
| ACCENT + ALGORITHM (gira) | Il cursore del morph di suono A / B, a passi fini (1 valore a scatto, più veloce se giri in fretta). Su PERFORM ALGORITHM da solo lo muove a passi grandi (4 valori a scatto, fino a 12 se giri in fretta) e il suono scivola tra l'uno e l'altro; sulla pagina dei pattern lo fa SELECT da solo. | «Ogni pagina» |
| OCT- / OCT+ | L'altezza della traccia selezionata un'ottava sotto / sopra. In una domanda: NO / YES. Su ARP: l'ottava della tastiera. Nella schermata SONG: OCT- cancella la riga, OCT+ aggiunge una riga. | «Ogni pagina» |
| Un pulsante tenuto da solo (circa un secondo) | Una scheda dice che cosa fa il pulsante in questa pagina, combinazioni comprese. | Ogni pulsante tranne FX e HOME |

## 4. Suonare

- **Step.** Scegli una traccia, premi un tasto bianco per mettere uno step e premilo di nuovo per toglierlo. **Accent** (forte) e **fill** (la traccia suona quattro volte durante quello step): tieni il tasto bianco e premi ACCENT e / o FILL (di nuovo = flag tolto), oppure tieni prima ACCENT / FILL e premi i tasti bianchi.
- **Pattern.** {r:FUNC + tasto bianco} cambia pattern. {r:FUNC + ACCENT} copia, {r:FUNC + FILL} incolla (tieni FILL e premi un tasto bianco per incollare in quel posto), {r:FUNC + PLAY} cancella. Incollare il pattern chiede **PASTE PATTERN?** (OCT+ = sì, OCT- = no) e cancellare chiede CLEAR PATTERN?. Con in più un tasto nero da 1 a 8 tenuto, copiano, incollano e cancellano solo quella traccia; incollare il suono di una traccia o una pagina, incollare con FILL e un tasto bianco, e il modo copia-incolla al volo incollano subito, senza domanda.
- **Copia-incolla al volo.** Dopo {r:FUNC + ACCENT} tutto lo schermo dice **PRESS PATTERN TO PASTE** e **PRESS SEQ TO EXIT** in grandi lettere blu. Tutti i tasti dei pattern lampeggiano (un pattern con note lampeggia forte, un pattern VUOTO lampeggia più piano, quello copiato resta acceso) e lampeggia anche il pulsante **SEQ**. Premi un tasto pattern e la copia si incolla lì, quel pattern diventa quello attuale e il modo finisce. Per incollare in molti posti, **tocca FUNC da solo** prima di scegliere: il modo resta e il pattern attuale non cambia. Per uscire dal modo premi **SEQ**: apre la **pagina del sequencer**, non la pagina dei pattern (la pressione successiva di SEQ torna normale). Anche qualsiasi altro pulsante esce, e anche {r:FUNC + ACCENT} di nuovo (lo schermo dice COPY MODE OFF). Tieni {r:FUNC + ACCENT} e premi un tasto bianco = quel pattern è la copia. Non disponibile su PERFORM e sulla pagina dei pattern, dove FUNC è il modo MUTE.
- **Morph di suono A / B.** Un cursore fonde tutte le tracce tra il loro suono A e il loro suono B (ALGORITHM su PERFORM, SELECT sulla pagina dei pattern, ACCENT + ALGORITHM altrove); ogni traccia può essere bloccata su A o su B nella pagina NOISE FILTER, knob 4. Vedi *Morph di suono A / B e lock*.
- **Fermare i suoni.** Tieni premuto SEQ per circa mezzo secondo (pressione lunga) e ogni suono che sta ancora suonando si spegne subito e il sequencer si ferma (SOUNDS STOPPED). La pagina non cambia, e una pressione breve di SEQ cambia pagina come prima. Ti salva da un suono lungo e forte. Per questo SEQ non ha più la scheda di aiuto.
- **Alter.** Una piccola modifica a un suono: su SEL tieni un tasto traccia (tasti neri da 1 a 8) e gira il knob 4, oppure su GLO > VELOCITY tieni il tasto nero 8 e gira il knob 4 per alterare tutte e otto le tracce.
- **Mute e solo.** {r:FUNC + tasto nero da 1 a 8} mette in mute (di nuovo = unmute). {o:FILL + tasto nero da 1 a 8} mette in solo quella traccia (un altro tasto sposta il solo, lo stesso tasto lo termina). I solo non si salvano e finiscono quando si carica un preset. Non su ARP.
- **P-lock e chance.** Tieni un tasto bianco e gira un knob in una pagina della voce: quello step riceve un suo valore, tutti gli altri step conservano il suono. Durante la riproduzione lo senti alla prossima volta che lo step arriva. Per toglierne uno: tieni lo step, tieni SAVE, gira lo stesso knob. Una traccia conserva 3 knob con lock per pattern (lo schermo dice 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL quando non c'è più posto). Tieni uno step e gira SELECT: la sua chance, che scende dal 100 % a passi del 5 %, poi 1:2, 2:2, 1:3 ... 8:8. Mentre giri, la chance occupa tutto lo schermo (TRIG % e lo step), grande, per leggerla subito.
- **Catene.** Un pattern può avere il flag di passare al successivo quando finisce (dopo il pattern 8 viene l'1). Un flag conta solo su un pattern con note. Un preset con catene si carica suonando attraverso di esse (SONG ON); il knob 1 della pagina dei pattern di SEQ lo spegne e il pattern va in loop.
- **Modo song.** {r:FUNC + SEQ}, conferma con OCT+ (OCT- = indietro). Se non c'è ancora una song, si apre la schermata PATTERNS: i tasti bianchi da 1 a 16 aggiungono pattern, OCT- (oppure FUNC + un tasto bianco) toglie l'ultimo, OCT+ è OK. PLAY suona una battuta per pattern, in loop. Lo stesso gesto esce dal modo song. Nella **schermata SONG** (una riga per battuta) knob 1 = la battuta, knob 2 = il suo pattern, knob 3 = le ripetizioni (da x1 a x16, poi LOOP = finché non fermi); girare ALGORITHM sposta la battuta come il knob 1; i tasti bianchi scrivono un pattern nella battuta sul cursore e avanzano (acceso = il pattern ha note, spento = vuoto, quello della battuta sul cursore lampeggia); su PERFORM un riquadro viola che lampeggia dice PATTERN n = il pattern che la song suona alla fine di questa battuta (i tasti bianchi non fanno nulla in modo song); OCT+ aggiunge una riga dopo il cursore; OCT- oppure FILL (premuto e lasciato) cancella subito la riga (cancellata l'ultima battuta = la song è cancellata e il modo song finisce). {r:FUNC + ARP} cancella l'intera song.

### I pattern

Un **pattern** è un loop del sequencer: fino a 64 step per ognuna delle 8 tracce, con i loro accent, fill, p-lock e movimenti di knob registrati. Il banco 1 contiene i pattern da 1 a 16; il banco 2 contiene i pattern da 17 a 32 (beta: un progetto salvato conserva ancora solo i pattern da 1 a 16).

**I tasti dei pattern.** Tieni premuto FUNC e i tasti bianchi da 1 a 16 diventano i pattern da 1 a 16 (da 17 a 32 nel banco 2). {r:FUNC + SELECT} girato a destra o a sinistra cambia il banco; la barra in alto dice PATTERN BANK 1 / 2, rossa nel banco 2. Nella pagina dei pattern (SEQ, 2ª pressione) i tasti mostrano i pattern: un tasto spento è vuoto, una luce bassa ha note, un lampeggio lento è il pattern in riproduzione ora, un lampeggio veloce è il prossimo, in attesa della fine della battuta.

**Cambiare pattern.** Mentre la musica suona, il nuovo pattern parte alla fine della battuta, così la musica non si interrompe mai. Su PERFORM e nella pagina dei pattern i tasti bianchi scelgono il pattern successivo senza FUNC. In modo song decide la song e questi tasti non fanno nulla.

**Copiare, incollare, cancellare.** {r:FUNC + ACCENT} copia il pattern in cui sei, {r:FUNC + FILL} incolla la copia al suo posto (prima chiede), {r:FUNC + PLAY} lo cancella (prima chiede); tieni {r:FUNC + PLAY} premuto per 1 secondo e chiede CLEAR ALL PATTERNS? (dopo YES il sequencer va al pattern 1). Con un tasto nero da 1 a 8 tenuto premuto insieme, gli stessi tre gesti valgono solo per quella traccia.

**Copiare una traccia di un pattern.** Tieni {r:FUNC + ACCENT}, tieni un tasto traccia (tasti neri da 1 a 8) e premi un tasto bianco (un pattern): quella traccia di quel pattern viene copiata (lo schermo dice, per esempio, T3 P5 COPIED) e il modo copia-incolla parte come per un pattern intero. Un tasto bianco incolla poi solo quella traccia (step, accent, fill, spostamenti in ritardo, note, movimento e chance) in quel pattern; le altre tracce del pattern restano.

**Copia-incolla al volo.** {r:FUNC + ACCENT} avvia anche il modo copia-incolla: tutti i tasti dei pattern lampeggiano e lo schermo dice PRESS PATTERN TO PASTE. Premi un tasto di pattern e la copia finisce lì subito, senza domande. Per incollare in più pattern, tocca FUNC da solo prima di scegliere; SEQ esce dal modo. Funziona mentre la song suona.

**Non su tutte le pagine.** Su ARP, FUNC, ACCENT e FILL sono tasti di tastiera, e su PERFORM FUNC e FILL sono i tasti MUTE e SOLO, quindi queste combinazioni lì non funzionano.

#### Promemoria dei pattern

| PULSANTI | COSA FA |
|---|---|
| {r:FUNC + tasto bianco} | cambia pattern |
| {r:FUNC + SELECT} (gira) | banco 1 / 2 |
| {r:FUNC + ACCENT} | copia |
| {r:FUNC + FILL} | incolla (OCT+ = sì) |
| {r:FUNC + FILL} + tasto bianco | incolla lì subito |
| {r:FUNC + ACCENT}, tocca FUNC, tasti dei pattern | incolla in più posti (SEQ = esci) |
| {r:FUNC + ACCENT} tenuto + tasto bianco | quel pattern è la copia |
| {r:FUNC + PLAY} | cancella (OCT+ = sì) |
| {r:FUNC + PLAY} tenuto 1 s | cancella TUTTI i pattern (OCT+ = sì) |
| {r:FUNC + ACCENT} tenuto + tasto nero 1-8 tenuto + tasto bianco | copia quella traccia di quel pattern (poi i tasti bianchi la incollano) |
| {r:FUNC + tasto nero 1-8} tenuto + ACCENT / FILL / PLAY | quella traccia: copia suono / incolla / cancella pattern |
| Tasto bianco (PERFORM, pagina dei pattern) | pattern successivo |

### Copia e incolla tutto

Un solo gesto fa tutto: {r:FUNC + ACCENT} copia, {r:FUNC + FILL} incolla, {r:FUNC + PLAY} cancella. Ciò che il gesto tocca dipende da cosa tieni premuto in più: niente = tutto il pattern; un tasto traccia (tasti neri da 1 a 8) = quella traccia; EDIT o LFO = una pagina del suono di una traccia.

**Tutto il pattern.** {r:FUNC + ACCENT} copia il pattern in cui sei. {r:FUNC + FILL} lo incolla nel pattern in cui sei (chiede PASTE PATTERN?, OCT+ = sì). Per incollare subito in un altro, tieni {r:FUNC + FILL} e premi un tasto bianco (nessuna domanda). {r:FUNC + PLAY} cancella il pattern (chiede conferma); tenuto per 1 secondo chiede CLEAR ALL PATTERNS?.

**Un pattern come copia, e tante incollature.** Tieni {r:FUNC + ACCENT} e premi un tasto bianco: quel pattern è la copia. Dopo una copia lo schermo dice PRESS PATTERN TO PASTE: tutti i tasti pattern lampeggiano, premine uno e la copia arriva lì. Tocca FUNC da solo per restare nel modo e incollare più volte; SEQ (apre la pagina del sequencer) o qualunque altro pulsante lo chiude. Funziona mentre la musica suona e mentre suona la song.

**Gli step di una traccia in un pattern.** Tieni {r:FUNC + ACCENT}, tieni un tasto traccia e premi un tasto bianco: quella traccia di quel pattern viene copiata (lo schermo dice, per esempio, T3 P5 COPIED) con step, accenti, fill, spostamenti, note, motion e chance. Nel modo copia-incolla un tasto bianco incolla solo quella traccia in quel pattern; le altre tracce restano. {r:FUNC + tasto traccia tenuto, poi PLAY} cancella gli step di quella traccia nel pattern attuale (chiede CLEAR TRACK PATTERN?).

**Il suono di una traccia.** {r:FUNC + tasto traccia tenuto, poi ACCENT} copia il suono (tutte le pagine, non gli step). Scegli l'altra traccia e {r:FUNC + il suo tasto tenuto, poi FILL} incolla il suono, con mute, volume e pan, senza domande (la traccia non viene silenziata).

**Una pagina di un suono.** Su una pagina del suono tieni EDIT o LFO e premi {r:FUNC + ACCENT} (copia), {r:FUNC + FILL} (incolla nella traccia selezionata, stessa pagina) o {r:FUNC + PLAY} (torna ai valori di accensione, senza domande). Solo sulle pagine con valori di traccia (non GLO, HOME, SEQ).

**Non ovunque, e annulla.** Su ARP, FUNC, ACCENT e FILL sono tasti della tastiera, e su PERFORM e sulla pagina dei pattern FUNC e FILL sono i tasti MUTE e SOLO: lì queste combinazioni non funzionano. GLO + ACCENT annulla e GLO + FILL ripete, su ogni pagina: un incolla o una cancellazione non voluta si può annullare.

#### Promemoria di copia e incolla

| PULSANTI | COSA FA |
|---|---|
| {r:FUNC + ACCENT} | copia il pattern |
| {r:FUNC + FILL} | incolla (PASTE PATTERN?, OCT+ = sì) |
| {r:FUNC + FILL} tenuto + tasto bianco | incolla in quel pattern subito |
| {r:FUNC + ACCENT}, tocca FUNC, tasti pattern | incolla in molti posti (SEQ = esci) |
| {r:FUNC + ACCENT} tenuto + tasto bianco | quel pattern è la copia |
| {r:FUNC + PLAY} | cancella il pattern (OCT+ = sì) |
| {r:FUNC + PLAY} tenuto 1 s | cancella TUTTI i pattern (OCT+ = sì) |
| {r:FUNC + ACCENT} tenuto + tasto traccia tenuto + tasto bianco | copia quella traccia di quel pattern (poi i tasti bianchi la incollano) |
| {r:FUNC + tasto traccia} tenuto, poi PLAY | cancella gli step di quella traccia |
| {r:FUNC + tasto traccia} tenuto, poi ACCENT | copia il suono di quella traccia |
| {r:FUNC + altro tasto traccia} tenuto, poi FILL | incolla il suono in quella traccia |
| {r:FUNC + EDIT o LFO} tenuto, poi ACCENT / FILL / PLAY | copia / incolla / azzera questa pagina del suono della traccia |
| {r:FUNC + EDIT} toccato | DELETE AUTOMATION? (il motion della traccia) |
| GLO + ACCENT / GLO + FILL | annulla / ripeti |

### Casuale e alter

Due modi per trovare suoni nuovi. Il casuale (RANDOM) dà a una traccia un suono tutto nuovo; l'ALTER sposta un suono solo un po' (circa il 6 % di ogni intervallo).

**Casuale, una traccia.** Su SEL (la pagina PITCH MOD) premi {r:FUNC + knob 4} (il pulsante viola, RNDM): la traccia selezionata riceve un nuovo suono casuale. Cambiano solo le 21 impostazioni del suono: livello, pan e send restano, e il casuale non arriva mai alla distorsione massima (più il livello della traccia è sopra quello di fabbrica, più si abbassa questo tetto). Con il sequencer fermo senti il suono nuovo. Il knob 4 da solo mostra solo un promemoria.

**Casuale, tutte le 8 tracce.** Su GLO > VELOCITY premi {o:FILL + knob 4} (il pulsante RANDOM ALL, un rombo; il RANDOM singolo su SEL è rotondo): tutte le 8 tracce ricevono un suono nuovo, con la stessa sicurezza (livello e pan restano, la distorsione mai al massimo). Il knob 4 da solo mostra solo un promemoria.

**Alter, una traccia.** Su SEL tieni un tasto traccia (tasti neri da 1 a 8) e gira il knob 4: una piccola modifica al suono di quella traccia (circa il 6 % di ogni intervallo; livello, pan, send e scelte restano). Finché tieni il tasto, il pulsante viola dice ALTR invece di RNDM. Con il sequencer fermo senti il suono alterato; mentre il pattern suona lo senti nel pattern.

**Alter, tutte le 8 tracce.** Su GLO > VELOCITY tieni il tasto nero 8 (traccia 8) e gira il knob 4: una piccola modifica a tutti gli 8 suoni (il pulsante dice ALTR, e non suona nulla).

**Quale usare.** Usa il casuale per trovare qualcosa di nuovo, l'alter per rifinire un suono che ti piace già.

#### Promemoria del casuale e dell'alter

| PULSANTI | COSA FA |
|---|---|
| {r:SEL}, poi {r:FUNC + knob 4} | suono casuale, questa traccia |
| {r:GLO}, poi {o:FILL + knob 4} | suono casuale, tutte le 8 tracce |
| SEL, tieni un tasto traccia (nero 1-8) + knob 4 | ALTER: una piccola modifica, quella traccia |
| GLO, tieni il tasto nero 8 + knob 4 | ALTER: una piccola modifica, tutte le 8 tracce |
| knob 4 da solo | solo un promemoria |
### Morph di suono A / B e lock

Ogni traccia conserva **due suoni, A e B**, e un solo cursore fonde tutte e otto le tracce tra i due: all'estremo sinistro senti A, all'estremo destro senti B, e in mezzo una fusione morbida.

**Il cursore.** Sulla pagina PERFORM gira il knob ALGORITHM; sulla pagina dei pattern (SEQ, 2ª pressione) gira il knob SELECT. In ogni altra pagina tieni premuto ACCENT e gira ALGORITHM. La pagina PERFORM lo mostra anche come cursore SOUND MORPH sotto il numero del pattern. Nelle altre pagine la riga in alto mostra il cursore e la batteria; tieni premuto FUNC per vedere il pattern, il banco e la traccia.

**La barra A / B.** Nell'header il cursore è una barra spessa che parte sempre dal centro: il riempimento blu va dal centro a sinistra (più A) o a destra (più B), un segnalino mostra dove finisce, e una grande A e una grande B stanno ai due lati (il lato che suona è la lettera luminosa). Mentre il sequencer suona la barra pulsa con il tempo. Segue la velocità con cui giri: girato piano si muove di 1 valore a scatto (controllo fine), girato in fretta accelera, così attraversi tutta la barra in pochi scatti.

**Fai il tuo suono B.** Porta il cursore all'estremo destro e modifica. Se il cursore è su uno dei due suoni, cambi quel suono. In qualsiasi altro punto, il più vecchio dei due suoni si sposta dove si trova il cursore, e gli altri knob della traccia conservano ciò che senti, così niente salta. LEVEL, PAN e i SENDS non vengono fusi, e un'impostazione a scelta (una forma d'onda, per esempio) cambia a metà.

**A / B IDENTICAL, ALTER B?** Se muovi il cursore mentre il suono B è ancora uguale al suono A su ogni traccia, l'FM-1 chiede **ALTER B?** (lo schermo dice A / B IDENTICAL), così B non resta per errore una copia di A. OCT+ = sì: il suono B di tutte e otto le tracce riceve una piccola variazione (della stessa dimensione di ALTER: circa il 6 % di ogni range; level, pan, send e le scelte restano come sono), il suono A e il cursore restano dove sono, così puoi fare subito il morph. OCT- (o HOME) = no: il cursore si muove comunque. La domanda arriva ogni volta che muovi il cursore mentre A e B sono uguali, ma dopo che è arrivata aspetta 15 secondi prima di poter arrivare di nuovo, qualunque sia la tua risposta. Se anche una sola impostazione di una sola traccia in B è diversa da A, la domanda non arriva. Il MIDI CC 115 non chiede mai.

**Blocca una traccia.** Sulla pagina NOISE FILTER (pulsante LFO) il knob 4 è il lock della traccia selezionata: gira a destra per OPEN, poi A, poi B (gira a sinistra per tornare indietro; ENV tenuto + giro = OPEN). Una traccia bloccata ignora il cursore e suona il suo A o il suo B, e ciò che modifichi va solo a quel suono. Le altre tracce continuano a seguire il cursore. Il lock si salva con ogni pattern, quindi cambiando pattern arrivano subito i lock del nuovo pattern. Cancellare un pattern ne cancella i lock.

**Salvataggio.** Entrambi i suoni si salvano con il progetto, con l'autosave, con i backup e con ogni preset SAVE AS. I lock non fanno parte di un preset SAVE AS. I vecchi progetti e preset si caricano com'erano.

### Modo di registrazione e sequencer

Ci sono due modi per mettere le note in un pattern: l'**inserimento step** (metti gli step uno a uno, la musica può essere ferma o in riproduzione) e la **registrazione dal vivo** (suoni i tasti e giri i knob mentre il pattern gira). Questa parte è lo step sequencer. La registrazione dal vivo segue più sotto.

#### Lo step sequencer

Il sequencer ha 16 pattern per progetto, più un secondo banco di 16 (pattern da 17 a 32, in beta: {r:FUNC + SELECT} cambia il banco, la barra in alto dice PATTERN BANK 1 / 2; un progetto salvato conserva ancora solo i pattern 1-16). Ogni pattern ha 8 tracce, e ogni traccia ha fino a 64 step. I tasti bianchi da 1 a 16 sono i 16 step della pagina che vedi; i tasti neri da 1 a 8 sono le tracce.

| Vuoi | Fai |
|---|---|
| Scegliere una traccia | Tasto nero da 1 a 8 (suona anche la traccia). Nella pagina SEQ anche SELECT sceglie la traccia (da 1 a 8, poi AC = l'accent globale). Nella pagina ARP SELECT sceglie la voce. |
| Mettere o togliere uno step | Tasto bianco. |
| Rendere forte uno step (**accent**) | Tieni il tasto bianco e premi ACCENT (di nuovo = spento). Oppure tieni prima ACCENT, poi premi i tasti bianchi. Accent = blu scuro. |
| Fare di uno step un **fill** | Tieni il tasto bianco e premi FILL (di nuovo = spento). Oppure tieni prima FILL, poi premi i tasti bianchi. Fill = giallo, accent e fill insieme = verde (rosso in Grigiotonic). Uno step con fill suona più volte dentro il suo step; GLO > FILL RATE dice quante (2x, 4x o 8x; quattro volte se non cambi). |
| Dare a uno step una **chance** | Tieni il tasto bianco e gira SELECT: dal 100 % in giù a passi del 5 %, poi 1:2, 2:2, 1:3 ... 8:8. |
| Dare a uno step un suo valore del suono (**p-lock**) | Tieni il tasto bianco e gira un knob in una pagina del suono. Vedi Registrazione dal vivo qui sotto per la spiegazione completa. |
| Cambiare la lunghezza del pattern | Pagina SEQ, knob 1 = FIXED LEN (8, 16, 32 o 64 step), knob 3 = FREE LEN (qualsiasi lunghezza da 1 a 64). |
| Vedere gli altri step | ALGORITHM gira le pagine di step (1-16, 17-32 ...). La pagina appare grande sul terzo knob per un attimo. Con AUTOSCROLL acceso la pagina segue lo step in riproduzione (ALGORITHM allora non fa nulla). Una pagina che il pattern non ha non viene mai mostrata. |
| Far oscillare il groove | Pagina SEQ, knob 4 = SWING (0 = dritto, 100 = un forte shuffle). Lo swing è globale di default: un solo valore per tutti i pattern (porta l'impostazione GLO SWING su PER PATTERN per dare a ogni pattern il suo). GLOBAL > SWING è lo stesso controllo. |
| Cambiare la lunghezza dello step | GLO > QUANTIZATION: la griglia del pattern, da 1/8 a 1/32. Una griglia più fine vuol dire step più corti. |
| Cambiare pattern | {r:FUNC + tasto bianco da 1 a 16}: durante la riproduzione cambia alla fine della battuta. |
| Copiare, incollare, cancellare | {r:FUNC + ACCENT} copia, {r:FUNC + FILL} incolla, {r:FUNC + PLAY} cancella. Con in più un tasto nero tenuto, solo quella traccia. Vedi il capitolo 4, I pattern. |
| Suonare una traccia come una tastiera | La pagina ARP: ogni tasto suona la voce selezionata. Con REC + PLAY i tasti registrano il colpo e la sua nota (vedi Registrazione dal vivo). |

Sui tasti illuminati: i tasti bianchi mostrano gli step della traccia selezionata e lo step in riproduzione si inverte; le luci sono spiegate alla fine del capitolo 4.

#### Registrazione dal vivo

La registrazione dal vivo scrive ciò che suoni mentre il pattern gira: i trig dei tasti neri e i movimenti dei knob.

1. Premi **REC**. Lo schermo dice RECORD ON: KEYS + KNOBS (REC di nuovo: RECORD OFF).
2. Premi **PLAY**. Non si scrive nulla finché il sequencer è fermo. {r:FUNC + REC} durante la riproduzione accende subito la registrazione.
3. Suona. Ogni tasto nero da 1 a 8 scrive un trig della sua traccia, e ogni knob del suono che giri viene registrato come automazione, nel pattern che sta suonando. Funziona in ogni pagina tranne PERFORM e la pagina dei pattern, dove i tasti neri sono pulsanti di mute.

La registrazione aggiunge soltanto: un trig che suoni viene messo, ma nessun trig esistente viene tolto. Per togliere step premi i loro tasti bianchi; {r:FUNC + PLAY} cancella il pattern.

**Quantized e unquantized.** {r:FUNC + REC} passa dall'uno all'altro (lo schermo dice QUANTIZED REC o UNQUANTIZED REC).

| | QUANTIZED REC (default) | UNQUANTIZED REC |
|---|---|---|
| Dove va il trig | Sullo step più vicino: se colpisci meno di mezzo step prima del successivo, va sullo step successivo. La lunghezza dello step è GLO > QUANTIZATION. | Sullo step che sta suonando quando colpisci. |
| Tempo | Esattamente sullo step. | Lo step resta sulla griglia, ma ricorda quanto in ritardo dentro lo step hai colpito, e lo suona con quel ritardo. Un colpo in ritardo di meno dell'1,5 % circa di uno step resta sulla griglia. Si ricordano fino a 96 colpi così. |
| Luce REC | Fissa da fermo, lampeggiante a tempo durante la riproduzione. | Due lampeggi veloci poi uno lento, di continuo. |

**Accent.** Tieni ENV e colpisci un tasto nero: quello step viene registrato con un accent. (Anche il tasto suona forte.)

**La pagina ARP.** Ogni tasto suona la voce selezionata a una certa altezza (i tasti C sono l'altezza propria della voce), e il suono suona con la sua propria durata. Con REC + PLAY il tasto registra il trig e la sua nota (NOTE +3 compare sullo schermo), ma non la durata: lo step suona con la lunghezza propria del suono. Le note si conservano per i pattern da 1 a 16, una nota per traccia per step.

**Automazione: registrare un knob.** Gira un knob del suono di una pagina della voce mentre registri e suoni:

- Gli step su cui lo giri ricevono il suo valore. Una pausa fino a 4 step tra due step scritti viene riempita con una linea retta, così una lenta variazione non ha buchi. Gli step che non hai toccato conservano ciò che avevano.
- Mentre giri, senti il knob. Al giro successivo senti i valori registrati; il knob si muove tra gli step in modo morbido.
- Se giri il knob mentre suoni ma non registri, il tuo valore vince per un passaggio e la registrazione resta.
- **Limite: 3 knob per traccia in ogni pattern.** Lo schermo dice 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK quando giri un quarto. MOTION FULL vuol dire che tutto il progetto non ha più posto per altro. La chance di uno step non conta nei 3.

**Automazione o p-lock?** Sono la stessa cosa conservata nello stesso posto e condividono gli stessi 3 knob per traccia e pattern. Un **p-lock** è un solo step: tieni un tasto bianco e gira un knob (in riproduzione o da fermo), e solo quello step riceve il valore. L'**automazione** è un movimento registrato su molti step.

| Vuoi | Fai |
|---|---|
| Registrazione accesa, poi suonare | REC, poi PLAY |
| Registrazione accesa durante la riproduzione | {r:FUNC + REC} |
| Quantized / unquantized | {r:FUNC + REC} di nuovo |
| Registrare un trig | Tasto nero da 1 a 8 (ARP: qualsiasi tasto, con la sua nota) |
| Registrare un accent | Tieni ENV, tasto nero |
| Registrare un knob | Gira un knob del suono |
| P-lock di uno step | Tieni il tasto bianco, gira un knob |
| Dimenticare i movimenti registrati e i lock di un knob in questo pattern | SAVE tenuto, gira quel knob |
| Togliere il lock di un knob di uno step | Tieni lo step, tieni SAVE, gira lo stesso knob |
| Cancellare i p-lock e i movimenti registrati della traccia selezionata nel pattern in riproduzione | {r:FUNC + EDIT}, premuto da solo (chiede conferma) |
| Mettere la chance di uno step | Tieni il tasto bianco, gira SELECT |

### Modo song

Il modo song suona i tuoi pattern in un ordine scelto, una battuta dopo l'altra. Una song è una lista di **battute**: ogni battuta dice quale pattern suona e quante volte (da x1 a x16, o LOOP). Una song ha fino a 192 battute e si salva con il progetto (usa la memoria del progetto, vedi GLO > MEMORY).

#### Entrare e uscire dal modo song

| Vuoi | Fai |
|---|---|
| Entrare nel modo song | **Ferma** prima la musica (altrimenti lo schermo dice STOP FIRST). {r:FUNC + SEQ}, poi **OCT+** per confermare (OCT- o HOME annulla). |
| ... se la song ha già delle battute | Si apre la schermata SONG e la song parte dalla battuta 1. |
| ... se non c'è ancora una song | Si apre la **schermata PATTERNS**: i tasti bianchi da 1 a 16 aggiungono pattern alla song, uno dopo l'altro (lo stesso pattern quante volte vuoi). OCT- toglie l'ultimo (se non ne restano: annulla). **OCT+** crea la song: una battuta per pattern, e sei sulla schermata SONG. Poi PLAY. |
| Uscire dal modo song | {r:FUNC + SEQ} di nuovo, **OCT+** per confermare (EXIT SONG MODE?). La musica si ferma e sei di nuovo sui pattern. |
| Cancellare l'intera song | {r:FUNC + ARP}, OCT+ = sì (DELETE SONG?). Il modo song finisce. Senza song lo schermo dice NO SONG YET. |

#### La schermata SONG: modificare la song

La schermata SONG mostra cinque battute alla volta, una riga per battuta: il numero della battuta, il pattern (P1, P2 ...) e la ripetizione (x2 ... o LOOP). La riga dopo l'ultima battuta dice END. Ha una sola pagina di knob:

| Knob | Che cosa fa |
|---|---|
| **1 BAR** | Sposta il cursore su una battuta. |
| **2 PATTERN** | Il pattern della battuta sul cursore (una battuta su END diventa una nuova battuta). |
| **3 REPEAT** | Quante volte suona la battuta: da x1 a x16, poi **LOOP**: la battuta suona ancora e ancora finché non fermi, e la song non passa mai alla battuta successiva. |
| **ALGORITHM** (gira) | Sposta il cursore su una battuta, come il knob 1 (si ferma alla battuta 1 e a END, non fa il giro). |

| Vuoi | Fai |
|---|---|
| Scrivere un pattern nella battuta | Tasto bianco da 1 a 16 = pattern da 1 a 16 in ogni traccia della battuta sul cursore, e il cursore passa alla battuta successiva. Sulla riga END aggiunge una battuta. Così puoi scrivere un'intera song premendo tasti bianchi. |
| Cancellare una battuta | Premi **OCT-**, oppure premi **FILL** e rilascialo: la battuta sul cursore viene cancellata subito (senza domanda). Cancellata l'ultima battuta = la song è cancellata e il modo song finisce. |
| Aggiungere una battuta | **OCT+**: una nuova riga subito dopo il cursore, con gli stessi pattern della riga che la precede (una riga LOOP viene copiata come riga normale), e il cursore si sposta su di essa. Sulla riga END aggiunge una riga in fondo. Una song piena (192 battute) dice SONG FULL. In questa schermata OCT- / OCT+ non cambiano l'ottava. |
| Vedere quali pattern sono pieni | I 16 tasti bianchi mostrano i pattern: **acceso** = il pattern ha note, **spento** = vuoto, e il pattern della battuta sul cursore **lampeggia**. |
| Ascoltare un pattern | I tasti neri da 1 a 8 suonano la loro traccia (e registrano con REC + PLAY, come su HOME). Non modificano la song. |
| Tornare alla schermata SONG da un'altra pagina | {o:FILL + SEQ}. (Fuori dal modo song: NOT IN SONG MODE.) |
| Cambiare il pattern mentre la song suona | Non si può: in modo song decide la song ({r:FUNC + tasto bianco} non fa nulla, e nemmeno i tasti bianchi su PERFORM, sulla pagina dei pattern e sul mixer GLO). Modifica invece la battuta. |

#### Suonare la song

- **PLAY** parte dalla battuta sul cursore (dalla battuta 1 se il cursore è su END). Una battuta con ripetizione suona quel numero di volte. Dopo l'ultima battuta la song riparte dalla battuta 1. Durante la riproduzione la barra in alto mostra il numero della battuta.
- **SONG ON / OFF.** Nella pagina dei pattern (SEQ, 2ª pressione) il knob 1 è SONG ON / OFF. OFF sospende l'avanzamento: la battuta che suona va in loop. ON: la song va avanti.
- **PERFORM in modo song** (HOME, 2ª pressione): il numero grande è il pattern che suona ora, e un riquadro viola che lampeggia dice **PATTERN n**: il pattern che la song suona alla fine di questa battuta (la battuta successiva; la stessa battuta di nuovo con una ripetizione, LOOP o SONG OFF; la battuta 1 dopo l'ultima battuta). Il riquadro compare solo quando quel pattern è diverso da quello che suona, e non da fermo né durante la registrazione. I tasti bianchi lì non fanno nulla.
- I pattern dentro le battute suonano così come sono: pagine di step, lunghezze, p-lock e automazione di ogni pattern si sentono. Copia e incolla dei pattern funzionano mentre la song suona (vedi Copia-incolla al volo).
- La schermata SONG non mostra la casella del valore: la cella che giri viene solo evidenziata.

#### Promemoria del modo song

| COSA | PULSANTI |
|---|---|
| **MODO SONG: ENTRA** | {r:FUNC + SEQ} (poi OCT+ = sì) |
| **MODO SONG: ESCI** | {r:FUNC + SEQ} di nuovo (poi OCT+ = sì) |
| **MODO SONG: MODIFICA** | {o:FILL + SEQ} |
| **IN MODIFICA SONG: AGGIUNGI UNA RIGA** | **OCT+** |
| **IN MODIFICA SONG: CANCELLA UNA RIGA** | **OCT-** |
| **MODO SONG: CANCELLA LA SONG** | {r:FUNC + ARP} (poi OCT+ = sì) |

## 5. Preset e salvataggio

**I preset funzionano nei due sensi.** L'FM-1 carica preset `.mtpreset` da **Patternarium** e da **Microtonic**, e i preset che crei sull'FM1 TONIC si possono esportare di nuovo in `.mtpreset` e usare nel **Microtonic VST**. È stato provato: i preset esportati si aprono e suonano in Microtonic. Il suono è molto, molto vicino all'originale, non identico. Importazione ed esportazione sono nella pagina web (la pagina di backup: "Restore my presets" e "Export my presets as .mtpreset"). La song e le note di un posto non fanno parte di un `.mtpreset`. Ciò che FM1 TONIC ha aggiunto (note ARP, colpi in ritardo, cut e send di traccia, compressore, reverb, delay, mute) non ha posto in un `.mtpreset` e viene lasciato fuori.

Gira **PRESETS** tra i 30 posti: 01 e 02 sono preset dimostrativi, da 03 a 30 sono tuoi (un posto vuoto si carica con dei suoni e senza pattern: da 03 a 08 hanno suoni propri, 09 suona come 01, 10 come 02, e così via a rotazione). Prima viene una domanda: OCT+ lo carica, OCT- tiene il tuo suono. Il caricamento viene rifiutato durante la riproduzione.

### Salvare

- **SAVE** mostra UNA sola schermata, SAVE HERE?: il numero del posto e il nome del progetto. **SELECT** sceglie un altro posto (da 1 a 30; l'ambra mostra chi verrebbe sostituito, oppure EMPTY PLACE). **ALGORITHM** crea un altro nome inventato (con NAME PROJECTS su MANUAL apre l'editor delle lettere). **OCT+** salva, **OCT-** annulla, HOME esce. Se dall'accensione non è stato caricato nulla, SAVE parte dal primo posto vuoto con un nome inventato.
- {r:FUNC + SAVE} salva rapidamente nel posto caricato senza chiedere uno slot, anche durante la riproduzione. Un posto vuoto si salva subito come UNTITLED 01, 02 ...; uno pieno chiede OVERWRITE SLOT? (OCT+ sì).
- {r:FUNC + HOME} rinomina il progetto caricato (ALGORITHM = un altro nome, OCT+ salva, OCT- o HOME annulla). Con NAME PROJECTS su MANUAL (impostazioni GLO) la schermata del nome diventa un editor di lettere: il knob 4 scorre i caratteri, OCT+ (lo schermo dice OK) prende la lettera, OCT- cancella l'ultima, poi premi SAVE (8 lettere al massimo; lo schermo mostra PRESS SAVE e TURN KNOB 4 in lettere grandi).
- **Che cosa viene salvato.** Con AUTOSAVE su ON, il tuo progetto di lavoro viene salvato da solo 4 secondi dopo che smetti di toccare, tranne il compressore, il reverb e il delay: questi si conservano solo con SAVE, dentro il preset. PERFORM parte sempre pulito all'accensione (D/W 0 %, master low cut 20 Hz, ALL FX acceso). AUTOSAVE è SPENTO di fabbrica: premi SAVE (o FUNC + SAVE) per tenere i tuoi pattern. I settings si salvano comunque da soli, e così anche il suono, i due suoni A / B e il cursore (un momento dopo che li cambi), quindi un'interruzione di corrente non li perde: solo i pattern aspettano SAVE. Metti AUTOSAVE su ON in GLO > SETTINGS se vuoi che il progetto si salvi da solo. Settings di fabbrica: clock out e notes out off, canale MIDI del Tonic 10, canale MIDI remoto off, CC mode off (CC CH BASE 1-8), output LOUD, USB audio follows knob, 4/4 LED on, tema GRIGIOTONIC (grigio; TONIC è quello blu scuro), zoom knob yes, name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. Un'unità nuova o un FACTORY RESET li riceve; un'unità che ha già un progetto salvato tiene i propri settings.

**Backup, ripristino e cancellazione (pagina web).** *Back up my presets* scarica uno zip con un file per posto, da `01_nome.tnp` a `30_nome.tnp`; la canzone, i movimenti dei knob registrati e le note ARP di un posto stanno nello stesso file, quindi un posto è sempre un file. *Restore my presets* prende quello zip, singoli file `.tnp` o file `.mtpreset` e scrive ognuno nel posto indicato dal nome del file (o nel primo posto vuoto); un file senza parte di canzone cancella anche la vecchia canzone e le note di quel posto. I numeri da 31 a 40 dei vecchi backup vengono saltati con un messaggio. *Clear all places* svuota i posti da 1 a 30 e funziona solo dopo aver scaricato un backup. Premi prima STOP sull'FM-1: rifiuta mentre suona.

#### Promemoria del salvataggio

| COSA | PULSANTI |
|---|---|
| **SALVA (chiede SAVE HERE?)** | **SAVE** |
| **IN SAVE HERE?: ALTRO POSTO** | **SELECT** |
| **IN SAVE HERE?: ALTRO NOME** | **ALGORITHM** |
| **IN SAVE HERE?: SALVA** | **OCT+** |
| **IN SAVE HERE?: ANNULLA** | **OCT-** (o **HOME**) |
| **SALVATAGGIO RAPIDO (posto caricato)** | {r:FUNC + SAVE} |
| **RINOMINA IL PROGETTO** | {r:FUNC + HOME} |
| **CARICA UN POSTO** | manopola **PRESETS**, poi **OCT+** |

## 6. Luci, MIDI e USB

- **Luci.** PLAY si accende a ogni 4º step (rosso durante la registrazione). REC: spento quando non registra; fisso da fermo (quantized) e lampeggiante a tempo durante la riproduzione; due lampeggi veloci e uno lento per unquantized. Il pulsante della pagina attuale è acceso. I tasti bianchi mostrano gli step della traccia selezionata (lo step in riproduzione si inverte); 1, 5, 9 e 13 possono brillare appena (GLO > 4/4 LED). Tasti neri da 1 a 8: la traccia selezionata è luminosa (lampeggia se è in mute), le tracce con note sono fioche e, durante la riproduzione, il tasto di una traccia lampeggia a ogni suo colpo (non su ARP, PERFORM, la pagina dei pattern e il mixer di GLO, dove i tasti neri mostrano mute e solo e restano fissi). Con FUNC tenuto i tasti mostrano quali pattern e quali tracce hanno note; il tasto del pattern in riproduzione lampeggia lentamente, quello di una traccia in mute più in fretta e quello di una traccia in solo il più in fretta (a tempo di orologio, così restano regolari qualunque cosa faccia lo schermo). Nella schermata SONG i tasti bianchi mostrano i pattern (vedi Modo song).
- **Batteria.** L'angolo in alto a destra dello schermo mostra la batteria in tre livelli: 3 segmenti verdi = piena, 2 ambra, 1 = un segmento rosso che lampeggia (quasi scarica); 3 segmenti blu = alimentata via USB. Il livello scende subito e risale solo dopo essere rimasto più alto per 3 secondi. Quando scende al livello 1 compare un messaggio a schermo intero **LOW BATTERY (PLUG YOUR DEVICE)**: collega l'alimentazione, oppure premi **HOME** per chiuderlo. La musica continua sotto, e finché non premi HOME tasti, pulsanti e knob non vengono ascoltati. Ritorna solo dopo che la batteria è stata di nuovo più alta (o su USB) e scende ancora al livello 1.
- **MIDI.** Via USB o dal TRS MIDI IN, il canale 10 di default suona le voci con le note di batteria General MIDI nell'ordine delle voci: 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (velocity = volume). Un clock in ingresso viene seguito; Start, Stop e Continue comandano il pattern. Impostazioni GLO: TONIC MIDI CH (oppure OFF), REMOTE MIDI CH (oppure OFF, vedi sotto), CC MODE e CC CH BASE (control change, vedi sotto), CLOCK OUT (clock e start / stop), NOTES OUT (il pattern come note).
- **Pannello remoto.** GLO > REMOTE MIDI CH (OFF di default) fa sì che un secondo canale MIDI suoni i tasti propri dell'FM-1. I 27 tasti del pannello sono le 27 note da F3 a G5 (note MIDI da 53 a 79, il do centrale = 60), disposte come una tastiera di pianoforte: il primo tasto, F3, è la nota 53, l'ultimo, G5, è la nota 79. Un note on preme il tasto, un note off lo lascia, quindi una nota lunga tiene il tasto premuto. Tutto ciò che fa un tasto sul pannello funziona allo stesso modo: i tasti neri da 1 a 8 selezionano o mettono in mute le tracce, i tasti bianchi da 1 a 16 sono gli step o i pattern, e i tasti neri 9, 10 e 11 sono ACCENT (nota 73), FILL (nota 75) e FUNC (nota 78; rispondono anche alle note 96, 95 e 94, vedi Pannello remoto: pulsanti e knob). Un accordo va bene in qualunque ordine di note: ACCENT, FILL e FUNC vengono sempre applicati per primi, quindi FUNC + ACCENT + un tasto bianco funziona quando le tre note arrivano insieme. All Notes Off (controller 123) lascia ogni tasto. Le note sul canale remoto non suonano le voci; dagli un canale diverso da TONIC MIDI CH. Le note fuori da 53 a 79 vengono ignorate.

| Tasto | Note |
| --- | --- |
| Tasti bianchi da 1 a 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Tasti neri da 1 a 8 (tracce) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Tasto nero 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control changes (CC)

Un control change gira un knob dall'esterno: il numero CC è il **parametro** (gli stessi numeri per ogni traccia) e la **traccia** si sceglie in uno di due modi. GLO > **CC MODE** decide (OFF di default: nulla reagisce ai CC finché non lo accendi):

| CC MODE | Che cosa fa |
| --- | --- |
| OFF | Ogni control change viene ignorato. |
| SELECTED | Un CC sul canale del Tonic (TONIC MIDI CH) muove il parametro della traccia **selezionata**. |
| CHANNELS | Un blocco di 8 canali, uno per traccia: il primo canale di GLO > **CC CH BASE** è la traccia 1, il successivo la traccia 2, e così via (base 1 = canali 1-8). Qualsiasi traccia si può muovere in qualsiasi momento, senza doverla selezionare prima. |
| BOTH | Tutti e due insieme. Se il canale del Tonic è dentro il blocco, su quel canale vince il blocco. |

Le note continuano a suonare le voci su TONIC MIDI CH e il pannello remoto tiene il suo canale, quindi dai al blocco canali che quei due non usano (il blocco di default 1-8 lascia liberi 10 e 11). Un CC muove il valore come il knob, quindi lo schermo, SAVE e l'autosave lo seguono; non apre il quadrante grande, non blocca uno step e non viene registrato. Un CC 0-127 è lo 0-127 del knob; un interruttore a tre posizioni (forma d'onda, modo del filtro, modo dell'envelope) divide l'intervallo in tre. Nell'engine CLASSIC gli extra (low cut, high cut, reverb send, delay send, chorus send) ignorano i CC come i loro knob in grigio.

**CC per parametro** (gli stessi numeri per tutte le tracce):

| CC | Parametro | CC | Parametro |
| --- | --- | --- | --- |
| 7 | LEVEL | 29 | NOISE FILTER FREQ |
| 10 | PAN | 30 | NOISE ENV MODE |
| 20 | OSC WAVE | 31 | NOISE ENV ATTACK |
| 21 | OSC FREQ | 102 | NOISE ENV DECAY |
| 22 | OSC ATTACK | 103 | MIX |
| 23 | OSC DECAY | 104 | DIST |
| 24 | PITCH MOD SHAPE | 105 | EQ FREQ |
| 25 | PITCH MOD AMOUNT | 106 | EQ GAIN |
| 26 | PITCH MOD RATE | 107 | VELOCITY OSC |
| 27 | NOISE FILTER MODE | 108 | VELOCITY NOISE |
| 28 | NOISE FILTER Q | 109 | VELOCITY PITCH MOD |
| 110 | LOW CUT | 112 | REVERB SEND |
| 111 | HIGH CUT | 113 | DELAY SEND |
| 114 | CHORUS SEND | 115 | A / B SLIDER (tutto il kit) |

CC 115 è il cursore del morph di suono A / B (0 = A, 127 = B). È un solo cursore per le otto tracce, quindi funziona su qualsiasi traccia o canale che la modalità CC accetta, e il suono scivola verso il nuovo punto, così un controller a scatti non produce rumore a gradini.

### Pannello remoto: pulsanti e knob (CC e note per pulsante e knob)

Il pannello remoto (GLO > REMOTE MIDI CH) ha anche i **14 pulsanti** e i **7 knob** dell'FM-1, così un controller con pad e knob può premere e girare tutto. Questi messaggi si ascoltano **solo sul canale remoto**, e solo quando REMOTE MIDI CH non è su OFF. Non hanno bisogno di CC MODE. Premere un pad è esattamente premere il pulsante: un tocco, un pulsante tenuto e ogni combinazione di pulsanti funzionano come sul pannello (tieni un pad e premi un tasto, FUNC + un pulsante, e così via), e un pulsante premuto da un pad cambia pagina come quello vero. Tornano anche le luci: mentre il canale remoto è attivo, l'FM-1 invia un note on (acceso) o un note off (spento) per ogni luce di pulsante che cambia, sulla stessa nota del pad, così un controller che accende i suoi pad dal MIDI mostra quale pulsante è acceso e quale lampeggia.

**Note e CC per pulsante** (note on o CC 64-127 = premuto, note off o CC 0-63 = rilasciato):

| Pulsante | Nota | CC | Pulsante | Nota | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT e FILL** sono i tasti neri 11, 9 e 10 del pannello, quindi si possono premere in tre modi:

| Tasto | Nota (un tasto del pannello) | Nota | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

Le note e i CC da 94 a 96 sono nell'ordine ACCENT, FILL, FUNC dall'alto. Le luci di ACCENT, FILL e FUNC si spengono sulle note 96, 95 e 94.

**CC per knob** (i knob non hanno un valore proprio: li gira un controller):

| Knob | CC assoluto (0-127) | CC relativo |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Assoluto.** Invia il knob di un controller così com'è (0-127). Il primo valore dice solo all'FM-1 dove si trova il knob, così nulla salta all'accensione; poi ogni cambio del valore è una girata del knob dell'FM-1. K1-K4 si muovono di un passo per ogni passo del controller, quindi un giro completo di un knob del controller percorre tutto il range 0-127 di un knob dell'FM-1. SELECT, ALGORITHM e PRESET scelgono tra poche cose, quindi servono 4 passi del controller per un clic.
- **Relativo.** Il controller invia 64 per nessuna girata, 65 per un clic a destra, 63 per un clic a sinistra (il modo chiamato Relative #1 nei controller Arturia). Usalo se vuoi che il knob non abbia fine corsa.
- I knob funzionano su ogni pagina e in ogni domanda, come quelli veri (il knob PRESET sceglie il preset in una domanda, ACCENT + ALGORITHM muove il cursore A / B, e così via). Le etichette dei knob (K1-K4) di ogni pagina sono le stesse del pannello.
- All Notes Off (controller 123) sul canale remoto lascia andare tutti i tasti e tutti i pulsanti.

### Collegare un Digitakt o un Digitone

La presa USB dell'FM-1 e quella del Digitakt o del Digitone sono entrambe prese "device", quindi non possono parlarsi. Usa il MIDI OUT (a 5 poli) del Digitakt o del Digitone nel TRS MIDI IN dell'FM-1, con un adattatore MIDI da 5 poli a TRS da 3,5 mm (tipo A o B: se non arriva nulla, prova l'altro tipo).

1. Sull'FM-1: impostazioni GLO, TONIC MIDI CH = 10 (le voci) e REMOTE MIDI CH = 11 (il pannello), oppure due canali qualsiasi diversi.
2. Sul Digitakt o Digitone: usa due tracce MIDI e imposta i loro canali su quei due numeri. La prima suona le voci con le note di batteria (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). La seconda è il pannello remoto: disegna le note della tabella qui sopra nella sua griglia di step o nel piano roll.
3. Una traccia MIDI suona fino a 4 note in uno step, con una sola lunghezza per tutte: la lunghezza della nota è per quanto tempo i tasti restano tenuti, quindi una nota lunga per FUNC con altre note su step successivi è FUNC + quei tasti, e un accordo di FUNC + ACCENT + un tasto bianco è un solo step.
4. Per muovere il suono dalle corsie CC del Digitakt o del Digitone: imposta GLO > CC MODE = CHANNELS, fai una traccia MIDI per ogni traccia del Tonic sui canali da 1 a 8 (oppure da CC CH BASE) e assegna le sue corsie CC ai numeri della tabella qui sopra; ogni traccia MIDI ha solo un certo numero di corsie CC (16 sul Digitakt II, meno sul primo Digitakt), quindi scegli i parametri che vuoi automatizzare su ogni traccia.
5. Per seguire il tempo e lo start / stop del Digitakt o del Digitone, accendi il suo MIDI clock e il transport in uscita; l'FM-1 segue un clock in ingresso.

### Collegare un Arturia BeatStep Pro

Il BeatStep Pro ha 16 knob e 16 pad, e in **modo Control** (il pulsante CONTROL) ogni knob e ogni pad può essere impostato per inviare il messaggio MIDI che vuoi. Si impostano con il programma **MIDI Control Center** di Arturia (i nomi dei menu possono essere un po' diversi in altre versioni). L'FM-1 ha più controlli di quanti knob abbia il Pro, quindi l'idea è scegliere: metti i controlli che usi di più sui 16 knob e sui 16 pad, e suona il resto sull'FM-1 stesso.

Collega il Pro all'FM-1 con il MIDI: il MIDI OUT a 5 poli del Pro al TRS MIDI IN dell'FM-1, con un adattatore MIDI da 5 poli a TRS da 3,5 mm (tipo A o B: se non arriva niente, prova l'altro tipo). Per far tornare le luci dei pad, anche il MIDI OUT dell'FM-1 deve andare al MIDI IN del Pro (le luci sono facoltative). Le prese USB dei due sono entrambe prese "device" e non possono parlarsi, a meno che tu non usi un computer o una scatola host USB MIDI tra loro.

1. Sull'FM-1: GLO settings, REMOTE MIDI CH = 11 (o qualunque canale che non sia TONIC MIDI CH). Se vuoi anche knob per i parametri del suono, imposta CC MODE = SELECTED (il canale del Tonic, TONIC MIDI CH = 10, muove i parametri della traccia **selezionata**) oppure CHANNELS (un canale per traccia).
2. Sul Pro, nel MIDI Control Center, con il modo Control impostato: per ogni **pad** scegli il tipo NOTE (o CC), il canale 11 e la nota (o il numero di CC) della tabella *Note e CC per pulsante*; scegli MOMENTARY (il pulsante è premuto finché tieni il pad). Per ogni **knob** scegli il tipo CC e il canale 11, e il numero di CC della tabella *CC per knob* (assoluto), oppure i numeri da 60 a 66 in modo relativo.
3. Per i knob dei parametri del suono (l'altra tabella CC, *CC per parametro*), dai al knob il canale del Tonic (10 in modo SELECTED) o il canale della traccia (modo CHANNELS) e il CC del parametro.
4. Invia le impostazioni al Pro, passalo al modo Control e prova: un pad per ENV, poi il knob di K1.

**Una disposizione suggerita.** Il pad o il knob che sta sul pannello si chiama con il suo nome, così il Pro diventa una copia dell'FM-1:

| Cosa | Sul Pro | Messaggi (canale 11) |
| --- | --- | --- |
| 6 o 7 knob: K1, K2, K3, K4, ALGORITHM, SELECT (e PRESET) | 6 o 7 dei 16 knob | CC da 73 a 76, 71, 70 (e 72) |
| I tuoi parametri più importanti, per esempio MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | gli altri 9 o 10 knob | il CC di *CC per parametro*, sul canale del Tonic (CC MODE SELECTED) |
| I pulsanti FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | pad | note da 80 a 93 |
| ACCENT, FILL, FUNC | pad | note 96, 95, 94 |

Sono 17 pad per 16 posti: lascia fuori quello che usi di meno (i pulsanti PLAY e STOP del Pro inviano MIDI start e stop, che l'FM-1 segue se accendi il suo clock, vedi il punto 5 del Digitakt, quindi PLAY e REC si possono lasciare sull'FM-1 stesso), oppure usa i tasti FUNC, ACCENT e FILL da un secondo controller o dall'FM-1.

- Premere un pad fa quello che fa il pannello: premi il pad di ENV, poi gira il knob che è K1 e muove il parametro che K1 muove nella pagina ENV. Premi di nuovo il pad e sei sulla seconda pagina, come con il pulsante.
- Tieni il pad di FUNC (o di FILL) e premi un altro pad per usare una combinazione di pulsanti. I pad devono essere momentary, non toggle: l'FM-1 legge "giù" e "su" del pad.
- L'FM-1 non rimanda indietro i knob. Se i knob del Pro hanno anelli o luci, non seguono l'FM-1.

### Collegare una tastiera MIDI

L'FM-1 non può fare da host a una tastiera USB. Usa una tastiera con un MIDI OUT a 5 poli (con un adattatore da 5 poli a TRS nel TRS MIDI IN), oppure manda una tastiera USB attraverso un computer o un box host USB MIDI alla presa USB dell'FM-1.

1. Sull'FM-1: impostazioni GLO, REMOTE MIDI CH = il canale su cui la tastiera trasmette (l'1 è il più comune).
2. Suona le note da F3 a G5 (da 53 a 79). Tieni un tasto per FUNC (nota 78, F#5), ACCENT (nota 73, C#5) o FILL (nota 75, D#5) e premi gli altri: copia, incolla, cambio di pattern, mute e solo funzionano come sul pannello. Una tastiera da 49 tasti copre tutto il pannello; su una più piccola, spostala con i pulsanti dell'ottava.

- **USB audio.** Lo stesso cavo porta ciò che sentono le cuffie, dopo MASTER, come ingresso a 2 canali a 44,1 kHz, senza driver (GLO > USB AUDIO = FULL manda il livello pieno qualunque cosa dica MASTER). Il primo istante dopo che un'app lo apre può fare un click.

## 7. Installare, backup, ripristino

- **Provalo:** l'[emulatore](https://luigirossi-music.github.io/fm1-tonic/emu/) esegue lo stesso codice nel browser.
- **Installare o aggiornare:** apri l'[installer web](https://luigirossi-music.github.io/fm1-tonic/install/) in Chrome o Edge, collega l'FM-1 con un cavo USB dati, premi Install e non scollegarlo mentre scrive. Un altro firmware non conserva il tuo progetto: salvalo prima in un file. "Back to the stock firmware" in fondo alla stessa pagina rimette il firmware di M-VAVE. Installare un altro firmware è a tuo rischio.
- **Backup:** la [pagina di backup](https://luigirossi-music.github.io/fm1-tonic/backup/) salva il progetto in un file `.x0b` (Back up), lo ricarica (Restore: ferma l'FM-1, poi rispondi a RESTORE FROM USB? con SEL), esporta i preset come file `.mtpreset`, e fa il backup / ripristino dei posti da 1 a 30, un file `.tnp` per posto (con canzone e note dentro). Da riga di comando: `python3 tools/x0x_backup.py backup my-song.x0b` (anche `restore`, `info`).
- **Se qualcosa va storto:** tieni premuti OCT- e OCT+ per cinque secondi = modo aggiornamento; tienili premuti mentre accendi = calibrazione dell'hardware. Dopo un crash una schermata rossa CRASH riavvia l'FM-1; se va in crash due volte all'avvio entra in SAFE MODE (niente suono, l'USB funziona: reinstalla dall'installer; PLAY prova un avvio normale). Se anche questo fallisce, lo script di rescue per Mac in `tools/fm1_rescue.sh` rimette il firmware di M-VAVE (controlla ogni file che scrive; rieseguirlo è sicuro).
- **Se un aggiornamento viene rifiutato.** Se l'FM-1 non vuole cambiare firmware (per esempio con "Back to the stock firmware"), la sua schermata di aggiornamento mostra FAILED, un numero di errore con un breve motivo (per esempio ERROR -5 HEAD DIFFERS) e il passo in cui si è fermato, per 8 secondi, poi l'FM-1 riavvia FM1 TONIC. ERROR -5 significa che l'area di avvio (l'"head") del tuo FM-1 non è quella del firmware verso cui vai. Per questo errore lo schermo mostra anche il primo byte diverso, quanti byte sono diversi e i due checksum (CRC), per 40 secondi. Annota questi numeri se chiedi aiuto.
- **Un bootloader personalizzato.** Se hai messo sull'FM-1 un bootloader personalizzato (per esempio m-bootloader, con M-Flasher), tornare dalla pagina web al firmware ufficiale di M-VAVE può essere rifiutato con ERROR -5 HEAD DIFFERS. Rimetti prima il bootloader originale di M-VAVE (in M-Flasher: FLASH BOOTLOADER, poi STOCK (FROM .FWSC) con il pacchetto ufficiale), poi torna al firmware originale. Sull'FM-1 dell'autore così ha funzionato di nuovo tutto.
- **FM-1 più recenti.** Alcuni FM-1 recenti hanno un altro chip flash (ID B36014 invece di 856014). FM1 TONIC li accetta entrambi, quindi salvataggio, preset, backup e ripristino funzionano anche su questi (non ancora provato su un'unità con il chip nuovo).
- **Testo completo** dei capitoli su installazione, backup, rescue e parametri: `docs/reference/MANUAL_full_wip381.md`.

## 8. L'engine

Ognuna delle 8 tracce è un sintetizzatore di batteria completo: l'engine di FM1 TONIC, niente è campionato. Le 8 tracce sono identiche e ognuna ha le stesse **27 impostazioni**, tenute per traccia e salvate con il preset. Questo capitolo è il riferimento per tutte. Dove sta un'impostazione è scritto come pulsante · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

Un colpo suona finché i suoi envelope si spengono. Un nuovo colpo sulla stessa traccia taglia quello che sta ancora suonando (le batterie sono monofoniche), e una traccia del choke group viene tagliata dalle altre (dissolvenza di 3 ms).

**I knob sono curve, non linee rette.** Frequenze, tempi e Q sono esponenziali: la metà del knob non è la metà del valore. Sullo schermo le frequenze compaiono in Hz o kHz, l'AMOUNT del pitch mod in semitoni (sm) e il pan come L / C / R, l'OSC/NOISE MIX come due percentuali (100.00/00.00 = solo oscillator, 00.00/100.00 = solo noise); ogni altro knob mostra un semplice numero da 0 a 127. Usa questa tabella per capire cosa significano quei numeri.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequency** (oscillator, noise filter, EQ) | 20 Hz | 114 Hz | 650 Hz | 3,7 kHz | 20 kHz |
| **Decay** (oscillator, noise, discesa del pitch mod) | 10 ms | 57 ms | 0,33 s | 1,8 s | 10 s |
| **Attack** (oscillator, noise) | 0 | 20 ms | 0,16 s | 1 s | 5 s |
| **Filter Q** | 0,1 | 1,8 | 33 | 600 | 10000 |

Un decay è il tempo che il suono impiega per cadere nel silenzio (60 dB più in basso).

### Oscillator: il tono

| Impostazione | Dove | Intervallo | Cosa fa |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE è puro e morbido, TRI cavo, SAW brillante e ronzante. |
| **FREQUENCY** | ENV · knob 2 | da 20 Hz a 20 kHz | L'altezza (pitch). Kick circa da 40 a 70 Hz, tom da 80 a 250 Hz, corpo del rullante da 150 a 250 Hz. OCT- / OCT+ la spostano di un'ottava. |
| **ATTACK** | ENV · knob 3 | da 0 a 5 s | 0 parte subito. Alzalo per un crescendo. Il primo quarto del knob è sotto i 20 ms. |
| **DECAY** | ENV · knob 4 | da 10 ms a 10 s | Quanto suona: corto = click o tic, lungo = boom. |

### Pitch mod: il pitch si muove mentre il suono suona

| Impostazione | Dove | Intervallo | Cosa fa |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | Il tipo di movimento (qui sotto). |
| **AMOUNT** | SEL · knob 2 | 64 = nessuno; fino a 8 ottave per lato | Sopra 64 il pitch sale, sotto 64 scende. Con DECAY il suono parte così lontano e scivola fino al pitch impostato. |
| **RATE** | SEL · knob 3 | dipende da SHAPE | DECAY: quanto dura lo scivolamento, da 10 ms a 10 s (caduta del kick = corto, laser = lungo). SINE: la velocità dell'oscillazione, da 0 a 2000 Hz; solo i primi passi sono un vibrato, più in alto è FM (campane, zap), e un rate più alto lo fa anche durare di più. RANDOM: quanto in fretta il pitch vaga a caso, da 20 Hz a 20 kHz; lento = derive, veloce = suona metallico. |

### Noise: lo scatto e il sibilo

Il noise è rumore bianco che passa per un filtro e un envelope. L'oscillator e il noise sono separati: il MIX decide quanto senti di ciascuno.

| Impostazione | Dove | Intervallo | Cosa fa |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass tiene i bassi (colpo sordo, scuro), high pass gli alti (hi-hat, sfrigolio), band pass una banda attorno alla frequenza. |
| **FILTER FREQUENCY** | LFO · knob 2 | da 20 Hz a 20 kHz | Dove lavora il filtro. |
| **FILTER Q** | LFO · knob 3 | da 0,1 a 10000 | Risonanza. Bassa = dolce, intorno al knob 64 = un picco forte, alta = il filtro suona come un tono con altezza: band pass con una Q alta e un envelope corto è un ping accordato (tom, cowbell, block). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP: una salita rapida e una caduta naturale, come l'oscillator. LIN: salita e caduta in linea retta. CLAP: poche raffiche brevi, come delle mani. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | da 0 a 5 s | EXP e LIN: la salita. CLAP: quanto il noise resta a livello pieno prima che partano le raffiche. |
| **ENVELOPE DECAY** | EDIT · knob 4 | da 10 ms a 10 s | La caduta. In CLAP fissa anche la distanza tra le raffiche: corto = un ronzio veloce, lungo = battiti separati. |

### Mix, EQ, distorsione

| Impostazione | Dove | Intervallo | Cosa fa |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | da 100.00/00.00 a 00.00/100.00 | Lo schermo mostra la parte di oscillator e la parte di noise in percentuale. 100.00/00.00 = solo oscillator, 49.61/50.39 (la metà del knob) = entrambi a livello pieno, 00.00/100.00 = solo noise. Una traccia nuova parte da 100.00/00.00: niente noise finché non lo muovi. |
| **EQ FREQUENCY** | FX · knob 2 | da 20 Hz a 20 kHz | Il centro dell'unica banda di EQ. |
| **DIST** | FX · knob 3 | da 0 a 127 | Distorsione, molto ripida: il primo quarto è un calore leggero, oltre la metà è pesante, in cima è un fuzz. È asimmetrica, quindi aggiunge volume e grinta. |
| **EQ GAIN** | FX · knob 4 | 64 = piatto; 40 dB per lato | Enfasi o taglio della banda (larga, una sola campana). L'EQ sta **prima** della distorsione, quindi enfatizzare e poi distorcere dà un suono più pesante dell'inverso. |

### Velocity: accent che cambiano il suono

Il sequencer suona uno step normale a circa un terzo della velocity massima e uno step con accent alla massima. I tre knob VELOCITY (GLO · VELOCITY, knob da 1 a 3) dicono quanto ogni parte la segue.

| Impostazione | Dove | Cosa fa |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = l'oscillator ignora la velocity. Più alto = sugli step normali suona più piano, gli accent restano al massimo. |
| **NOISE** | GLO · knob 2 | Lo stesso per il noise. |
| **PITCH MOD** | GLO · knob 3 | Lo stesso per la quantità di pitch mod: sugli step normali il movimento si riduce. |

È ripida: un valore piccolo taglia già molto uno step normale, e da circa il knob 95 uno step normale perde del tutto quella parte. Con tutti e tre a 0, un accent suona esattamente come uno step normale: l'accent si sente solo attraverso questi knob. Per esempio, un rullante con VELOCITY OSC alto ha il suo tono solo sugli accent e suona solo noise sugli step normali.

### Output: level, pan, cut, send

| Impostazione | Dove | Intervallo | Cosa fa |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | dal silenzio a circa +10 dB (default 101 = circa -2,5 dB) | Il volume della traccia. La voce satura a fondo scala: se gracchia, abbassalo. |
| **PAN** | HOME · knob 2 | 0 sinistra, 64 centro, 127 destra | Posizione nel campo stereo. |
| **LOW CUT** | HOME · knob 3 | da 20 a 663 Hz | Toglie i bassi (12 dB per ottava). A 20 Hz non fa nulla di udibile. |
| **HIGH CUT** | HOME · knob 4 | da 20 kHz a 1 kHz | Toglie gli alti (12 dB per ottava). Tutto a destra = aperto. |
| **REVERB SEND** | FX, 2ª pressione · knob 1 | da 0 a 127 | Quanto della traccia va al reverb. |
| **DELAY SEND** | FX, 2ª pressione · knob 2 | da 0 a 127 | Lo stesso per il delay. |
| **CHORUS SEND** | FX, 2ª pressione · knob 3 | da 0 a 127 | Lo stesso per il chorus (un chorus ampio e pieno). |

I send escono dopo i cut e il sidechain, prima del pan, e funzionano qualunque cosa dicano il D/W di PERFORM e ALL FX.

### Attorno alla voce

Condiviso da tutte le tracce:

- **Choke group** (EDIT, ALGORITHM a destra): un colpo di una traccia del gruppo ferma subito le altre (l'hi-hat chiuso ferma quello aperto).
- **Sidechain** (FX, 2ª pressione): una traccia di ingresso fa abbassare le tracce che scegli nella schermata SIDECHAIN mentre suona; è un compressore con ingresso laterale; il knob di threshold (SENDS, knob 4, o knob 1 nella schermata SIDECHAIN) va da 0.0 dB (tutto a destra = off) fino a -59 dB, poi -INF.
- **Low cut master** (PERFORM · knob 3, da 20 a 663 Hz): un low cut su tutto il mix, prima del compressore.
- **Compressore** (GLO · COMP): 4:1, soft knee, attack da 0,1 a 100 ms, release da 10 a 1500 ms, threshold da -48 a 0 dB, make-up da 0 a 24 dB. Un limiter dopo di lui tiene l'uscita sotto il fondo scala.
- **Reverb** (tieni FX): decay, tone, low cut, livello di return; una stanza granulosa dei primi tempi del digitale. **Delay** (tieni HOME): tempo sincronizzato (da 1/32 a 1/2), feedback, tone, TAPE (da digitale pulito a nastro consumato), low cut, return, ping-pong.

### Enhanced e classic

22 delle 27 impostazioni sono ciò che porta un preset di Patternarium (le 21 impostazioni di suono, level compreso, più il pan). Cinque sono **extra di FM1 TONIC**: LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND e CHORUS SEND, come il choke group, il sidechain, la sezione master, i p-lock, la chance e il microtiming. In **classic** (GLO > settings > TONIC ENGINE) i cinque extra sono in grigio e silenziosi, e anche il sidechain, così ciò che costruisci usa solo le impostazioni che porta un file `.mtpreset`; i valori tornano con enhanced. Un preset di Patternarium caricato conserva i suoi valori esatti finché non giri quel knob.

### Ricette di suoni

Sono punti di partenza: cambia un valore alla volta e ascolta.

#### Kick

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

AMOUNT è la profondità della caduta e RATE la sua velocità. Per un click, metti MIX 40 su FX (MIXER), poi su LFO: MODE HIGH PASS, FREQUENCY 2.9 kHz, e su EDIT: DECAY 15. Per un boom più lungo, alza ENV DECAY.

#### Snare

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | lascialo | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Più scatto: alza il MIX. Più corpo: abbassa il MIX. Per delle ghost note leggere, metti GLO (VELOCITY) NOISE a 30: gli step normali suonano il noise più piano e gli accent lo suonano pieno.

#### Hi-hat chiuso

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | non si sente (OSC/NOISE MIX 00.00/100.00), lascialo | | | |
| **ENV** (OSCILLATOR) | non si sente (OSC/NOISE MIX 00.00/100.00), lascialo | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | lascialo | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

OSC/NOISE MIX 00.00/100.00 significa solo noise. Abbassa la frequenza di LFO per un hi-hat più scuro.

#### Hi-hat aperto

Come l'hi-hat chiuso, con **EDIT DECAY 68**. Metti i due hi-hat in un **choke group** così quello chiuso ferma quello aperto: su ognuna delle due tracce tieni FUNC e gira il knob 2 di EDIT verso destra.

#### Clap

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | non si sente (OSC/NOISE MIX 00.00/100.00), lascialo | | | |
| **ENV** (OSCILLATOR) | non si sente (OSC/NOISE MIX 00.00/100.00), lascialo | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | lascialo | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Con questi valori ottieni da 3 a 4 raffiche rapide in circa un decimo di secondo. EDIT DECAY più basso = un ronzio più stretto, più alto = battiti più lenti e separati e una coda più lunga (da 75 a 85). Un po' di reverb send (FX, 2ª pressione: SENDS) ne fa un clap da stanza.

#### Tom

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Usa lo stesso suono su altre tracce con una FREQUENCY diversa (80 Hz per un floor tom, 200 Hz per un tom alto).

#### Zap

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Il pitch cade di 4 ottave in circa 0,1 s e tutto lo zap finisce in circa 0,15 s (con DECAY 75 dura circa 0,6 s). Mandalo al delay (FX, 2ª pressione: SENDS) per un classico laser.

#### Rimshot

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | lascialo | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Un click secco e breve (circa 45 ms). Alza DIST per un rim più duro; sposta il MIX a sinistra per più tono.

#### Sub bass

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Una nota bassa di circa 0,9 s con una piccola caduta di pitch all'inizio e un po' di DIST, così si sente anche su casse piccole. Cambia FREQUENCY (da 30 a 60 Hz) per un'altra nota, oppure accorcia DECAY per un kick lungo.

#### Conga

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | lascialo | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Un tono rotondo con uno schiocco di noise cortissimo (circa 0,2 s in tutto). Alza FREQUENCY (per esempio 400 Hz) su un'altra traccia per una conga alta.

#### Clave

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | lascialo |

Un tono acuto e secco di circa 0,15 s, con una piccola oscillazione casuale del pitch (AMOUNT +24.94 sm, RATE 901 Hz). Cambia FREQUENCY (per esempio da 400 Hz a 1 kHz) per un'altra accordatura.

#### Synth keys

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | lascialo | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **EDIT** (NOISE ENVELOPE) | non si sente (OSC/NOISE MIX 100.00/00.00), lascialo | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | lascialo |

Quasi un piano elettrico, quasi un synth: una nota triangle distorta di circa 0,7 s. L'altezza propria della traccia è 725 Hz; suonala sulla pagina ARP e usa OCT- / OCT+ per le altre ottave. Con GLO (VELOCITY) OSC 60 e PITCH MOD 65, gli step normali suonano più piano degli accent.

#### Japan suspense

| Pulsante | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | lascialo | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | lascialo |

Un suono di suspense di circa 2,7 s: una nota saw che scende dall'alto, mescolata con noise pulsante filtrato passa alto (EDIT MODE CLAP). Con GLO (VELOCITY) OSC 82 gli accent suonano molto più forte degli step normali.

**Consigli.** Per sentire una parte da sola, gira il MIX tutto a sinistra (100.00/00.00, solo oscillator) o tutto a destra (00.00/100.00, solo noise). Perché gli accent cambino il suono e non solo il volume, alza i knob di GLO. Per provare un valore su un solo step, tieni lo step e gira il knob (p-lock, capitolo 4). Un suono che ti piace si conserva con SAVE (capitolo 5).

## 9. Crediti

**FM1 TONIC è fatto da Luigi Rossi**, lo sviluppatore e la mente creativa di questo firmware: la drum machine FM1 Tonic, il suo sequencer, le schermate, i preset e gli strumenti web (emulatore, installer, backup). È software libero sotto la GNU General Public License, versione 3; se condividi il firmware devi condividere il suo codice sorgente.

**Luigi Rossi online:** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md elenca l'origine e la licenza di ogni file. Si appoggia al lavoro di:

- **libpo32** di Eric Lewis (MIT): il punto di partenza del codice di sintesi di batteria di FM1 TONIC. Niente è campionato.
- **X0X** di Charles Vestal, il firmware da cui è nato FM1 TONIC, e le pagine web (emulatore, installer, backup); X0X è un fork di **Felucca** di Leo Kuroshita (@kurogedelic), Hügelton Instruments: la piattaforma (livello hardware, USB, loader di aggiornamento, installer, memorizzazione) e la scheda di recupero FM-1-transporter.
- Il reverb e il delay sono portati da **9W9** di athousanddetails, basato su **ER-99** di Matthew Cieplak (GPL-3.0). Il compressore master segue Giannoulis, Massberg e Reiss; il filtro master è il filtro a variabile di stato TPT di Vadim Zavalishin.
- **Melodee** di keremimo e **Jangada** di zednaked: ciò che hanno scoperto sul secondo core dell'FM-1.
- Font: **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), tutti sotto SIL Open Font License.

M-VAVE e FM-1 sono marchi dei rispettivi proprietari. FM1 TONIC non è collegato a M-VAVE, Sonic Charge o Luigi Rossi, né da loro approvato.
