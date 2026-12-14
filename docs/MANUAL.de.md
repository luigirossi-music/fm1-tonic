# FM1 TONIC

Nach dem Vorbild von Microtonic VST von Sonic Charge ist FM1 TONIC ein Drum-Synthesizer mit 8 Stimmen, in dem jeder Klang von Grund auf synthetisiert wird, ganz ohne Samples. Er verbindet eine tiefe Percussion-Engine mit einem Sequencer von 1 bis 64 steps (mit accents, fills und 16 Patterns pro Projekt), einem integrierten Mixer mit level und pan, Reverb, Delay und einem Master-Kompressor. Mit 30 project places (2 Demo-Presets + 28 eigene Plätze) und einem Workflow für den Live-Einsatz geht er mühelos von knackigen, rhythmischen Beats zu sich entwickelnden Ambient-Texturen.

## Merkmale

**Sound**

- Drum-Synthesizer mit 8 Stimmen: Jeder Track hat seinen eigenen oscillator, pitch mod, noise, mix, EQ und seine eigene Verzerrung.
- Level und pan pro Track sowie reverb send und delay send pro Track (im Enhanced-Engine zusätzlich low cut und high cut).
- Enhanced- oder Classic-Engine (Classic = nur die grundlegenden Klangeinstellungen, ohne die Extras des FM1 TONIC).
- Track-Randomizer: ein neuer Zufallssound für den gewählten Track, oder für alle 8 Tracks auf einmal (RANDOM ALL VOICES).
- ALTER: eine kleine Änderung an einem Sound, für einen Track oder für alle 8 auf einmal (RANDOM ändert alles, ALTER nur ein wenig).
- Klang-Morph A / B: Jeder Track hält zwei Sounds, A und B, und ein Regler blendet alle acht Tracks zwischen ihnen über; jeder Track kann auf A oder B gesperrt werden.
- Choke groups (zum Beispiel geschlossene und offene Hi-Hat).
- Sidechain-Kompressor: Ein Track (der Input, zum Beispiel die Kick) regelt die Tracks, die du wählst, herunter, mit einem Threshold von 0 dB bis -INF.

**Sequencer**

- Sequencer mit 64 steps, 16 Patterns pro Projekt (dazu eine Pattern-Bank 2, Patterns 17-32, als Beta: FUNC + SELECT; ein gespeichertes Projekt behält noch nur die Patterns 1-16). Feste Länge von 8, 16, 32 oder 64 steps oder freie Länge von 1 bis 64.
- Song mode: Takte mit Wiederholungen (x1 bis x16 oder LOOP), bearbeitet auf dem SONG-Bildschirm.
- Globaler accent (+1 bis +10) und accent pro Track, fill mit retrig (2x, 4x, 8x) und trig % (chance) auf jedem step.
- Parameter lock (begrenzt: 3 knobs pro Track in jedem Pattern).
- Record automation (begrenzt: 3 knobs pro Track).
- Live-Aufnahme, quantized oder unquantized. Swing, quantization und Tempo.
- Keyboard (ARP): Spiele einen Track wie ein Keyboard, und nimm die Noten in die steps auf (ein Piano Roll).
- Kopieren und Einfügen eines Patterns, des Sounds eines Tracks, der steps eines Tracks in einem Pattern und eines Patterns on the fly, während der Song läuft.
- Mute und solo (auf PERFORM und auf dem GLO-Mixer; der Modus bleibt an, wenn du die Seite verlässt).
- SEQ halten (langer Druck) stoppt jeden Klang, der noch nachklingt.
- Undo und redo.

**Mixen und Performen**

- Master-Mixer: level und pan jedes Tracks (der rote Punkt markiert die Mitte).
- Master-Kompressor.
- Performance-Seite: 2 Master-Effekte (reverb und delay), ein low cut und ALL FX OFF, mit dem laufenden Pattern auf einem erhöhten Pad und dem nächsten Pattern auf einem blinkenden violetten Pad (GLO > PERFORM LOOK).
- Memory-Seite: wie voll der Projektspeicher ist.
- Batterieanzeige (drei Stufen, oben rechts) und eine LOW-BATTERY-Warnung im Vollbild.

**Projekte und Speichern**

- 30 project places: 2 Demo-Presets (Plätze 1 und 2) und 28 eigene.
- Autosave und quick save.
- Projektname: GENERATE oder MANUAL. Projekt umbenennen.
- Backup und Wiederherstellung über die Webseite. Export und Import von `.mtpreset`-Presets.
- Presets funktionieren in beide Richtungen: lade `.mtpreset`-Presets von Patternarium und Microtonic und exportiere deine zurück für das Microtonic VST (getestet; der Klang ist sehr ähnlich, nicht identisch).

**Display, Lichter und Einstellungen**

- 4/4-LED-Anzeige (weiße Tasten 1, 5, 9 und 13), Tastenlicht an oder aus.
- Wertkasten (ein knob, den du drehst, zeigt seinen Namen und seinen Wert in einem Kasten), Zoom-Knob (der gedrehte knob wird 35 % größer), Farbthema.
- Ausgangslautstärke NORMAL oder LOUD. USB audio.

**MIDI**

- MIDI-Kanalwahl, notes out an oder aus, clock out an oder aus.
- Control changes (CC): 27 Sound-Parameter, pro gewähltem Track oder pro MIDI-Kanal.
- Remote-Panel: Spiele die eigenen Tasten des FM-1, drücke seine Buttons und drehe seine knobs von einem externen Keyboard, einem Digitakt oder einem Arturia BeatStep Pro.

## 1. Das Panel

![Das Panel des FM1 TONIC: knobs MASTER, SELECT, PRESETS, ALGORITHM und KNOB 1 bis 4; Buttons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- und OCT+; schwarze Tasten TRACK 1 bis 8, ACCENT, FILL, FUNC; weiße Tasten 1 bis 16](img/fm1-tonic-panel.svg "")

- **Knobs.** MASTER ist die Lautstärke. SELECT wechselt die Seite (in einer Liste: rauf und runter; auf SEQ und ARP: der Track). PRESETS wählt einen der 30 Plätze. KNOB 1 bis 4 stellen die vier Werte der Seite ein, die auf dem Display zu sehen ist (der gedrehte wird größer angezeigt). ALGORITHM wechselt zu einer zweiten Seite, je nach Seite (auf SEQ und ARP wechselt er die step-Seite; die Seitentabellen sagen es). Ein kleines blaues Dreieck in einer unteren Ecke des Displays bedeutet, dass hinter ALGORITHM eine zweite Seite liegt: Dreieck rechts = ALGORITHM nach rechts drehen, Dreieck links = nach links drehen, um zurückzukehren.
- **Schwarze Tasten.** 1 bis 8 sind TRACK 1 bis 8, 9 ist ACCENT, 10 ist FILL, 11 ist FUNC.
- **Weiße Tasten 1 bis 16** sind die 16 steps des gewählten Tracks. Ein Pattern kann bis zu 64 steps haben, die jeweils 16 auf einmal angezeigt werden (siehe SEQ). Die Tasten sind weiß, und die blaue Linie in jeder Taste ist ihr Licht: nur sie leuchtet oder blinkt (ein Trig, der laufende Step, die 4/4-LED).
- **OCT- / OCT+** verschieben die Tonhöhe des gewählten Tracks eine Oktave nach unten oder oben (auf ARP: die Oktave des Keyboards). Bei einer Frage ist OCT+ = YES, OCT- = NO. Auf dem SONG-Bildschirm: OCT- löscht die Zeile, OCT+ fügt eine Zeile hinzu.
- **Die obere Leiste (der Header).** Auf den meisten Seiten ist sie ruhig: links die **A / B-Leiste** und rechts der **Akku**. Die A / B-Leiste ist eine dicke Leiste, die immer von der Mitte aus beginnt: Die blaue Füllung läuft nach links (mehr vom Sound A) oder nach rechts (mehr vom Sound B), eine Marke zeigt, wo sie endet, und ein großes A und ein großes B stehen an den beiden Seiten (die Seite, die klingt, ist der helle Buchstabe). Während der Sequencer läuft, pulsiert die Leiste im Tempo. **Halte FUNC**, um die drei Chips zu sehen: [P1] das laufende Pattern (im Song mode S und die Taktnummer; ein Pattern, das auf den Start wartet, blinkt darin, zum Beispiel P1>2), [PATTERN BANK 1 / 2] und [TRACK n] der gewählte Track (in Bank 2 sind die Chips rot), zusammen mit dem Tempo, dem Play-Symbol und einem roten REC-Punkt beim Aufnehmen (er blinkt wie der REC-Button). Die Seiten PERFORM und ARP behalten ihren vollen Header die ganze Zeit. Ein Button, den du drückst, zeigt seine Meldung kurz über dem Header. Der Seitenname steht nicht in der Leiste.

### Inhalt

1. Das Panel {#s1}
  - Vollständige Funktionsliste
2. Signalweg {#s2}
3. Seiten, Button für Button {#s3}
  - Button-Kombinationen
  - Theme-Spickzettel
4. Spielen {#s4}
  - Patterns
  - Patterns-Spickzettel
  - Alles kopieren und einfügen
  - Kopieren-und-Einfügen-Spickzettel
  - Zufall und Alter
  - Zufalls- und Alter-Spickzettel
  - Aufnahme und Sequencer-Modus
  - Song mode
  - Song-mode-Spickzettel
5. Presets und Speichern {#s5}
  - Speichern
  - Speichern-Spickzettel
6. Lichter, MIDI und USB {#s6}
  - Control Changes (CC)
7. Installieren, Backup, Wiederherstellen {#s7}
8. Die Engine {#s8}
  - Klangrezepte
9. Credits {#s9}

---

**So liest du die Seitentabellen.** Jeder Button hat eine Tabelle mit einer Zeile pro Seite. Normaler Text ist, was das Bedienelement allein tut. {r:Rot} ist, was es bei gehaltener **FUNC** tut, {o:orange} ist, was es bei gehaltener **FILL** tut (wie beim Digitakt).

**Was auf jeder Seite funktioniert** (die folgenden Tabellen wiederholen es nicht):

| Tasten | Was sie tun |
|---|---|
| Schwarze Taste 1 bis 8 | Wählt den Track und spielt ihn (auch während der Wiedergabe). |
| Weiße Taste 1 bis 16 | Die steps: einmal tippen = trig an, nochmal tippen = aus. Ein Pattern hat bis zu 64 steps, jeweils 16 angezeigt. |
| Weiße Taste gehalten + ACCENT / FILL | Dieser step bekommt einen accent / ein fill (nochmal = wieder entfernt). |
| ACCENT oder FILL gehalten | Die Trigs des Tracks, die diesen accent / dieses fill tragen, blinken auf den weißen Tasten (die anderen Trigs bleiben an). |
| {r:FUNC + schwarze Taste 1 bis 8} / {o:FILL + schwarze Taste 1 bis 8} | Track stumm (mute) / solo (nochmal = zurück). |
| {r:FUNC + weiße Taste} | Wechselt das Pattern (während der Wiedergabe: am Ende des Takts). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Pattern kopieren / einfügen (fragt PASTE PATTERN?) / löschen (fragt CLEAR PATTERN?). OCT+ = ja, OCT- = nein. |
| {r:FUNC + schwarze Taste 1 bis 8 gehalten, dann ACCENT / FILL / PLAY} | Den Sound dieses Tracks kopieren / einfügen / das Pattern dieses Tracks löschen (fragt nach). |
| {r:FUNC + SEQ} | Song mode an / aus (fragt nach). |
| {r:FUNC + SELECT} | Pattern-Bank 1 / 2 (Patterns 1-16 / 17-32). Beta. |
| {r:FUNC + ARP} | Löscht den Song (fragt nach). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Quick save in den geladenen Platz / benennt das Projekt um. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + ein knob | Dieser knob springt auf seinen Standardwert zurück. |
| GLO + ACCENT / GLO + FILL | Undo / redo (auf jeder Seite). |
| REC + PLAY, dann Tasten und knobs | Live-Aufnahme: Die schwarzen Tasten 1 bis 8 schreiben trigs, die knobs schreiben Automation (3 knobs pro Track). |
| PLAY | Startet und stoppt das Pattern. |
| OCT- / OCT+ | Tonhöhe des Tracks eine Oktave tiefer / höher. Bei einer Frage: NO / YES. Auf dem SONG-Bildschirm: OCT- löscht die Zeile, OCT+ fügt eine Zeile hinzu. |

Ausnahmen: Auf PERFORM, der Pattern-Seite und dem GLO-Mixer sind die schwarzen Tasten Mute-Buttons; auf ARP ist jede Taste eine Keyboard-Taste. Sie stehen alle in der nächsten Liste.

**Wo die Tasten etwas anderes tun.** Die Tasten des Panels (schwarze Tasten 1 bis 8 = Tracks, ACCENT, FILL, FUNC, weiße Tasten 1 bis 16 = steps) und die Kurzbefehle oben gelten auf allen Seiten dieses Handbuchs, außer auf den Seiten dieser Liste, wo die Tasten eine andere Aufgabe haben:

| Seite | Was die Tasten dort tun |
|---|---|
| **ARP** | Alle Tasten, weiße und schwarze, sind Keyboard-Tasten, die die gewählte Stimme spielen. |
| **PERFORM, PATTERN** (SEQ, 2. Druck), **GLO MIXER** | Die schwarzen Tasten 1 bis 8 sind Mute-Buttons (im SOLO-Modus Solo-Buttons), sie wählen den Track nicht. Die weißen Tasten 1 bis 16 wählen das nächste Pattern. FUNC und FILL wechseln mit einem Tipp zwischen MUTE- und SOLO-Modus. |
| **SIDECHAIN** (SENDS, ALGORITHM nach rechts) | Die schwarzen Tasten 1 bis 8 wählen, welche Tracks der Sidechain-Kompressor herunterregelt. |
| **CHOKE** (EDIT, ALGORITHM nach rechts) | Die schwarzen Tasten 1 bis 8 wählen, welche Tracks in der choke group sind. |
| **SONG- und PATTERNS-Bildschirme** (Song mode) | Die weißen Tasten 1 bis 16 schreiben ein Pattern in den Takt. FILL löscht den Takt. |
| **Kopieren-Einfügen-Modus** (nach FUNC + ACCENT) | Die weißen Tasten 1 bis 16 sind die Plätze zum Einfügen. |
| **FUNC gehalten** | Die weißen Tasten 1 bis 16 sind die Patterns 1 bis 16 (die Patterns 17 bis 32 in Bank 2, siehe FUNC + SELECT); die Tasten leuchten dort, wo ein Pattern oder ein Track Noten hat. |

**Dinge, die es nur auf manchen Seiten gibt.**

| Seite | Tasten | Was es tut |
|---|---|---|
| Sound-Seiten: MIXER, SEL, ENV, LFO, EDIT, VELOCITY | Weiße Taste gehalten + knob 1 bis 4 | **P-lock**: Dieser step bekommt seinen eigenen Wert des knobs. Weiße Taste gehalten + SAVE + derselbe knob entfernt ihn. Ein Track speichert 3 p-lock-knobs pro Pattern. |
| Alle Seiten außer PERFORM, dem GLO-Mixer, HOME, SONG, COMP und den Listen | Weiße Taste gehalten + SELECT | Die **chance** dieses steps: 5 bis 100 %, dann 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | Die Frequenz des oscillators eine Oktave tiefer / höher. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, Tipp auf EDIT}, EDIT oder LFO gehalten + {r:FUNC + ACCENT / FILL / PLAY} | Tritt in die choke group ein / aus; DELETE AUTOMATION?; kopiert / fügt ein / setzt diese Track-Seite zurück. |
| SEQ | Knobs, SELECT, ALGORITHM, {o:FILL + SEQ} | Siehe die SEQ-Tabelle in Kapitel 3. |
| GLO > VELOCITY | {o:FILL + knob 4}; schwarze Taste 8 gehalten + knob 4 | Ein neuer Zufallssound für ALLE Tracks; ALTER aller Tracks (eine kleine Änderung). |
| SEL | {r:FUNC + knob 4}; eine Track-Taste (schwarz 1 bis 8) gehalten + knob 4 | Ein neuer Zufallssound für den gewählten Track; ALTER dieses Tracks (eine kleine Änderung). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (oder HOME gehalten + SELECT) | Das Tempo. |

### Vollständige Funktionsliste

Alles, was FM1 Tonic kann, an einem Ort. Kapitel 3 erklärt, wie es geht.

**Die Klang-Engine (8 Stimmen)**

- 8 Drum-Synthesizer-Stimmen; jeder Klang wird von Grund auf erzeugt, ganz ohne Samples.
- Oszillator: Sinus, Dreieck oder Sägezahn, 20 Hz bis 20 kHz, mit Attack und Decay.
- Pitch mod: Form Decay, Sinus oder Zufall, mit Menge und Rate.
- Rauschen: ein Filter (Tiefpass, Bandpass oder Hochpass) mit Frequenz und Q, und eine Rauschhüllkurve (exponentiell, linear oder Clap) mit Attack und Decay.
- Mix Oszillator / Rauschen, EQ (Frequenz und Gain) und Verzerrung.
- Velocity-Akzente, die den Klang verändern: wie stark die Velocity den Oszillator, das Rauschen und den Pitch mod bewegt.
- Pro Track: Level, Pan, Low Cut und High Cut.
- Enhanced- oder Classic-Engine (Classic = nur die Grundeinstellungen des Klangs).
- Ein Zufallsklang für einen Track oder für alle 8 auf einmal; der Zufall erreicht nie die maximale Verzerrung.
- ALTER: eine kleine Änderung an einem Sound (etwa 6 % jedes Bereichs; Level, Pan, Sends und Auswahlen werden nicht berührt), für einen Track oder für alle 8 auf einmal.
- Klang-Morph A / B: zwei Sounds für jeden Track und ein Regler, der alle acht Tracks zwischen ihnen überblendet (der Regler ist die A / B-Leiste im Header); ein Track kann auf A oder auf B gesperrt werden.
- Choke-Gruppen (eine geschlossene Hi-Hat stoppt eine offene).
- 13 Klangrezepte als Ausgangspunkte: Kick, Snare, Closed Hat, Open Hat, Clap, Tom, Zap, Rimshot, Sub Bass, Conga, Clave, Synth keys, Japan suspense.

**Effekte**

- Drei Send-Effekte, mit einem Send auf jedem Track: Reverb, Delay und Chorus.
- Reverb: Decay, Klang, Low Cut und Return-Pegel.
- Delay: Zeit (mit Triolen und punktierten Werten), Feedback, Klang, Bandverschleiß, Low Cut, Return-Pegel und Ping-Pong.
- Chorus: ein breiter, voller Chorus mit eigenem Send auf jedem Track, dargestellt mit blauen Rauten.
- Sidechain-Kompressor: ein Eingangs-Track (zum Beispiel die Kick) senkt die Tracks ab, die Sie wählen; Schwelle von 0 dB bis -INF; eine Live-Pegelanzeige des Eingangs-Tracks.
- Master-Kompressor mit Attack, Release, Schwelle und Make-up, und einer Nadel, die die Pegelreduktion zeigt.
- Master Low Cut.

**Performance**

- PERFORM-Seite: Dry / Wet von Reverb und Delay, Master Low Cut und ALL FX an / aus, der Regler SOUND MORPH, und das laufende Pattern auf einem erhöhten Pad dargestellt (oder als große Zahl: GLO > PERFORM LOOK).
- SEQ halten (langer Druck) blendet jeden Klang aus, der noch nachklingt.
- Das nächste Pattern mit den weißen Tasten wählen, während der Song läuft.
- Mute und Solo (mehrere Solos gleichzeitig) auf PERFORM und im Mixer; der Modus bleibt an, wenn Sie die Seite verlassen.
- Ein Pattern im laufenden Betrieb kopieren und einfügen.
- Die Stimmen mit den schwarzen Tasten spielen, während die Sequenz läuft.

**Mixer**

- Master-Mixer mit Level und Pan aller 8 Tracks, einer Anschlag-Animation und der roten Markierung für Pan in der Mitte.

**Sequencer**

- 64-Step-Sequencer, 16 Patterns pro Projekt; feste Länge von 8, 16, 32 oder 64 Steps oder freie Länge von 1 bis 64.
- Pattern-Bank 2 (Patterns 17 bis 32), als Beta: ein gespeichertes Projekt behält noch nur die Patterns 1 bis 16, daher gehen die Patterns 17 bis 32 beim Speichern und Laden verloren.
- Song-Modus: Takte mit Wiederholungen (x1 bis x16 oder LOOP), bearbeitet auf dem SONG-Bildschirm.
- Akzent (global +1 bis +10 und pro Track), Fill mit Retrig (2x, 4x, 8x) und Trig % (Wahrscheinlichkeit) auf jedem Step.
- Parameter Lock und aufgenommene Automation, begrenzt auf 3 Knobs pro Track in jedem Pattern.
- Live-Aufnahme, quantisiert oder unquantisiert; Quantisierung, Swing (global oder pro Pattern) und Tempo.
- Keyboard-Pianoroll: einen Track wie eine Tastatur spielen und die Noten in die Steps aufnehmen, als Pianoroll dargestellt.
- Kopieren, Einfügen und Löschen eines Patterns, des Sounds eines Tracks oder der Steps eines Tracks in einem Pattern; alle Patterns löschen; Rückgängig und Wiederholen.

**Projekte und Presets**

- 30 Projektplätze (2 Demo-Presets und 28 eigene), mit Autosave und Schnellspeichern.
- Projektnamen: erzeugt oder von Hand getippt.
- Backup und Wiederherstellung über die Webseite.
- `.mtpreset`-Presets in beide Richtungen: laden und die eigenen exportieren.

**Bildschirm und Einstellungen**

- Farbthemen, darunter der Grigiotonic-Skin mit horizontalen Knobs und der dunkle Nerotonic-Skin; die Farbe wird getrennt gewählt (SCREEN COLOUR: ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) und gilt für beide.
- Wertkasten: Ein knob, der gedreht wird, zeigt seinen Namen und seinen Wert in einem Kasten (K1 und K2 in der unteren Bildschirmhälfte, K3 und K4 in der oberen Hälfte), demselben Kasten, den die Regler haben. Steht GLO > ZOOM KNOB auf YES, wird der gedrehte knob K3 oder K4 außerdem dort, wo er sitzt, 35 % größer.
- PERFORM LOOK: das Pattern auf erhöhten Pads (die Voreinstellung) oder die große Zahl.
- Memory-Seite: wie voll der Projektspeicher ist.
- Batterieanzeige und LOW-BATTERY-Warnung.
- 4/4-LED, Tastenlicht, Ausgangslautstärke NORMAL oder LOUD, USB-Audio.

**MIDI**

- MIDI-Kanal, Notes out und Clock out.
- Control Changes: 27 Klangparameter (einschließlich CC 114 = Chorus-Send), pro gewähltem Track oder pro MIDI-Kanal, und CC 115 = der A / B-Regler.
- Remote-Panel: die eigenen Tasten des FM-1 spielen, seine 14 Buttons drücken und seine knobs drehen, von einer externen MIDI-Tastatur, einer Groovebox oder einem Pad-Controller (Arturia BeatStep Pro).


## 2. Signalweg

![Die Engine des FM1 TONIC: Jeder der 8 Tracks hat einen Pitch-Modulator und einen oscillator, einen Noise-Filter und eine Noise-Hüllkurve, einen Mix, eine Verzerrung und einen EQ, danach cuts, level und pan; die 8 Tracks laufen durch den Sidechain, den Master-Low-Cut und den Kompressor zur Master-Lautstärke; Reverb, Delay und Chorus sind Send-Effekte](img/fm1-engine.svg "Der ganze Signalweg. Das kleine Wort in jedem Kasten ist der Button, der diese Seite öffnet.")

Jeder Track erzeugt seinen Sound von Grund auf mit der Drum-Engine des FM1 TONIC: ein Pitch-Modulator und oscillator, ein Noise-Filter und eine Noise-Hüllkurve, ein Mix, eine Verzerrung und ein EQ, danach die cuts, das level und das pan des Tracks; die 8 Tracks laufen durch den Sidechain, den Master-Low-Cut und den Kompressor zu MASTER, mit Reverb, Delay und Chorus als Send-Effekten. Kapitel 8 erklärt jede Einstellung.

**Enhanced und classic.** GLO > settings > Tonic Engine steht standardmäßig auf **enhanced**. In **classic** sind die Extras des FM1 TONIC (die cuts der Tracks, die sends, der Sidechain) grau und tun nichts, der Sound nutzt also nur die Einstellungen, die eine `.mtpreset`-Datei tragen kann. Ihre Werte bleiben erhalten und kommen mit enhanced zurück. Level und pan bleiben auch in classic verfügbar. Der Modus ist global und wird nicht in einem Preset gespeichert.

## 3. Seiten, Button für Button

Eine Seite mit **Track**-Werten (knobs 1 bis 4 der Sound-Seiten) gehört zum gewählten Track: Wechsle den Track mit einer schwarzen Taste 1 bis 8, und die Werte ändern sich. EDIT oder LFO gehalten + {r:FUNC + ACCENT / FILL / PLAY} kopiert, fügt ein und setzt **diese Seite** des Tracks zurück (nur Track-Seiten).

**Zurück dort, wo du warst.** Jeder Button mit mehr als einer Seite (FX, HOME, GLO, SEQ, EDIT) merkt sich die Seite, auf der du warst. Geh auf die Seite eines anderen Buttons und tippe ihn dann von überall wieder an: du kommst zu der Seite zurück, die du verlassen hast, mit ihrem SIDECHAIN- oder CHOKE-Bildschirm, falls er offen war.

### FX

Tipp = MIXER → SENDS → MIXER. Halten (eine halbe Sekunde) = REVERB. Von der Seite eines anderen Buttons aus kehrt FX zur letzten FX-Seite zurück, die du verlassen hast.

| Seite | Knob 1 · 2 · 3 · 4 | Auch auf dieser Seite |
|---|---|---|
| **MIXER** (1. Druck) | OSC- / NOISE-Mix · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = flat) | Weiße Taste gehalten + knob: p-lock. SAVE + knob: vergisst diesen Lock oder diese Bewegung. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (in dB, wie der eines Kompressors: ganz rechts = 0.0 dB = der Sidechain tut nichts, nach links geht er bis -59 dB hinunter, und die letzte Stufe links ist -INF; Drehen öffnet den SIDECHAIN-Bildschirm) | ALGORITHM nach rechts: auch der SIDECHAIN-Bildschirm (unten), wo du den Input wählst. Die sends arbeiten, egal was D/W von PERFORM und ALL FX sagen. Der Chorus-send zeigt blaue Rauten, die hinter der mittleren hervorkommen, wenn du ihn aufdrehst. |
| **SIDECHAIN** (SENDS, ALGORITHM nach rechts) | THRESHOLD · INPUT (Track 1 bis 8) | Schwarze Tasten 1 bis 8: blau = vom Sidechain heruntergeregelt, grau = nicht, lila = der Input. Der Input kann nicht heruntergeregelt werden. Nichts wird heruntergeregelt, bevor du wählst. Der blaue Balken neben dem Threshold ist der Live-Pegel des Input-Tracks (eine kleine Marke hält die Spitze); der lila Balken rechts zeigt, wie stark der Sidechain gerade herunterregelt. ALGORITHM nach links oder HOME: zurück. |
| **REVERB** (FX halten) | DECAY · TONE | ALGORITHM nach rechts: REVERB 2. |
| **REVERB 2** | LOW CUT (von dem, was in den Reverb geht) · RETURN (level im Mix) | ALGORITHM nach links: zurück. |
| **DELAY** (HOME zusätzlich halten) | TIME (1/32 ... 1/2, mit T- und punktierten Werten) · FEEDBACK · TONE · TAPE (das erste Achtel = sauber digital, danach Tape mit mehr Verschleiß) | ALGORITHM nach rechts: DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM nach links: zurück. |

Der Sidechain ist ein Kompressor mit seitlichem Eingang: Er hört auf den Input-Track und regelt die gewählten Tracks herunter, solange der Input lauter ist als der Threshold (fest: Ratio 4:1, soft knee, attack 1 ms, release 30 ms). Eine lange Kick regelt sie lange herunter; ein stummgeschalteter Input regelt nichts herunter; auch die sends der Tracks werden heruntergeregelt. Eine normale Kick beginnt bei etwa -10 dB, sie herunterzuregeln, und tut das ab -25 dB abwärts stark, die Arbeit passiert also in den linken drei Vierteln des knobs; bei -INF regelt alles, was der Input spielt, die Tracks so stark herunter, wie der Kompressor kann. Ein roter Punkt zeigt einen vom Sidechain heruntergeregelten Track, ein lila Punkt den Input; der Punkt folgt der echten Pegelabsenkung (mit dem knob ganz rechts wird nichts heruntergeregelt und der Punkt bleibt dunkel). Ein Sidechain für alle Tracks, mit dem Preset gespeichert (ein Preset aus einer älteren Version behält seine Zahlen, klingt aber anders: der alte Wert war eine Tiefe, jetzt ist er ein Threshold).

### HOME

Tipp = MIXER 2 → PERFORM → MIXER 2. Halten = DELAY.

| Seite | Knob 1 · 2 · 3 · 4 | Auch auf dieser Seite |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, nie aus) · HIGH CUT (20 kHz bis hinunter zu 1 kHz) | Die beiden cuts sind in classic grau. |
| **PERFORM** (2. Druck) | REVERB D/W · DELAY D/W (0-100 %, 0 beim Einschalten) · MASTER LOW CUT (20-663 Hz) · ALL FX (rechts an, links aus) | Das laufende Pattern erscheint auf einem erhöhten blauen Pad (P1). Wenn ein Pattern vorgemerkt ist, rutscht das Pad nach links, und rechts blinkt ein lila Pad mit dem nächsten Pattern (mit GLO > PERFORM LOOK = NUMBER siehst du stattdessen die große Zahl und einen lila Kasten mit PATTERN n). Der Regler SOUND MORPH sitzt unter dem Pattern, über den knobs. ALGORITHM: bewegt den Regler SOUND MORPH (die A / B-Leiste) in großen Schritten; ACCENT + ALGORITHM: in feinen Schritten. SELECT: geht weiter zu REVERB und DELAY (er bewegt den Regler nicht). Schwarze Tasten 1 bis 8: mute. Weiße Tasten 1 bis 16: nächstes Pattern (im Song mode tun sie nichts: der Song entscheidet, und der lila Kasten zeigt den nächsten Takt des Songs). {r:FUNC Tipp}: MUTE-Modus, oder alle unmuten. {o:FILL Tipp}: SOLO-Modus, oder alle Solos löschen. Keine p-locks. |

ALL FX aus schaltet die beiden D/W-Sends von PERFORM und den Master-Low-Cut stumm; die eigenen sends der Tracks arbeiten weiter. Mutes und Solos teilen sich PERFORM, die Pattern-Seite und der GLO-Mixer; Solos werden nicht gespeichert und enden, wenn ein Preset geladen wird. Der gewählte Modus (MUTE oder SOLO) bleibt, wenn du die Seite verlässt und zurückkommst. Auf den schwarzen Tasten blinkt ein stummer Track, ein Solo-Track blinkt schneller; die weiße Taste des laufenden Patterns blinkt langsam; die Tasten blitzen bei einem Hit nicht auf PERFORM, der Pattern-Seite und dem GLO-Mixer. Die Effektseiten sind global (alle Tracks teilen sie): SELECT läuft durch PERFORM, REVERB, DELAY, REVERB 2, DELAY 2; auf PERFORM bewegt ALGORITHM den Regler SOUND MORPH.

### SEL, ENV, LFO, EDIT (die Stimmen-Seiten)

Alle vier sind Track-Seiten: p-locks und chance funktionieren auf ihnen.

| Button | Knob 1 · 2 · 3 · 4 | Auch auf dieser Seite |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = none) · RATE · RANDOM | FUNC + knob 4 (der lila Button): der gewählte Track bekommt einen neuen zufälligen Sound (nur die 21 Sound-Einstellungen; der Zufall erreicht nie die maximale Distortion, und je höher das level des Tracks über seinem Standard liegt, desto niedriger diese Obergrenze (1 zu 1); von Hand kannst du ihn trotzdem ganz aufdrehen). Knob 4 allein zeigt nur einen Hinweis. **ALTER**: Halte eine Track-Taste (schwarze Tasten 1 bis 8) und drehe knob 4: eine kleine Änderung am Sound dieses Tracks (etwa 6 % jedes Bereichs; level, pan, sends und Auswahlen bleiben). Solange du die Taste hältst, steht auf dem lila Button ALTR statt RNDM. Bei gestopptem Sequencer hörst du den veränderten Sound, wie beim einzelnen Zufall; während das Pattern läuft, hörst du ihn im Pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ verschieben die Frequenz um eine Oktave. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · CHOKE button · ATTACK · DECAY | {r:FUNC + knob 2 nach rechts}: der Track tritt in die choke group ein; nach links: verlässt sie. Knob 2 allein zeigt nur eine Meldung. ALGORITHM nach rechts: der CHOKE-Bildschirm. {r:FUNC, Tipp auf EDIT}: DELETE AUTOMATION? (OCT+ ja, OCT- nein). |
| **CHOKE** (EDIT, ALGORITHM nach rechts) | - | Schwarze Tasten 1 bis 8: blau = in der Gruppe. Ein Hit eines Tracks der Gruppe stoppt die anderen sofort, so wie eine geschlossene Hi-Hat eine offene stoppt. ALGORITHM nach links: zurück. Mit dem Preset gespeichert. |

DELETE AUTOMATION entfernt die p-locks und die aufgenommene Bewegung des gewählten Tracks im laufenden Pattern (andere Tracks, andere Patterns und chances bleiben; Undo funktioniert). FUNC + EDIT gehalten und dann ACCENT, FILL oder PLAY zu drücken ist das Kopieren der Seite, kein Löschen.

### GLO

Tipp = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM nach rechts auf GLOBAL).

| Seite | Knob 1 · 2 · 3 · 4 | Auch auf dieser Seite |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (wie stark die Velocity jedes davon bewegt) · RANDOM ALL | {r:FILL + knob 4}: ein neuer zufälliger Sound für alle 8 Tracks, so sicher wie der Zufall einer Track (Level und Pan bleiben, die Distortion erreicht nie das Maximum). Knob 4 allein zeigt nur einen Hinweis. Kein Rückgängig. Track-Seite: p-locks funktionieren. Der Button RANDOM ALL ist eine Raute (das einzelne RANDOM auf SEL ist rund), sodass man die beiden nicht verwechseln kann. **ALTER ALL**: Halte die schwarze Taste 8 (Track 8) und drehe knob 4: eine kleine Änderung an allen 8 Sounds (der Button sagt ALTR, und nichts spielt). |
| **MIXER** | LEVEL der vier angezeigten Tracks | Acht hohe Slider; SELECT wechselt zwischen den Tracks 1 bis 4 / 5 bis 8 und schaltet, wie der blaue Hinweis auf dem Bildschirm sagt, zwischen level / pan um (pan Mitte = rot). Ein Hit lässt seinen Slider aufleuchten. Die Tasten sind die von PERFORM: {r:FUNC Tipp}: MUTE-Modus oder alles entmuten; {o:FILL Tipp}: SOLO-Modus oder alle Solos löschen; schwarze Tasten 1 bis 8 schalten diesen Track stumm (MUTE-Modus) oder solo (SOLO-Modus), ein vom Solo zum Schweigen gebrachter Track ist grau; weiße Tasten 1 bis 16: nächstes Pattern (nicht im Song mode). Ein roter Punkt unter einem Slider = heruntergeregelt, lila = Sidechain-Input. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Master-Kompressor, Ratio 4:1, eine Nadel zeigt die Pegelabsenkung. Standard: nichts komprimiert (0.0 dB / 0.0 dB). Wird nur von SAVE behalten. |
| **GLOBAL** (GLO, nach COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM nach rechts: die Seite MEMORY. GLO nochmal: die Liste SETTINGS. Das TEMPO ist die große Zahl auf einem erhöhten Pad in der Mitte der Seite. Knob 4 wird nicht benutzt. SWING ist nicht mehr auf dieser Seite: er liegt auf SEQ (knob 4), ein Wert für alle Patterns (außer die Einstellung SWING steht auf PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM nach rechts) | - | Eine Batterie zeigt, wie voll der Projektspeicher ist (Patterns, Song, Motion, ARP-Noten). Lila ab 90 %, FULL bei 100 %: Ein Speichern wird dann abgelehnt. ALGORITHM nach links: zurück zu GLOBAL. GLO nochmal: die Liste SETTINGS. |
| **SETTINGS** | Liste (SELECT bewegt) | Zeilen: clock out, notes out, Tonic MIDI channel, output level, USB audio, key light, 4/4 LED, colour theme (GRIGIOTONIC oder NEROTONIC), screen colour, perform look (squares / number), zoom knob, Tonic Engine, name projects, swing, save, autosave, clear pattern, factory reset, performance, cores, about, battery. Die nicht offensichtlichen werden gleich unten erklärt. Änderungen werden etwa anderthalb Sekunden, nachdem du aufhörst, etwas zu berühren, von selbst behalten (der Sequencer muss gestoppt sein). |

Zufall und Alter sind in Kapitel 4 (Zufall und Alter) ganz erklärt, mit einem Spickzettel.

#### GLO settings: die nicht offensichtlichen

Die Einstellungen stehen in der GLO-Liste (SELECT bewegt rauf und runter, ALGORITHM ändert den Wert). Die Standardwerte sind fett.

| Einstellung | Auswahl | Was sie tut |
|---|---|---|
| **OUTPUT** | NORMAL / **LOUD** | LOUD (die Werkseinstellung) macht die Ausgänge des FM-1 um 6 dB heißer (Vollaussteuerung des Codecs) und gibt vor dem Master-Limiter weitere 6 dB Verstärkung dazu; der Limiter hält die Spitzen vom Clipping fern (bei LIMIT an). NORMAL behält 6 dB Headroom: Nutze es, wenn der Sound zu laut ist, und achte auf den Kompressor und den Limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB: Der Computer empfängt, was die Kopfhörer hören, nach dem MASTER-knob. FULL: Der Computer empfängt immer den vollen Pegel, und MASTER ändert nur die eigenen Ausgänge des FM-1 (Lautsprecher, Kopfhörer, Line out). Nutze FULL, um mit vollem Pegel aufzunehmen und trotzdem leise abzuhören. |
| **GLOBAL ACCENT** | **+3**, von +1 bis +10 | Wie stark der Akzent der GESAMT-Akzentzeile (die AC-Spur auf SEQ) ist: +10 = voll (jede Spur, die auf diesem Step spielt, geht mit voller Velocity), +3 = drei Zehntel der Anhebung gegenüber einem normalen Step, +1 = ein Zehntel. Der eigene Akzent einer Spur bleibt voll. Mit dem Projekt gespeichert. |
| **4/4 LED** | OFF / **ON** | ON (die Werkseinstellung): Die weißen Tasten 1, 5, 9 und 13 leuchten schwach, um die vier Schläge des Takts zu markieren (nicht auf PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (die Voreinstellung, auch für ältere Projekte): Auf der Seite PERFORM und auf der Pattern-Seite (SEQ, 2. Druck) ist das Pattern ein erhöhtes blaues Pad (P1); wenn du ein anderes Pattern vormerkst, rutscht das Pad nach links, und rechts blinkt ein lila Pad mit dem nächsten Pattern. NUMBER: die große Pattern-Nummer und ein lila Kasten mit PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (die Werkseinstellung, auch für ältere Projekte): Der knob, den du auf K3 oder K4 drehst, wird dort, wo er sitzt, 35 % größer, und der gedrehte Pan-knob des GLOBAL MIXER wird ebenfalls 90 % größer. NO: Die knobs behalten ihre Größe. Der Wertkasten erscheint in beiden Fällen. Die knobs K1 und K2 liegen unter dem Wertkasten (untere Hälfte), sodass nur K3 und K4 das Wachsen zeigen. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE erfindet den Namen eines gespeicherten Projekts (ALGORITHM = ein anderer). MANUAL: Der Namensbildschirm ist ein Buchstaben-Editor (siehe Kapitel 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (die Werkseinstellung): ein swing für alle Patterns; SWING auf SEQ oder auf GLOBAL zu drehen setzt ihn für jedes Pattern. PER PATTERN: Jedes Pattern behält seinen eigenen swing und der knob ändert nur das laufende Pattern. Beim Wechsel auf GLOBAL wird der swing des laufenden Patterns auf alle kopiert; ein älteres Projekt mit verschiedenen swings wird mit dem swing von Pattern 1 für alle geladen. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC macht die Extras des FM1 TONIC (Track-cuts, sends, Sidechain) grau und stumm, sodass der Sound nur die Einstellungen nutzt, die eine `.mtpreset`-Datei tragen kann (Kapitel 2 und 8). |
| **2ND CORE** | **ON** / OFF | Der Chip des FM-1 hat zwei Kerne, und Tonic teilt das Sound-Rendering zwischen ihnen auf. Es gilt ab dem nächsten Einschalten. Wenn der FM-1 mit zwei Kernen jemals abstürzt, schaltet er sich selbst auf OFF; schalte es hier wieder auf ON. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | Der Skin: GRIGIOTONIC ist der hellgraue, NEROTONIC der dunkle (schwarzer Grund, weiße Wörter). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | Die Lichtfarbe des Skins, für GRIGIOTONIC und NEROTONIC: Rot, Orange, Gelb, Grün, Blau (Standard) oder Violett. Jeder Skin nimmt jede Farbe. |

#### Theme-Spickzettel

| TASTEN | WAS ES TUT |
|---|---|
| {r:GLO} x5 | Einstellungsliste |
| {r:SELECT} | zu THEME gehen |
| {r:ALGORITHM} | den Skin wählen |

### SEQ und ARP

| Seite | Knob 1 · 2 · 3 · 4 | Auch auf dieser Seite |
|---|---|---|
| **SEQ** (1. Druck) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (1 bis 64) · SWING | Weiße Tasten: die steps. SEQ und ARP zeigen einen großen TRACK-Chip mit dem gewählten Track (die Pattern-Seite, SEQ 2. Druck, hat keinen); beim Aufnehmen sitzen ein roter Punkt und REC darin. ALGORITHM: die step-Seiten (je 16; nur mit AUTOSCROLL aus, mit AUTOSCROLL an tut er hier nichts): die Seite (1-16, 17-32 ...) erscheint kurz groß auf dem dritten knob, danach ist der knob wieder FREE LEN. Die Seite bleibt nie auf steps stehen, die es nicht gibt: wird der Loop kürzer als die Seite, auf der du warst, springt sie auf die letzte Seite zurück, die die Länge hat. SELECT: der Track (1 bis 8, dann AC = der globale accent). Einen step halten + ACCENT / FILL: Flags (accent = dunkelblau, fill = gelb, beide = grün). {r:FUNC + SEQ}: Song mode an / aus (mit OCT+ bestätigen). {o:FILL + SEQ}: der SONG-Bildschirm. **SEQ halten** (etwa 0,6 s): jeder Klang, der noch nachklingt, wird ausgeblendet, der Sequencer stoppt, die Seite wechselt nicht. |
| **PATTERN** (SEQ, 2. Druck) | SONG ON / OFF | Schwarze Tasten 1 bis 8 schalten stumm, weiße Tasten 1 bis 16 wählen das nächste Pattern (nicht im Song mode). Eine dunkle Taste = leeres Pattern, schwaches Licht = hat Noten, langsames Blinken = das aktuelle, schnelles Blinken = das nächste (vorgemerkt). {r:FUNC Tipp} und {o:FILL Tipp} wie auf PERFORM. Nochmal SEQ: zurück. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (-3 bis +3; auch OCT- / OCT+) | Der SEQ-Bildschirm, aber jede Taste (weiß und schwarz) spielt die gewählte Stimme wie ein Keyboard. Die C-Tasten (gedimmt) spielen die eigene Tonhöhe der Stimme in Oktave 0. SELECT: die Stimme (1 bis 8). ALGORITHM: die step-Seiten (AUTOSCROLL aus), angezeigt auf dem dritten knob. AUTOSCROLL ist dieselbe Einstellung wie auf SEQ. Mit REC + PLAY nimmt jede Taste den Schlag und seine Note auf (patterns 1 bis 16); die Notenlänge wird nicht aufgenommen, eine aufgenommene Note spielt mit der eigenen Länge des Sounds. SEQ: zurück. {r:FUNC + ARP}: den Song löschen (DELETE SONG?). |

Ein Pattern zu verlängern kopiert, was da ist, in den neuen Teil (8 auf 16 kopiert die steps 1 bis 8 nach 9 bis 16); es zu verkürzen kürzt es nur.

### PLAY, REC, SAVE

| Button | Was er tut |
|---|---|
| **PLAY** | Play und Stop. PLAY startet und stoppt nur. {r:FUNC + PLAY}: das Pattern löschen (es fragt nach); halte es 1 Sekunde gedrückt, und aus CLEAR PATTERN? wird CLEAR ALL PATTERNS? (nach YES geht der Sequencer auf Pattern 1). |
| **REC** | REC, dann PLAY: Live-Aufnahme. Jede schwarze Taste 1 bis 8 schreibt einen trig ihres Tracks auf den nächsten step; jeder Sound-knob, den du drehst, wird als Automation aufgenommen. Nicht auf PERFORM und der Pattern-Seite. {r:FUNC + REC}: QUANTIZED REC (Standard) / UNQUANTIZED REC (der Hit behält sein genaues Timing, innerhalb des steps); während der Wiedergabe schaltet es auch die Aufnahme ein. |
| **SAVE** | Siehe Kapitel 5. {r:FUNC + SAVE}: Quick save. {r:FUNC + HOME}: umbenennen. |

### Button-Kombinationen

Jede Kombination aus Buttons und Tasten, gruppiert nach dem Button, den du zuerst hältst. Die schwarze Taste 9 ist ACCENT, 10 ist FILL, 11 ist FUNC. {r:Rot} = FUNC gehalten, {o:orange} = FILL gehalten. Die letzte Spalte sagt, wo es funktioniert. **„Jede Seite“ heißt jede Seite außer ARP und PERFORM**: Auf ARP sind FUNC, ACCENT und FILL Keyboard-Tasten, und auf PERFORM sind FUNC und FILL die Tasten für den MUTE- und SOLO-Modus, ihre Kombinationen funktionieren dort also nicht. Die einzige Ausnahme ist FUNC + PLAY (das Pattern löschen), das auch auf ARP mit gehaltener schwarzer Taste 11 funktioniert. GLO + ACCENT / FILL und die Kombinationen, die nur aus Buttons und knobs bestehen (HOME + SELECT, ENV + ein knob ...), funktionieren.

**FUNC gehalten (schwarze Taste 11)**

| Tasten | Was es tut | Wo |
|---|---|---|
| {r:FUNC + schwarze Taste 1 bis 8} | Schaltet den Track stumm (nochmal = unmute). Es wirkt, wenn du die Taste loslässt. | Jede Seite |
| {r:FUNC + weiße Taste 1 bis 16} | Wechselt zu diesem Pattern (während der Wiedergabe: am Ende des Takts). | Jede Seite; nicht auf dem SONG-Bildschirm oder im Song mode (der Song entscheidet) |
| {r:FUNC + ACCENT} | Kopiert das Pattern. Der Bildschirm sagt PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, jede Pattern-Taste blinkt (ein leeres Pattern schwächer) und SEQ blinkt: Drücke eine Pattern-Taste, und die Kopie landet dort, dieses Pattern wird zum aktuellen. Tippe vor der Wahl FUNC allein, um für viele Einfügungen im Modus zu bleiben. SEQ verlässt den Modus und öffnet die Sequencer-Seite; {r:FUNC + ACCENT} nochmal oder jeder andere Button verlässt ihn ebenfalls. | Jede Seite |
| {r:FUNC + FILL} | Fügt das kopierte Pattern ein, wenn du FILL loslässt. Es fragt PASTE PATTERN? (OCT+ = ja, OCT- = nein). | Jede Seite |
| {r:FUNC + FILL gehalten + weiße Taste} | Fügt das kopierte Pattern sofort in diesen Platz ein (ohne Frage). | Jede Seite |
| {r:FUNC + PLAY} | Löscht das Pattern (es fragt CLEAR PATTERN?). Es startet nicht die Musik. Eine Sekunde gehalten, wird daraus CLEAR ALL PATTERNS? (OCT+ = ja; nach YES geht der Sequencer auf Pattern 1). | Jede Seite, auch ARP (dort schwarze Taste 11 halten, eine Klaviertaste auf ARP: PLAY startet / stoppt nicht, solange sie gehalten wird) |
| {r:FUNC + schwarze Taste 1 bis 8 gehalten, dann ACCENT} | Kopiert den Sound dieses Tracks (nicht seine steps). | Jede Seite |
| {r:FUNC + ACCENT} gehalten, eine schwarze Taste 1 bis 8 gehalten, dann eine weiße Taste | Kopiert nur diesen Track dieses Patterns (der Bildschirm sagt zum Beispiel T3 P5 COPIED) und startet den Kopieren-Einfügen-Modus: Die weißen Tasten blinken, und der Bildschirm sagt PRESS PATTERN TO PASTE. Eine weiße Taste fügt dann nur diesen Track (steps, accents, fills, verzögerte Hits, Noten, Bewegung und chance) in dieses Pattern ein; die anderen Tracks des Patterns bleiben. | Jede Seite |
| {r:FUNC + schwarze Taste 1 bis 8 gehalten, dann FILL} | Fügt den kopierten Sound in diesen Track ein (mute, Lautstärke und pan auch; der Track wird dadurch nicht stummgeschaltet). Keine Frage. | Jede Seite |
| {r:FUNC + schwarze Taste 1 bis 8 gehalten, dann PLAY} | Löscht das Pattern dieses Tracks (es fragt CLEAR TRACK PATTERN?). | Jede Seite |
| {r:FUNC + EDIT oder LFO gehalten, dann ACCENT} | Kopiert diese Seite des gewählten Tracks (nur ihre Parameter). | Seiten mit Track-Parametern (nicht GLO, HOME, SEQ) |
| {r:FUNC + EDIT oder LFO gehalten, dann FILL} | Fügt sie in den gewählten Track ein, auf derselben Seite. | Seiten mit Track-Parametern (nicht GLO, HOME, SEQ) |
| {r:FUNC + EDIT oder LFO gehalten, dann PLAY} | Setzt diese Seite des Tracks auf ihre Werte beim Einschalten zurück. Keine Frage; Undo nimmt es zurück. | Seiten mit Track-Parametern (nicht GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, einmal getippt | DELETE AUTOMATION?: entfernt die p-locks und die aufgenommene Bewegung des gewählten Tracks im laufenden Pattern (es fragt nach). | Jede Seite |
| {r:FUNC + SEQ} | Song mode an / aus (es fragt: OCT+ = ja). | Jede Seite |
| {r:FUNC + SELECT (nach rechts / links drehen)} | Schaltet um, welche Patterns die weißen Tasten erreichen: rechts = Bank 2 (Patterns 17-32), links = Bank 1 (Patterns 1-16). Die obere Leiste sagt PATTERN BANK 1 / 2, rot in Bank 2. Beta: Ein gespeichertes Projekt behält noch nur die Patterns 1-16, die Patterns 17-32 gehen also beim Speichern und Laden verloren. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG?: löscht den ganzen Song und verlässt den Song mode (es fragt nach). | Jede Seite |
| {r:FUNC + HOME} | Benennt das Projekt um und speichert es am selben Platz. | Jede Seite |
| {r:FUNC + SAVE} | Quick save in den geladenen Platz. Keine Frage. | Jede Seite |
| {r:FUNC + REC} | Schaltet zwischen QUANTIZED REC / UNQUANTIZED REC um. Während der Wiedergabe schaltet es auch die Aufnahme ein. | Jede Seite |
| {r:FUNC + OCT- / OCT+} | Nichts. | |
| {r:FUNC + knob 2 (nach rechts / links drehen)} | Der gewählte Track tritt in die choke group ein / verlässt sie. | Nur EDIT, Seite NOISE ENVELOPE |
| {r:FUNC + knob 4} | Ein neuer zufälliger Sound für den gewählten Track. | Nur SEL (PITCH MOD) |

**FILL gehalten (schwarze Taste 10)**

| Tasten | Was es tut | Wo |
|---|---|---|
| {o:FILL + schwarze Taste 1 bis 8} | Schaltet diesen Track solo (eine andere Taste verschiebt das Solo, dieselbe Taste beendet es). | Jede Seite |
| {o:FILL + SEQ} | Zurück zum SONG-Bildschirm von jeder Seite aus (im Song mode; sonst NOT IN SONG MODE). | Jede Seite |
| {o:FILL}, gedrückt und allein losgelassen | Löscht den Takt unter dem Cursor (keine Frage). | Nur der SONG-Bildschirm |
| {o:FILL} + eine weiße Taste gehalten (oder erst FILL, dann weiße Tasten) | Dieser step bekommt einen fill (der Track spielt darüber 2x, 4x oder 8x); nochmal = aus. | Seiten, auf denen weiße Tasten steps sind |
| {o:FILL} gehalten | Die trigs des gewählten Tracks, die einen fill tragen, blinken auf den weißen Tasten (die anderen trigs bleiben an). | Seiten, auf denen weiße Tasten steps sind |
| {o:FILL + knob 4} | Ein neuer zufälliger Sound für ALLE Tracks. | Nur GLO > VELOCITY |
| {r:FUNC + FILL} | Einfügen. Siehe die FUNC-Liste oben. | |

**ACCENT gehalten (schwarze Taste 9)**

| Tasten | Was es tut | Wo |
|---|---|---|
| Weiße Taste gehalten + ACCENT (oder erst ACCENT, dann weiße Tasten) | Dieser step bekommt einen accent (laut); nochmal = aus. | Seiten, auf denen weiße Tasten steps sind |
| ACCENT gehalten | Die trigs des gewählten Tracks, die einen accent tragen, blinken auf den weißen Tasten (die anderen trigs bleiben an). | Seiten, auf denen weiße Tasten steps sind |
| {r:FUNC + ACCENT} | Kopieren. Siehe die FUNC-Liste oben. | |

**GLO gehalten**

| Tasten | Was es tut | Wo |
|---|---|---|
| GLO + ACCENT | Undo. | Jede Seite, auch ARP |
| GLO + FILL | Redo. | Jede Seite, auch ARP |

**HOME gehalten**

| Tasten | Was es tut | Wo |
|---|---|---|
| HOME + SELECT | Das Tempo. | Jede Seite |
| HOME allein gehalten (eine halbe Sekunde) | Die DELAY-Seite. | Jede Seite |
| HOME + weiße Taste | Nichts. | |

**FX gehalten**

| Tasten | Was es tut | Wo |
|---|---|---|
| FX allein gehalten (eine halbe Sekunde) | Die REVERB-Seite. | Jede Seite |

**ENV gehalten**

| Tasten | Was es tut | Wo |
|---|---|---|
| ENV + ein knob | Dieser knob geht auf seinen Wert beim Einschalten zurück. | Seiten mit knobs |
| ENV + weiße Taste | Der accent dieses steps an / aus. | Seiten, auf denen weiße Tasten steps sind |
| ENV + schwarze Taste 1 bis 8 | Spielt diesen Track laut. Bei der Aufnahme: Der step bekommt einen accent. | Jede Seite |

**SAVE gehalten**

| Tasten | Was es tut | Wo |
|---|---|---|
| SAVE + ein knob | Die aufgenommene Bewegung dieses knobs wird vergessen. | Seiten mit knobs |
| Weiße Taste gehalten + SAVE + derselbe knob | Entfernt den p-lock dieses steps für den knob. | Sound-Seiten |

**Eine weiße Taste gehalten (ein step)**

| Tasten | Was es tut | Wo |
|---|---|---|
| Weiße Taste gehalten + knob 1 bis 4 | **P-lock**: Dieser step bekommt seinen eigenen Wert des knobs (3 gelockte knobs pro Track und Pattern). | Sound-Seiten: MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| Weiße Taste gehalten + SELECT | Die chance dieses steps: 5 bis 100 %, dann 1:2, 2:2, 1:3 ... 8:8. | Jede Seite außer PERFORM, dem GLO-Mixer, HOME, SONG, COMP und den Listen |
| Weiße Taste gehalten + ACCENT / FILL | Accent- / fill-Flag. | Siehe ACCENT und FILL oben |

**Eine schwarze Taste gehalten (Track-Taste 1 bis 8)**

| Tasten | Was es tut | Wo |
|---|---|---|
| Schwarze Taste 1 bis 8 gehalten + knob 4 | **ALTER**: eine kleine Änderung am Sound dieses Tracks (der Button sagt ALTR statt RNDM; bei gestopptem Sequencer hörst du sie). | Nur SEL (PITCH MOD) |
| Schwarze Taste 8 gehalten + knob 4 | **ALTER ALL**: eine kleine Änderung an allen 8 Sounds (stumm). | Nur GLO > VELOCITY |

**Transport und anderes**

| Tasten | Was es tut | Wo |
|---|---|---|
| REC + PLAY, dann Tasten und knobs | Live-Aufnahme: Die schwarzen Tasten 1 bis 8 schreiben trigs, die knobs schreiben Automation. | Nicht auf PERFORM und der Pattern-Seite |
| SEQ, gehalten (0,6 s) | Jeder Klang, der noch nachklingt, wird ausgeblendet, der Sequencer stoppt (SOUNDS STOPPED). Die Seite wechselt nicht. | Jede Seite |
| ACCENT + ALGORITHM (drehen) | Der Regler des Klang-Morphs A / B, in feinen Schritten (1 Wert pro Klick, schneller, wenn du schnell drehst). Auf PERFORM bewegt ALGORITHM allein ihn in großen Schritten (4 Werte pro Klick, bis zu 12, wenn du schnell drehst), und der Klang gleitet dazwischen; auf der Pattern-Seite tut das SELECT allein. | Jede Seite |
| OCT- / OCT+ | Die Tonhöhe des gewählten Tracks eine Oktave tiefer / höher. Bei einer Frage: NO / YES. Auf ARP: die Oktave des Keyboards. Auf dem SONG-Bildschirm: OCT- löscht die Zeile, OCT+ fügt eine Zeile hinzu. | Jede Seite |
| Ein Button allein gehalten (etwa eine Sekunde) | Eine Karte sagt, was der Button auf dieser Seite tut, einschließlich seiner Kombinationen. | Jeder Button außer FX und HOME |

## 4. Spielen

- **Steps.** Wähle einen Track, drücke eine weiße Taste, um einen step zu setzen, drücke sie nochmal, um ihn zu entfernen. **Accent** (laut) und **fill** (der Track spielt vier Mal über diesen step): Halte die weiße Taste und drücke ACCENT und / oder FILL (nochmal = Flag aus), oder halte zuerst ACCENT / FILL und drücke weiße Tasten.
- **Patterns.** {r:FUNC + weiße Taste} wechselt das Pattern. {r:FUNC + ACCENT} kopiert, {r:FUNC + FILL} fügt ein (halte FILL und drücke eine weiße Taste, um in diesen Platz einzufügen), {r:FUNC + PLAY} löscht. Das Einfügen des Patterns fragt **PASTE PATTERN?** (OCT+ = ja, OCT- = nein), und das Löschen fragt CLEAR PATTERN?. Mit zusätzlich gehaltener schwarzer Taste 1 bis 8 kopieren, fügen sie ein und löschen nur diesen Track; das Einfügen des Sounds eines Tracks oder einer Seite, das Einfügen mit FILL und einer weißen Taste und der Kopieren-Einfügen-Modus fügen sofort ein, ohne Frage.
- **Kopieren-Einfügen im Fluss.** Nach {r:FUNC + ACCENT} sagt der ganze Bildschirm in großen blauen Buchstaben **PRESS PATTERN TO PASTE** und **PRESS SEQ TO EXIT**. Jede Pattern-Taste blinkt (ein Pattern mit Noten blinkt hell, ein LEERES Pattern blinkt schwächer, das kopierte bleibt an) und der Button **SEQ** blinkt ebenfalls. Drücke eine Pattern-Taste, und die Kopie landet dort, dieses Pattern wird zum aktuellen, und der Modus endet. Um an vielen Stellen einzufügen, **tippe vor der Wahl FUNC allein**: Der Modus bleibt, und das aktuelle Pattern ändert sich nicht. Um den Modus zu verlassen, drücke **SEQ**: Es öffnet die **Sequencer-Seite**, nicht die Pattern-Seite (der nächste SEQ-Druck ist wieder normal). Jeder andere Button verlässt ihn ebenfalls, ebenso nochmal {r:FUNC + ACCENT} (der Bildschirm sagt COPY MODE OFF). {r:FUNC + ACCENT} halten und eine weiße Taste drücken = dieses Pattern ist die Kopie. Nicht verfügbar auf PERFORM und der Pattern-Seite, wo FUNC der MUTE-Modus ist.
- **A / B-Klang-Morph.** Ein Regler überblendet alle Tracks zwischen ihrem Sound A und ihrem Sound B (ALGORITHM auf PERFORM, SELECT auf der Pattern-Seite, ACCENT + ALGORITHM sonst); jeder Track kann auf der Seite NOISE FILTER, knob 4, auf A oder B gesperrt werden. Siehe *A / B-Klang-Morph und Sperre*.
- **Die Klänge stoppen.** Halte SEQ etwa eine halbe Sekunde (langer Druck), und jeder Klang, der noch nachklingt, wird sofort ausgeblendet, und der Sequencer stoppt (SOUNDS STOPPED). Die Seite wechselt nicht, und ein kurzer Druck auf SEQ wechselt die Seite wie bisher. So bleibt dir ein langer, lauter Klang erspart. Deshalb hat SEQ keine Hilfekarte mehr.
- **Alter.** Eine kleine Änderung an einem Sound: Halte auf SEL eine Track-Taste (schwarze Tasten 1 bis 8) und drehe knob 4, oder halte auf GLO > VELOCITY die schwarze Taste 8 und drehe knob 4, um alle acht Tracks zu verändern.
- **Mute und Solo.** {r:FUNC + schwarze Taste 1 bis 8} schaltet stumm (nochmal = unmute). {o:FILL + schwarze Taste 1 bis 8} schaltet diesen Track solo (eine andere Taste verschiebt das Solo, dieselbe Taste beendet es). Solos werden nicht gespeichert und enden, wenn ein Preset geladen wird. Nicht auf ARP.
- **P-locks und chance.** Halte eine weiße Taste und drehe auf einer Stimmen-Seite einen knob: Dieser step bekommt seinen eigenen Wert, jeder andere step behält den Sound. Während der Wiedergabe hörst du es, wenn der step das nächste Mal drankommt. Um einen zu entfernen: Halte den step, halte SAVE, drehe denselben knob. Ein Track hält 3 gelockte knobs pro Pattern (der Bildschirm sagt 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL, wenn kein Platz mehr ist). Halte einen step und drehe SELECT: seine chance, von 100 % in 5-%-Schritten abwärts, dann 1:2, 2:2, 1:3 ... 8:8. Während du drehst, füllt die chance den ganzen Bildschirm (TRIG % und der step), groß, sodass du sie sofort ablesen kannst.
- **Chains.** Ein Pattern kann so markiert werden, dass es am Ende ins nächste läuft (nach Pattern 8 kommt 1). Ein Flag zählt nur bei einem Pattern mit Noten. Ein Preset mit Chains wird spielend durch sie hindurch geladen (SONG ON); Knob 1 der Pattern-Seite von SEQ schaltet es aus, und das Pattern läuft in der Schleife.
- **Song mode.** {r:FUNC + SEQ}, mit OCT+ bestätigen (OCT- = zurück). Wenn es noch keinen Song gibt, öffnet sich der PATTERNS-Bildschirm: Weiße Tasten 1 bis 16 fügen Patterns hinzu, OCT- (oder FUNC + eine weiße Taste) nimmt das letzte weg, OCT+ ist OK. PLAY spielt einen Takt pro Pattern, in der Schleife. Dieselbe Geste verlässt den Song mode. Auf dem **SONG-Bildschirm** (eine Zeile pro Takt) ist knob 1 = der Takt, knob 2 = sein Pattern, knob 3 = Wiederholungen (x1 bis x16, danach LOOP = bis du stoppst); ALGORITHM drehen bewegt den Takt wie knob 1; weiße Tasten schreiben ein Pattern in den Takt unter dem Cursor und rücken weiter (an = das Pattern hat Noten, aus = leer, das des Takts unter dem Cursor blinkt); auf PERFORM sagt ein blinkender lila Kasten PATTERN n = das Pattern, das der Song am Ende dieses Takts spielt (die weißen Tasten tun im Song mode nichts); OCT+ fügt eine Zeile nach dem Cursor ein; OCT- oder FILL (gedrückt und losgelassen) löscht die Zeile sofort (der zuletzt gelöschte Takt = der Song wird gelöscht und der Song mode endet). {r:FUNC + ARP} löscht den ganzen Song.

### Patterns

Ein **Pattern** ist eine Schleife des Sequencers: bis zu 64 Steps für jeden der 8 Tracks, mit ihren Accents, Fills, P-Locks und aufgenommenen Knob-Bewegungen. Bank 1 enthält die Patterns 1 bis 16; Bank 2 enthält die Patterns 17 bis 32 (Beta: Ein gespeichertes Projekt behält noch nur die Patterns 1 bis 16).

**Die Pattern-Tasten.** Halte FUNC, dann werden die weißen Tasten 1 bis 16 zu den Patterns 1 bis 16 (17 bis 32 in Bank 2). {r:FUNC + SELECT} nach rechts oder links gedreht wechselt die Bank; die obere Leiste sagt PATTERN BANK 1 / 2, rot in Bank 2. Auf der Pattern-Seite (SEQ, 2. Druck) zeigen die Tasten die Patterns: Eine dunkle Taste ist leer, ein schwaches Licht hat Noten, langsames Blinken ist das Pattern, das jetzt läuft, schnelles Blinken ist das nächste, das auf das Taktende wartet.

**Das Pattern wechseln.** Während die Musik läuft, startet das neue Pattern am Ende des Takts, die Musik reißt also nie ab. Auf PERFORM und auf der Pattern-Seite wählen die weißen Tasten das nächste Pattern ohne FUNC. Im Song mode entscheidet der Song, und diese Tasten tun nichts.

**Kopieren, einfügen, löschen.** {r:FUNC + ACCENT} kopiert das Pattern, in dem du bist, {r:FUNC + FILL} fügt die Kopie darin ein (es fragt vorher), {r:FUNC + PLAY} löscht es (es fragt vorher); halte {r:FUNC + PLAY} 1 Sekunde gedrückt, und es fragt CLEAR ALL PATTERNS? (nach YES geht der Sequencer auf Pattern 1). Mit zusätzlich gehaltener schwarzer Taste 1 bis 8 gelten dieselben drei Griffe nur für diesen Track.

**Einen Track eines Patterns kopieren.** Halte {r:FUNC + ACCENT}, halte eine Track-Taste (schwarze Tasten 1 bis 8) und drücke eine weiße Taste (ein Pattern): Dieser Track dieses Patterns wird kopiert (der Bildschirm sagt zum Beispiel T3 P5 COPIED), und der Kopieren-Einfügen-Modus startet wie bei einem ganzen Pattern. Eine weiße Taste fügt dann nur diesen Track (steps, accents, fills, verzögerte Hits, Noten, Bewegung und chance) in dieses Pattern ein; die anderen Tracks des Patterns bleiben.

**Kopieren und einfügen im Lauf.** {r:FUNC + ACCENT} startet auch den Kopieren-Einfügen-Modus: Alle Pattern-Tasten blinken, und der Bildschirm sagt PRESS PATTERN TO PASTE. Drücke eine Pattern-Taste, und die Kopie landet sofort dort, ohne Frage. Um in viele Patterns einzufügen, tippe vor der Wahl FUNC allein an; SEQ verlässt den Modus. Es funktioniert, während der Song läuft.

**Nicht auf jeder Seite.** Auf ARP sind FUNC, ACCENT und FILL Keyboard-Tasten, und auf PERFORM sind FUNC und FILL die Tasten MUTE und SOLO, deshalb gehen diese Kombinationen dort nicht.

#### Patterns-Spickzettel

| TASTEN | WAS ES TUT |
|---|---|
| {r:FUNC + weiße Taste} | Pattern wechseln |
| {r:FUNC + SELECT} (drehen) | Bank 1 / 2 |
| {r:FUNC + ACCENT} | kopieren |
| {r:FUNC + FILL} | einfügen (OCT+ = ja) |
| {r:FUNC + FILL} + weiße Taste | fügt sofort dort ein |
| {r:FUNC + ACCENT}, FUNC antippen, Pattern-Tasten | an vielen Orten einfügen (SEQ = verlassen) |
| {r:FUNC + ACCENT} gehalten + weiße Taste | dieses Pattern ist die Kopie |
| {r:FUNC + PLAY} | löschen (OCT+ = ja) |
| {r:FUNC + PLAY} 1 s gehalten | ALLE Patterns löschen (OCT+ = ja) |
| {r:FUNC + ACCENT} gehalten + schwarze Taste 1-8 gehalten + weiße Taste | diesen Track dieses Patterns kopieren (dann fügen die weißen Tasten ihn ein) |
| {r:FUNC + schwarze Taste 1-8} gehalten + ACCENT / FILL / PLAY | dieser Track: Sound kopieren / einfügen / Pattern löschen |
| Weiße Taste (PERFORM, Pattern-Seite) | nächstes Pattern |

### Alles kopieren und einfügen

Eine Geste macht alles: {r:FUNC + ACCENT} kopiert, {r:FUNC + FILL} fügt ein, {r:FUNC + PLAY} löscht. Was die Geste trifft, hängt davon ab, was du zusätzlich hältst: nichts = das ganze Pattern; eine Track-Taste (schwarze Tasten 1 bis 8) = dieser Track; EDIT oder LFO = eine Seite des Sounds eines Tracks.

**Das ganze Pattern.** {r:FUNC + ACCENT} kopiert das Pattern, in dem du bist. {r:FUNC + FILL} fügt es in das Pattern ein, in dem du bist (es fragt PASTE PATTERN?, OCT+ = ja). Um sofort in ein anderes einzufügen, halte {r:FUNC + FILL} und drücke eine weiße Taste (ohne Frage). {r:FUNC + PLAY} löscht das Pattern (es fragt); 1 Sekunde gehalten fragt es CLEAR ALL PATTERNS?.

**Ein Pattern als Kopie, und viele Einfügungen.** Halte {r:FUNC + ACCENT} und drücke eine weiße Taste: dieses Pattern ist die Kopie. Nach dem Kopieren sagt der Bildschirm PRESS PATTERN TO PASTE: alle Pattern-Tasten blinken, drücke eine, und die Kopie landet dort. Tippe FUNC allein, um im Modus zu bleiben und mehrmals einzufügen; SEQ (es öffnet die Sequencer-Seite) oder jeder andere Button verlässt ihn. Es geht, während die Musik spielt und während der Song spielt.

**Die Steps eines Tracks in einem Pattern.** Halte {r:FUNC + ACCENT}, halte eine Track-Taste und drücke eine weiße Taste: dieser Track dieses Patterns wird kopiert (der Bildschirm sagt zum Beispiel T3 P5 COPIED) mit seinen Steps, Akzenten, Fills, Verschiebungen, Noten, Motion und Chance. Im Kopier-Einfüge-Modus fügt eine weiße Taste nur diesen Track in dieses Pattern ein; die anderen Tracks bleiben. {r:FUNC + Track-Taste gehalten, dann PLAY} löscht die Steps dieses Tracks im aktuellen Pattern (es fragt CLEAR TRACK PATTERN?).

**Der Sound eines Tracks.** {r:FUNC + Track-Taste gehalten, dann ACCENT} kopiert den Sound (alle Seiten, nicht die Steps). Wähle den anderen Track, und {r:FUNC + seine Taste gehalten, dann FILL} fügt den Sound ein, mit Mute, Lautstärke und Pan, ohne Frage (der Track wird dadurch nicht stummgeschaltet).

**Eine Seite eines Sounds.** Halte auf einer Sound-Seite EDIT oder LFO und drücke {r:FUNC + ACCENT} (kopieren), {r:FUNC + FILL} (in den gewählten Track einfügen, gleiche Seite) oder {r:FUNC + PLAY} (zurück auf die Werte beim Einschalten, ohne Frage). Nur auf Seiten mit Track-Werten (nicht GLO, HOME, SEQ).

**Nicht überall, und Rückgängig.** Auf ARP sind FUNC, ACCENT und FILL Tasten der Tastatur, und auf PERFORM und der Pattern-Seite sind FUNC und FILL die Tasten MUTE und SOLO: dort gehen diese Kombinationen nicht. GLO + ACCENT macht rückgängig und GLO + FILL stellt wieder her, auf jeder Seite: ein ungewolltes Einfügen oder Löschen lässt sich zurücknehmen.

#### Kopieren-und-Einfügen-Spickzettel

| TASTEN | WAS ES TUT |
|---|---|
| {r:FUNC + ACCENT} | das Pattern kopieren |
| {r:FUNC + FILL} | einfügen (PASTE PATTERN?, OCT+ = ja) |
| {r:FUNC + FILL} gehalten + weiße Taste | sofort in dieses Pattern einfügen |
| {r:FUNC + ACCENT}, FUNC antippen, Pattern-Tasten | an vielen Stellen einfügen (SEQ = raus) |
| {r:FUNC + ACCENT} gehalten + weiße Taste | dieses Pattern ist die Kopie |
| {r:FUNC + PLAY} | das Pattern löschen (OCT+ = ja) |
| {r:FUNC + PLAY} 1 s gehalten | ALLE Patterns löschen (OCT+ = ja) |
| {r:FUNC + ACCENT} gehalten + Track-Taste gehalten + weiße Taste | diesen Track dieses Patterns kopieren (dann fügen die weißen Tasten ihn ein) |
| {r:FUNC + Track-Taste} gehalten, dann PLAY | die Steps dieses Tracks löschen |
| {r:FUNC + Track-Taste} gehalten, dann ACCENT | den Sound dieses Tracks kopieren |
| {r:FUNC + andere Track-Taste} gehalten, dann FILL | den Sound in diesen Track einfügen |
| {r:FUNC + EDIT oder LFO} gehalten, dann ACCENT / FILL / PLAY | diese Seite des Track-Sounds kopieren / einfügen / zurücksetzen |
| {r:FUNC + EDIT} angetippt | DELETE AUTOMATION? (die Motion des Tracks) |
| GLO + ACCENT / GLO + FILL | rückgängig / wiederherstellen |

### Zufall und Alter

Zwei Wege zu neuen Sounds. Der Zufall (RANDOM) gibt einem Track einen ganz neuen Sound; ALTER verschiebt einen Sound nur ein wenig (etwa 6 % jedes Bereichs).

**Zufall, ein Track.** Drücke auf SEL (der PITCH-MOD-Seite) {r:FUNC + knob 4} (der lila Button, RNDM): der gewählte Track bekommt einen neuen Zufallssound. Nur die 21 Sound-Einstellungen ändern sich: Level, Pan und Sends bleiben, und der Zufall erreicht nie die maximale Verzerrung (je höher das Level des Tracks über dem Standard liegt, desto niedriger diese Grenze). Bei gestopptem Sequencer hörst du den neuen Sound. Knob 4 allein zeigt nur eine Erinnerung.

**Zufall, alle 8 Tracks.** Drücke auf GLO > VELOCITY {o:FILL + knob 4} (der RANDOM-ALL-Button, eine Raute; das einzelne RANDOM auf SEL ist rund): alle 8 Tracks bekommen einen neuen Sound, mit derselben Sicherheit (Level und Pan bleiben, Verzerrung nie am Maximum). Knob 4 allein zeigt nur eine Erinnerung.

**Alter, ein Track.** Halte auf SEL eine Track-Taste (schwarze Tasten 1 bis 8) und drehe knob 4: eine kleine Änderung am Sound dieses Tracks (etwa 6 % jedes Bereichs; Level, Pan, Sends und Auswahlen bleiben). Solange du die Taste hältst, sagt der lila Button ALTR statt RNDM. Bei gestopptem Sequencer hörst du den geänderten Sound; während das Pattern spielt, hörst du ihn im Pattern.

**Alter, alle 8 Tracks.** Halte auf GLO > VELOCITY die schwarze Taste 8 (Track 8) und drehe knob 4: eine kleine Änderung an allen 8 Sounds (der Button sagt ALTR, und nichts erklingt).

**Welches wann.** Nimm den Zufall, um etwas Neues zu finden, und Alter, um einen Sound zu verfeinern, den du schon magst.

#### Zufalls- und Alter-Spickzettel

| TASTEN | WAS ES TUT |
|---|---|
| {r:SEL}, dann {r:FUNC + knob 4} | Zufallssound, dieser Track |
| {r:GLO}, dann {o:FILL + knob 4} | Zufallssound, alle 8 Tracks |
| SEL, eine Track-Taste (schwarz 1-8) halten + knob 4 | ALTER: eine kleine Änderung, dieser Track |
| GLO, schwarze Taste 8 halten + knob 4 | ALTER: eine kleine Änderung, alle 8 Tracks |
| knob 4 allein | nur eine Erinnerung |
### A / B-Klang-Morph und Sperre

Jeder Track hält **zwei Sounds, A und B**, und ein Regler morpht alle acht Tracks zwischen ihnen: Am linken Ende hörst du A, am rechten Ende hörst du B, und dazwischen eine weiche Überblendung.

**Der Regler.** Drehe auf der Seite PERFORM den ALGORITHM-knob; drehe auf der Pattern-Seite (SEQ, 2. Druck) den SELECT-knob. Halte auf jeder anderen Seite ACCENT und drehe ALGORITHM. Die Seite PERFORM zeigt ihn auch als Regler SOUND MORPH unter der Pattern-Nummer. Auf den anderen Seiten zeigt die obere Zeile den Regler und den Akku; halte FUNC, um das Pattern, die Bank und den Track zu sehen.

**Die A / B-Leiste.** Im Header ist der Regler eine dicke Leiste, die immer von der Mitte aus beginnt: Die blaue Füllung läuft von der Mitte nach links (mehr A) oder nach rechts (mehr B), eine Marke zeigt, wo sie endet, und ein großes A und B stehen an den beiden Seiten (die Seite, die klingt, ist der helle Buchstabe). Während der Sequencer läuft, pulsiert die Leiste im Tempo. Sie folgt, wie schnell du drehst: Langsam gedreht bewegt sie sich 1 Wert pro Klick (feine Kontrolle), schnell gedreht beschleunigt sie, sodass du die ganze Leiste in wenigen Klicks durchquerst.

**Deinen B-Sound machen.** Stelle den Regler an das rechte Ende und bearbeite. Wenn der Regler auf einem der beiden Sounds steht, änderst du diesen Sound. Überall sonst wandert der ältere der beiden Sounds dorthin, wo der Regler steht, und die anderen knobs des Tracks behalten, was du hörst, sodass nichts springt. LEVEL, PAN und die SENDS werden nicht gemorpht, und eine Einstellung, die du wählst (zum Beispiel eine Wellenform), schaltet in der Hälfte um.

**A / B IDENTICAL, ALTER B?** Wenn du den Regler bewegst, während Sound B auf jedem Track noch derselbe ist wie Sound A, fragt der FM-1 **ALTER B?** (der Bildschirm sagt A / B IDENTICAL), damit B nicht aus Versehen eine Kopie von A ist. OCT+ = ja: Sound B aller acht Tracks bekommt eine kleine Variation (dieselbe Größe wie ALTER: etwa 6 % jedes Bereichs; level, pan, sends und Auswahlen bleiben), Sound A und der Regler bleiben, wo sie sind, sodass du sofort morphen kannst. OCT- (oder HOME) = nein: Der Regler bewegt sich trotzdem. Die Frage kommt jedes Mal, wenn du den Regler bewegst, während A und B gleich sind, aber nachdem sie gekommen ist, wartet sie 15 Sekunden, bevor sie wieder kommen kann, was du auch geantwortet hast. Wenn auch nur eine Einstellung eines Tracks in B anders ist als in A, kommt die Frage nicht. Der MIDI-CC 115 fragt nie.

**Einen Track sperren.** Auf der Seite NOISE FILTER (LFO-Button) ist knob 4 die Sperre des gewählten Tracks: Drehe nach rechts für OPEN, dann A, dann B (nach links drehen, um zurückzugehen; ENV gehalten + drehen = OPEN). Ein gesperrter Track ignoriert den Regler und spielt seinen eigenen A- oder seinen eigenen B-Sound, und was du bearbeitest, geht nur in diesen Sound. Die anderen Tracks folgen weiter dem Regler. Die Sperre wird mit jedem Pattern gespeichert, ein Patternwechsel bringt also sofort die Sperren des neuen Patterns. Ein Pattern zu löschen löscht seine Sperren.

**Speichern.** Beide Sounds werden mit dem Projekt gespeichert, mit dem Autosave, den Backups und jedem SAVE-AS-Preset. Die Sperren sind nicht Teil eines SAVE-AS-Presets. Ältere Projekte und Presets werden so geladen, wie sie waren.

### Aufnahme und Sequencer-Modus

Es gibt zwei Wege, Noten in ein Pattern zu bringen: die **step-Eingabe** (du setzt die steps einzeln, die Musik kann stehen oder laufen) und die **Live-Aufnahme** (du spielst die Tasten und drehst die knobs, während das Pattern läuft). Dieser Teil ist der Step-Sequencer. Die Live-Aufnahme folgt unten.

#### Der Step-Sequencer

Der Sequencer hat 16 Patterns pro Projekt, dazu eine zweite Bank mit 16 (Patterns 17 bis 32, eine Beta: {r:FUNC + SELECT} wechselt die Bank, die obere Leiste sagt PATTERN BANK 1 / 2; ein gespeichertes Projekt behält noch nur die Patterns 1-16). Jedes Pattern hat 8 Tracks, und jeder Track hat bis zu 64 steps. Die weißen Tasten 1 bis 16 sind die 16 steps der Seite, die du siehst; die schwarzen Tasten 1 bis 8 sind die Tracks.

| Du willst | Du tust |
|---|---|
| Einen Track wählen | Schwarze Taste 1 bis 8 (sie spielt den Track auch). Auf der SEQ-Seite wählt auch SELECT den Track (1 bis 8, dann AC = der globale accent). Auf der ARP-Seite wählt SELECT die Stimme. |
| Einen step setzen oder entfernen | Weiße Taste. |
| Einen step laut machen (**accent**) | Halte die weiße Taste und drücke ACCENT (nochmal = aus). Oder halte zuerst ACCENT, dann drücke weiße Tasten. Accent = dunkelblau. |
| Einen step zu einem **fill** machen | Halte die weiße Taste und drücke FILL (nochmal = aus). Oder halte zuerst FILL, dann drücke weiße Tasten. Fill = gelb, accent und fill zusammen = grün (rot im Grigiotonic). Ein gefüllter step spielt mehrmals innerhalb seines steps; GLO > FILL RATE legt fest, wie oft (2x, 4x oder 8x; vier Mal, wenn du es nicht änderst). |
| Einem step eine **chance** geben | Halte die weiße Taste und drehe SELECT: von 100 % in 5-%-Schritten abwärts, dann 1:2, 2:2, 1:3 ... 8:8. |
| Einem step einen eigenen Klangwert geben (**p-lock**) | Halte die weiße Taste und drehe einen knob auf einer Sound-Seite. Die ganze Erklärung steht unten bei der Live-Aufnahme. |
| Die Pattern-Länge ändern | SEQ-Seite, knob 1 = FIXED LEN (8, 16, 32 oder 64 steps), knob 3 = FREE LEN (jede Länge von 1 bis 64). |
| Die anderen steps sehen | ALGORITHM dreht die step-Seiten (1-16, 17-32 ...). Die Seite erscheint kurz groß auf dem dritten knob. Mit AUTOSCROLL an folgt die Seite dem laufenden step (ALGORITHM tut dann nichts). Eine Seite, die das Pattern nicht hat, wird nie gezeigt. |
| Den Groove swingen lassen | SEQ-Seite, knob 4 = SWING (0 = gerade, 100 = ein schwerer Shuffle). Der swing ist standardmäßig global: ein Wert für alle Patterns (stelle die GLO-Einstellung SWING auf PER PATTERN, damit jedes Pattern seinen eigenen bekommt). GLOBAL > SWING ist dasselbe Bedienelement. |
| Die step-Länge ändern | GLO > QUANTIZATION: das Raster des Patterns, 1/8 bis 1/32. Ein feineres Raster bedeutet kürzere steps. |
| Das Pattern wechseln | {r:FUNC + weiße Taste 1 bis 16}: Während der Wiedergabe wechselt es am Ende des Takts. |
| Kopieren, einfügen, löschen | {r:FUNC + ACCENT} kopiert, {r:FUNC + FILL} fügt ein, {r:FUNC + PLAY} löscht. Mit zusätzlich gehaltener schwarzer Taste nur dieser Track. Siehe Kapitel 4, Patterns. |
| Einen Track wie ein Keyboard spielen | Die ARP-Seite: Jede Taste spielt die gewählte Stimme. Mit REC + PLAY nehmen die Tasten den Schlag und seine Note auf (siehe Live-Aufnahme). |

Zu den leuchtenden Tasten: Die weißen Tasten zeigen die steps des gewählten Tracks, und der laufende step kippt um; die Lichter werden am Ende von Kapitel 4 erklärt.

#### Live-Aufnahme

Die Live-Aufnahme schreibt, was du spielst, während das Pattern läuft: die trigs der schwarzen Tasten und die Bewegungen der knobs.

1. Drücke **REC**. Der Bildschirm sagt RECORD ON: KEYS + KNOBS (nochmal REC: RECORD OFF).
2. Drücke **PLAY**. Solange der Sequencer steht, wird nichts geschrieben. {r:FUNC + REC} während der Wiedergabe schaltet die Aufnahme sofort ein.
3. Spiele. Jede schwarze Taste 1 bis 8 schreibt einen trig ihres Tracks, und jeder Sound-knob, den du drehst, wird als Automation aufgenommen, in das Pattern, das gerade läuft. Es funktioniert auf jeder Seite außer PERFORM und der Pattern-Seite, wo die schwarzen Tasten Mute-Buttons sind.

Die Aufnahme fügt nur hinzu: Ein trig, den du spielst, wird gesetzt, aber kein vorhandener trig wird entfernt. Um steps zu entfernen, drücke ihre weißen Tasten; {r:FUNC + PLAY} löscht das Pattern.

**Quantized und unquantized.** {r:FUNC + REC} schaltet zwischen beiden um (der Bildschirm sagt QUANTIZED REC oder UNQUANTIZED REC).

| | QUANTIZED REC (Standard) | UNQUANTIZED REC |
|---|---|---|
| Wohin der trig geht | Auf den nächsten step: Wenn du weniger als einen halben step vor dem nächsten triffst, geht er auf den nächsten step. Die step-Länge ist GLO > QUANTIZATION. | Auf den step, der läuft, wenn du triffst. |
| Timing | Genau auf dem step. | Der step bleibt auf dem Raster, aber er merkt sich, wie spät innerhalb des steps du getroffen hast, und spielt ihn so spät. Ein Treffer, der weniger als etwa 1,5 % eines steps zu spät kommt, bleibt auf dem Raster. Bis zu 96 solche Treffer werden gemerkt. |
| REC-Licht | Stetig im Stillstand, im Beat blinkend während der Wiedergabe. | Zwei schnelle Blinks, dann ein langsamer, immer wieder. |

**Accents.** Halte ENV und schlage eine schwarze Taste an: Dieser step wird mit einem accent aufgenommen. (Die Taste spielt auch laut.)

**Die ARP-Seite.** Jede Taste spielt die gewählte Stimme mit einer Tonhöhe (die C-Tasten sind die eigene Tonhöhe der Stimme), und der Sound spielt seine eigene Länge. Mit REC + PLAY nimmt die Taste den trig und seine Note auf (NOTE +3 erscheint auf dem Bildschirm), aber nicht die Länge: Der step spielt die eigene Länge des Sounds. Die Noten werden für die Patterns 1 bis 16 behalten, eine Note pro Track und step.

**Automation: einen knob aufnehmen.** Drehe einen Sound-knob einer Stimmen-Seite, während du aufnimmst und abspielst:

- Die steps, auf denen du ihn drehst, bekommen seinen Wert. Eine Pause von bis zu 4 steps zwischen zwei geschriebenen steps wird mit einer geraden Linie gefüllt, sodass ein langsamer Sweep keine Löcher hat. Die steps, die du nicht berührt hast, behalten, was sie hatten.
- Während du drehst, hörst du den knob. Beim nächsten Durchlauf hörst du die aufgenommenen Werte; der knob bewegt sich zwischen den steps weich.
- Wenn du den knob drehst, während du abspielst, aber nicht aufnimmst, gewinnt dein Wert für einen Durchlauf, und die Aufnahme bleibt.
- **Limit: 3 knobs pro Track in jedem Pattern.** Der Bildschirm sagt 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, wenn du einen vierten drehst. MOTION FULL heißt, dass das ganze Projekt keinen Platz mehr für mehr hat. Die chance eines steps zählt nicht zu den 3.

**Automation oder p-lock?** Sie sind dasselbe, am selben Ort gespeichert, und teilen sich dieselben 3 knobs pro Track und Pattern. Ein **p-lock** ist ein step: Halte eine weiße Taste und drehe einen knob (spielend oder gestoppt), und nur dieser step bekommt den Wert. Eine **Automation** ist eine aufgenommene Bewegung über viele steps.

| Du willst | Du tust |
|---|---|
| Aufnahme an, dann abspielen | REC, dann PLAY |
| Aufnahme an während der Wiedergabe | {r:FUNC + REC} |
| Quantized / unquantized | {r:FUNC + REC} nochmal |
| Einen trig aufnehmen | Schwarze Taste 1 bis 8 (ARP: jede Taste, mit ihrer Note) |
| Einen accent aufnehmen | ENV halten, schwarze Taste |
| Einen knob aufnehmen | Einen Sound-knob drehen |
| Einen step per p-lock sperren | Die weiße Taste halten, einen knob drehen |
| Die aufgenommenen Bewegungen und locks eines knobs in diesem Pattern vergessen | SAVE gehalten, diesen knob drehen |
| Den lock eines knobs für einen step entfernen | Den step halten, SAVE halten, denselben knob drehen |
| Die p-locks und aufgenommenen Bewegungen des gewählten Tracks im laufenden Pattern löschen | {r:FUNC + EDIT}, einmal getippt (es fragt nach) |
| Die chance eines steps setzen | Die weiße Taste halten, SELECT drehen |

### Song mode

Der Song mode spielt deine Patterns in einer gewählten Reihenfolge, einen Takt nach dem anderen. Ein Song ist eine Liste von **Takten**: Jeder Takt sagt, welches Pattern spielt und wie oft (x1 bis x16 oder LOOP). Ein Song hat bis zu 192 Takte und wird mit dem Projekt gespeichert (er braucht Projektspeicher, siehe GLO > MEMORY).

#### Song mode betreten und verlassen

| Du willst | Du tust |
|---|---|
| Den Song mode betreten | **Stoppe** zuerst die Musik (sonst sagt der Bildschirm STOP FIRST). {r:FUNC + SEQ}, dann **OCT+** zum Bestätigen (OCT- oder HOME bricht ab). |
| ... wenn der Song schon Takte hat | Der SONG-Bildschirm öffnet sich, und der Song startet bei Takt 1. |
| ... wenn es noch keinen Song gibt | Der **PATTERNS-Bildschirm** öffnet sich: Weiße Tasten 1 bis 16 fügen dem Song Patterns hinzu, eines nach dem anderen (dasselbe Pattern beliebig oft). OCT- nimmt das letzte weg (ist keines mehr da: abbrechen). **OCT+** macht den Song: ein Takt pro Pattern, und du bist auf dem SONG-Bildschirm. Dann PLAY. |
| Den Song mode verlassen | {r:FUNC + SEQ} nochmal, **OCT+** zum Bestätigen (EXIT SONG MODE?). Die Musik stoppt, und du bist zurück bei den Patterns. |
| Den ganzen Song löschen | {r:FUNC + ARP}, OCT+ = ja (DELETE SONG?). Der Song mode endet. Ohne Song sagt der Bildschirm NO SONG YET. |

#### Der SONG-Bildschirm: den Song bearbeiten

Der SONG-Bildschirm zeigt fünf Takte auf einmal, eine Zeile pro Takt: die Taktnummer, das Pattern (P1, P2 ...) und die Wiederholung (x2 ... oder LOOP). Die Zeile nach dem letzten Takt sagt END. Er hat eine Seite mit knobs:

| Knob | Was er tut |
|---|---|
| **1 BAR** | Bewegt den Cursor auf einen Takt. |
| **2 PATTERN** | Das Pattern des Takts unter dem Cursor (ein Takt auf END wird ein neuer Takt). |
| **3 REPEAT** | Wie oft der Takt spielt: x1 bis x16, dann **LOOP**: Der Takt spielt immer wieder, bis du stoppst, und der Song geht nie zum nächsten Takt weiter. |
| **ALGORITHM** (drehen) | Bewegt den Cursor auf einen Takt, wie knob 1 (er hält bei Takt 1 und bei END an, er springt nicht von einem Ende zum anderen). |

| Du willst | Du tust |
|---|---|
| Ein Pattern in den Takt schreiben | Weiße Taste 1 bis 16 = Pattern 1 bis 16 in jeden Track des Takts unter dem Cursor, und der Cursor rückt zum nächsten Takt. Auf der END-Zeile fügt sie einen Takt hinzu. So kannst du einen ganzen Song schreiben, indem du weiße Tasten drückst. |
| Einen Takt löschen | Drücke **OCT-**, oder drücke **FILL** und lass es los: Der Takt unter dem Cursor wird sofort gelöscht (keine Frage). Der zuletzt gelöschte Takt = der Song wird gelöscht und der Song mode endet. |
| Einen Takt hinzufügen | **OCT+**: eine neue Zeile direkt nach dem Cursor, mit denselben Patterns wie die Zeile davor (eine LOOP-Zeile wird als normale Zeile kopiert), und der Cursor rückt auf sie. Auf der END-Zeile fügt es am Ende eine Zeile hinzu. Ein voller Song (192 Takte) sagt SONG FULL. Auf diesem Bildschirm ändern OCT- / OCT+ nicht die Oktave. |
| Sehen, welche Patterns gefüllt sind | Die 16 weißen Tasten zeigen die Patterns: **an** = das Pattern hat Noten, **dunkel** = leer, und das Pattern des Takts unter dem Cursor **blinkt**. |
| Ein Pattern hören | Die schwarzen Tasten 1 bis 8 spielen ihren Track (und nehmen mit REC + PLAY auf, wie auf HOME). Sie bearbeiten den Song nicht. |
| Von einer anderen Seite zurück zum SONG-Bildschirm | {o:FILL + SEQ}. (Außerhalb des Song mode: NOT IN SONG MODE.) |
| Das Pattern wechseln, während der Song läuft | Geht nicht: Im Song mode entscheidet der Song ({r:FUNC + weiße Taste} tut nichts, ebenso wenig die weißen Tasten auf PERFORM, der Pattern-Seite und dem GLO-Mixer). Bearbeite stattdessen den Takt. |

#### Den Song abspielen

- **PLAY** startet bei dem Takt unter dem Cursor (bei Takt 1, wenn der Cursor auf END steht). Ein Takt mit Wiederholung spielt so oft. Nach dem letzten Takt beginnt der Song wieder bei Takt 1. Während der Wiedergabe zeigt die obere Leiste die Taktnummer.
- **SONG ON / OFF.** Auf der Pattern-Seite (SEQ, 2. Druck) ist knob 1 SONG ON / OFF. OFF hält das Weiterrücken an: Der Takt, der gerade spielt, läuft in der Schleife. ON: Der Song rückt weiter.
- **PERFORM im Song mode** (HOME, 2. Druck): Die große Zahl ist das Pattern, das jetzt spielt, und ein blinkender lila Kasten sagt **PATTERN n**: das Pattern, das der Song am Ende dieses Takts spielt (der nächste Takt; derselbe Takt nochmal bei einer Wiederholung, LOOP oder SONG OFF; Takt 1 nach dem letzten Takt). Der Kasten erscheint nur, wenn dieses Pattern ein anderes ist als das spielende, und nicht im Stillstand oder bei der Aufnahme. Die weißen Tasten tun dort nichts.
- Die Patterns in den Takten spielen so, wie sie sind: step-Seiten, Längen, p-locks und Automation jedes Patterns sind zu hören. Kopieren und Einfügen von Patterns funktioniert, während der Song läuft (siehe Kopieren-Einfügen im Fluss).
- Der SONG-Bildschirm zeigt keinen Wertkasten: Die gedrehte Zelle wird nur hervorgehoben.

#### Song-mode-Spickzettel

| WAS | TASTEN |
|---|---|
| **SONG MODE: BETRETEN** | {r:FUNC + SEQ} (dann OCT+ = ja) |
| **SONG MODE: VERLASSEN** | {r:FUNC + SEQ} nochmal (dann OCT+ = ja) |
| **SONG MODE: BEARBEITEN** | {o:FILL + SEQ} |
| **IM SONG-EDIT: ZEILE HINZUFÜGEN** | **OCT+** |
| **IM SONG-EDIT: ZEILE LÖSCHEN** | **OCT-** |
| **SONG MODE: SONG LÖSCHEN** | {r:FUNC + ARP} (dann OCT+ = ja) |

## 5. Presets und Speichern

**Presets funktionieren in beide Richtungen.** Der FM-1 lädt `.mtpreset`-Presets von **Patternarium** und von **Microtonic**, und die Presets, die du auf dem FM1 TONIC machst, lassen sich zurück nach `.mtpreset` exportieren und im **Microtonic VST** verwenden. Das wurde getestet: Die exportierten Presets öffnen sich und spielen in Microtonic. Der Klang ist sehr, sehr nah am Original, nicht identisch. Import und Export laufen über die Webseite (die Backup-Seite: „Restore my presets“ und „Export my presets as .mtpreset“). Der Song und die Noten eines Platzes sind nicht Teil einer `.mtpreset`. Was der FM1 TONIC hinzugefügt hat (ARP-Noten, späte Treffer, Track-cuts und -sends, Kompressor, reverb, delay, mute), hat in einer `.mtpreset` keinen Platz und bleibt draußen.

Drehe **PRESETS** durch die 30 Plätze: 01 und 02 sind Demo-Presets, 03 bis 30 gehören dir (ein leerer Platz lädt mit Sounds und ohne Pattern: 03 bis 08 haben eigene Sounds, 09 klingt wie 01, 10 wie 02, und so weiter im Kreis). Eine Frage kommt zuerst: OCT+ lädt es, OCT- behält deinen Sound. Das Laden wird während der Wiedergabe abgelehnt.

### Speichern

- **SAVE** zeigt EINEN Bildschirm, SAVE HERE?: die Platznummer und den Namen des Projekts. **SELECT** wählt einen anderen Platz (1 bis 30; Bernstein zeigt, wer ersetzt würde, oder EMPTY PLACE). **ALGORITHM** macht einen anderen erfundenen Namen (mit NAME PROJECTS auf MANUAL öffnet er den Buchstaben-Editor). **OCT+** speichert, **OCT-** bricht ab, HOME verlässt. Wenn seit dem Einschalten nichts geladen wurde, beginnt SAVE beim ersten leeren Platz mit einem erfundenen Namen.
- {r:FUNC + SAVE} speichert per Quick save in den geladenen Platz, ohne nach einem Platz zu fragen, auch während der Wiedergabe. Ein leerer Platz speichert sofort als UNTITLED 01, 02 ...; ein voller fragt OVERWRITE SLOT? (OCT+ ja).
- {r:FUNC + HOME} benennt das geladene Projekt um (ALGORITHM = ein anderer Name, OCT+ speichert, OCT- oder HOME bricht ab). Wenn NAME PROJECTS auf MANUAL steht (GLO settings), wird der Namensbildschirm zu einem Buchstaben-Editor: Knob 4 schaltet durch die Zeichen, OCT+ (der Bildschirm sagt OK) übernimmt den Buchstaben, OCT- löscht den letzten, dann drücke SAVE (höchstens 8 Buchstaben; der Bildschirm zeigt PRESS SAVE und TURN KNOB 4 in großen Buchstaben).
- **Was gespeichert wird.** Bei AUTOSAVE ON wird dein Arbeitsprojekt 4 Sekunden, nachdem du aufhörst, etwas zu berühren, gespeichert, außer dem Kompressor, dem Reverb und dem Delay: Diese werden nur von SAVE behalten, im Preset. PERFORM startet beim Einschalten immer sauber (D/W 0 %, Master-Low-Cut 20 Hz, ALL FX an). AUTOSAVE ist ab Werk OFF: Drücke SAVE (oder FUNC + SAVE), um deine Patterns zu behalten. Die Einstellungen werden trotzdem von selbst behalten, ebenso der Sound, die beiden A / B-Sounds und der Regler (einen Moment nachdem du sie änderst), ein Stromausfall verliert sie also nicht: Nur die Patterns warten auf SAVE. Schalte AUTOSAVE in GLO > SETTINGS auf ON, wenn das Projekt von selbst behalten werden soll. Werkseinstellungen: clock out und notes out aus, Tonic MIDI channel 10, remote MIDI channel aus, CC mode aus (CC CH BASE 1-8), output LOUD, USB audio folgt dem knob, 4/4 LED an, theme GRIGIOTONIC (grau; TONIC ist das dunkelblaue), zoom knob yes, name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. Ein neues Gerät oder ein FACTORY RESET bekommt sie; ein Gerät, das schon ein gespeichertes Projekt hält, behält seine eigenen Einstellungen.

**Sichern, wiederherstellen und leeren (Webseite).** *Back up my presets* lädt ein Zip mit einer Datei pro Platz herunter, von `01_name.tnp` bis `30_name.tnp`; der Song, die aufgenommenen Knob-Bewegungen und die ARP-Noten eines Platzes liegen in derselben Datei, ein Platz ist also immer eine Datei. *Restore my presets* nimmt dieses Zip, einzelne `.tnp`-Dateien oder `.mtpreset`-Dateien und schreibt jede in den Platz aus ihrem Dateinamen (oder in den ersten leeren Platz); eine Datei ohne Song-Teil löscht auch den alten Song und die alten Noten dieses Platzes. Die Nummern 31 bis 40 alter Backups werden mit einer Meldung übersprungen. *Clear all places* leert die Plätze 1 bis 30 und geht erst, nachdem ein Backup heruntergeladen wurde. Drücke vorher STOP am FM-1: er lehnt während der Wiedergabe ab.

#### Speichern-Spickzettel

| WAS | TASTEN |
|---|---|
| **SPEICHERN (fragt SAVE HERE?)** | **SAVE** |
| **IN SAVE HERE?: ANDERER PLATZ** | **SELECT** |
| **IN SAVE HERE?: ANDERER NAME** | **ALGORITHM** |
| **IN SAVE HERE?: SPEICHERN** | **OCT+** |
| **IN SAVE HERE?: ABBRECHEN** | **OCT-** (oder **HOME**) |
| **QUICK SAVE (geladener Platz)** | {r:FUNC + SAVE} |
| **PROJEKT UMBENENNEN** | {r:FUNC + HOME} |
| **EINEN PLATZ LADEN** | **PRESETS**-Regler, dann **OCT+** |

## 6. Lichter, MIDI und USB

- **Lichter.** PLAY leuchtet bei jedem 4. step (rot während der Aufnahme). REC: aus, wenn nicht aufgenommen wird; dauerhaft an im Stillstand (quantized) und im Takt blinkend während der Wiedergabe; zwei schnelle und ein langsames Blinken bei unquantized. Der Button der aktuellen Seite leuchtet. Weiße Tasten zeigen die steps des gewählten Tracks (der laufende step kippt um); 1, 5, 9 und 13 können schwach leuchten (GLO > 4/4 LED). Schwarze Tasten 1 bis 8: der gewählte Track hell (blinkend, wenn stumm), Tracks mit Noten gedimmt, und während der Wiedergabe blinkt die Taste eines Tracks bei jedem seiner Hits (nicht auf ARP, PERFORM, der Pattern-Seite und dem GLO-Mixer, wo die schwarzen Tasten mute und solo zeigen und ruhig bleiben). Mit gehaltener FUNC zeigen die Tasten, welche Patterns und Tracks Noten haben; die Taste des laufenden Patterns blinkt langsam, die eines stummen Tracks schneller und die eines Solo-Tracks am schnellsten (nach der Uhr, also gleichmäßig, was auch der Bildschirm tut). Auf dem SONG-Bildschirm zeigen die weißen Tasten die Patterns (an = hat Noten, aus = leer).
- **Batterie.** Die obere rechte Ecke des Bildschirms zeigt die Batterie in drei Stufen: 3 grüne Segmente = voll, 2 bernsteinfarben, 1 = ein rotes Segment, das blinkt (fast leer); 3 blaue Segmente = Strom über USB. Die Stufe fällt sofort und steigt erst, nachdem sie 3 Sekunden höher geblieben ist. Fällt sie auf Stufe 1, erscheint im Vollbild die Meldung **LOW BATTERY (PLUG YOUR DEVICE)**: Strom anschließen, oder **HOME** drücken, um sie zu schließen. Die Musik spielt darunter weiter, und bis du HOME drückst, werden Tasten, Buttons und knobs nicht gehört. Sie kommt erst wieder, nachdem die Batterie wieder höher war (oder an USB) und erneut auf Stufe 1 fällt.
- **MIDI.** Über USB oder den TRS MIDI IN spielt Kanal 10 standardmäßig die Stimmen mit General-MIDI-Drum-Noten in der Reihenfolge der Stimmen: 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (Velocity = Lautstärke). Eine ankommende Clock wird befolgt; Start, Stop und Continue steuern das Pattern. GLO settings: TONIC MIDI CH (oder OFF), REMOTE MIDI CH (oder OFF, siehe unten), CC MODE und CC CH BASE (Control Changes, siehe unten), CLOCK OUT (Clock und Start / Stop), NOTES OUT (das Pattern als Noten).
- **Remote-Panel.** GLO > REMOTE MIDI CH (standardmäßig OFF) lässt einen zweiten MIDI-Kanal die eigenen Tasten des FM-1 spielen. Die 27 Tasten des Panels sind die 27 Noten von F3 bis G5 (MIDI-Noten 53 bis 79, mittleres C = 60), angeordnet wie eine Klaviertastatur: Die erste Taste, F3, ist Note 53, die letzte, G5, ist Note 79. Ein Note on drückt die Taste, ein Note off lässt sie los, eine lange Note hält die Taste also gedrückt. Alles, was eine Taste auf dem Panel tut, funktioniert genauso: Schwarze Tasten 1 bis 8 wählen oder muten die Tracks, weiße Tasten 1 bis 16 sind die steps oder die Patterns, und die schwarzen Tasten 9, 10 und 11 sind ACCENT (Note 73), FILL (Note 75) und FUNC (Note 78; sie hören auch auf die Noten 96, 95 und 94, siehe Remote-Panel: Buttons und knobs). Ein Akkord ist in jeder Notenreihenfolge in Ordnung: ACCENT, FILL und FUNC werden immer zuerst angewendet, FUNC + ACCENT + eine weiße Taste funktioniert also, wenn die drei Noten zusammen ankommen. All Notes Off (Controller 123) lässt jede Taste los. Noten auf dem Remote-Kanal spielen nicht die Stimmen; gib ihm einen anderen Kanal als TONIC MIDI CH. Noten außerhalb von 53 bis 79 werden ignoriert.

| Taste | Noten |
| --- | --- |
| Weiße Tasten 1 bis 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Schwarze Tasten 1 bis 8 (Tracks) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Schwarze Taste 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control Changes (CC)

Ein Control Change dreht einen knob von außen: Die CC-Nummer ist der **Parameter** (dieselben Nummern für jeden Track) und der **Track** wird auf zwei Arten gewählt. GLO > **CC MODE** entscheidet (standardmäßig OFF: Nichts reagiert auf CC, bis du es einschaltest):

| CC MODE | Was es tut |
| --- | --- |
| OFF | Jeder Control Change wird ignoriert. |
| SELECTED | Ein CC auf dem Kanal des Tonic (TONIC MIDI CH) bewegt den Parameter des **gewählten** Tracks. |
| CHANNELS | Ein Block aus 8 Kanälen, einer pro Track: Der erste Kanal von GLO > **CC CH BASE** ist Track 1, der nächste Track 2, und so weiter (Base 1 = Kanäle 1-8). Jeder Track kann jederzeit bewegt werden, ohne ihn vorher wählen zu müssen. |
| BOTH | Beide zusammen. Liegt der Kanal des Tonic im Block, gewinnt auf diesem Kanal der Block. |

Noten spielen weiterhin die Stimmen auf TONIC MIDI CH, und das Remote-Panel behält seinen eigenen Kanal, gib dem Block also Kanäle, die diese beiden nicht nutzen (der Standardblock 1-8 lässt 10 und 11 frei). Ein CC bewegt den Wert wie der knob, sodass Bildschirm, SAVE und Autosave folgen; er öffnet nicht das große Rad, er lockt keinen step und wird nicht aufgenommen. Ein CC 0-127 ist das 0-127 des knobs; ein Dreifach-Schalter (Wellenform, Filtermodus, Hüllkurvenmodus) teilt den Bereich in drei. In der CLASSIC-Engine ignorieren die Extras (low cut, high cut, reverb send, delay send, chorus send) CC wie ihre grauen knobs.

**CC pro Parameter** (dieselben Nummern für jeden Track):

| CC | Parameter | CC | Parameter |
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
| 114 | CHORUS SEND | 115 | A / B SLIDER (das ganze Kit) |

CC 115 ist der Regler des Klang-Morphs A / B (0 = A, 127 = B). Es ist ein einziger Regler für alle acht Tracks, er funktioniert also auf jedem Track und jedem Kanal, den der CC-Modus annimmt, und der Klang gleitet zum neuen Punkt, sodass ein stufiger Controller kein Treppenrauschen erzeugt.

### Remote-Panel: Buttons und knobs (CC und Noten pro Button und knob)

Das Remote-Panel (GLO > REMOTE MIDI CH) hat auch die **14 Buttons** und die **7 knobs** des FM-1, sodass ein Controller mit Pads und knobs alles drücken und drehen kann. Diese Nachrichten werden **nur auf dem Remote-Kanal** gehört, und nur, wenn REMOTE MIDI CH nicht OFF ist. Sie brauchen kein CC MODE. Ein Pad-Druck ist genau der Druck des Buttons: Ein Antippen, ein gehaltener Button und jede Button-Kombination funktionieren wie auf dem Panel (ein Pad halten und eine Taste drücken, FUNC + ein Button und so weiter), und ein Button, der von einem Pad gedrückt wird, wechselt die Seite, wie es der echte tut. Die Lichter kommen auch zurück: Solange der Remote-Kanal an ist, sendet der FM-1 für jedes Button-Licht, das sich ändert, ein Note on (leuchtet) oder Note off (dunkel), auf derselben Note wie das Pad, sodass ein Controller, der seine Pads per MIDI beleuchtet, zeigt, welcher Button leuchtet und welcher blinkt.

**Noten und CC pro Button** (Note on oder CC 64-127 = gedrückt, Note off oder CC 0-63 = losgelassen):

| Button | Note | CC | Button | Note | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT und FILL** sind die schwarzen Tasten 11, 9 und 10 des Panels, sie können also auf drei Arten gedrückt werden:

| Taste | Note (eine Taste des Panels) | Note | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

Die Noten und CC 94 bis 96 stehen in der Reihenfolge ACCENT, FILL, FUNC von oben. Die Lichter von ACCENT, FILL und FUNC gehen auf den Noten 96, 95 und 94 aus.

**CC pro knob** (die knobs haben keinen eigenen Wert: Ein Controller dreht sie):

| Knob | Absoluter CC (0-127) | Relativer CC |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Absolut.** Sende den knob eines Controllers, wie er ist (0-127). Der erste Wert sagt dem FM-1 nur, wo der knob steht, damit beim Einschalten nichts springt; danach ist jede Änderung des Werts eine Drehung des FM-1-knobs. K1 bis K4 bewegen sich pro Schritt des Controllers um einen Schritt, sodass eine volle Drehung eines Controller-knobs den ganzen Bereich 0-127 eines FM-1-knobs durchläuft. SELECT, ALGORITHM und PRESET wählen zwischen wenigen Dingen, sie brauchen also 4 Schritte des Controllers für einen Klick.
- **Relativ.** Der Controller sendet 64 für keine Drehung, 65 für einen Klick nach rechts, 63 für einen Klick nach links (der Modus, der bei Arturia-Controllern Relative #1 heißt). Nutze das, wenn der knob kein Ende haben soll.
- Die knobs funktionieren auf jeder Seite und in jeder Frage, wie die echten (der PRESET-knob wählt in einer Frage das Preset, ACCENT + ALGORITHM bewegt den A / B-Regler, und so weiter). Die knob-Beschriftungen jeder Seite (K1 bis K4) sind dieselben wie auf dem Panel.
- All Notes Off (Controller 123) auf dem Remote-Kanal lässt jede Taste und jeden Button los.

### Einen Digitakt oder Digitone anschließen

Die USB-Buchse des FM-1 und die des Digitakt oder Digitone sind beide „Device“-Buchsen, sie können also nicht miteinander sprechen. Nutze den MIDI OUT (5-polig) des Digitakt oder Digitone in den TRS MIDI IN des FM-1, mit einem Adapter von 5-poligem MIDI auf 3,5-mm-TRS-MIDI (Typ A oder B: Wenn nichts ankommt, probiere den anderen Typ).

1. Am FM-1: GLO settings, TONIC MIDI CH = 10 (die Stimmen) und REMOTE MIDI CH = 11 (das Panel), oder zwei beliebige verschiedene Kanäle.
2. Am Digitakt oder Digitone: Nutze zwei MIDI-Tracks und stelle ihre Kanäle auf diese beiden Zahlen. Der erste spielt die Stimmen mit den Drum-Noten (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). Der zweite ist das Remote-Panel: Zeichne die Noten der Tabelle oben in sein step-Raster oder den Piano Roll.
3. Ein MIDI-Track spielt bis zu 4 Noten in einem step, mit einer Länge für alle: Die Notenlänge ist, wie lange die Tasten gehalten werden, eine lange Note für FUNC mit anderen Noten auf späteren steps ist also FUNC + diese Tasten, und ein Akkord aus FUNC + ACCENT + einer weißen Taste ist ein step.
4. Um den Sound von den CC-Lanes des Digitakt oder Digitone aus zu bewegen: Stelle GLO > CC MODE = CHANNELS, mache einen MIDI-Track pro Tonic-Track auf den Kanälen 1 bis 8 (oder ab CC CH BASE) und weise seinen CC-Lanes die Nummern der Tabelle oben zu; jeder MIDI-Track hat nur eine begrenzte Zahl von CC-Lanes (16 beim Digitakt II, weniger beim ersten Digitakt), wähle also pro Track die Parameter, die du automatisieren willst.
5. Um dem Tempo und Start / Stop des Digitakt oder Digitone zu folgen, schalte seine MIDI-Clock und den Transport-Ausgang ein; der FM-1 folgt einer ankommenden Clock.

### Einen Arturia BeatStep Pro anschließen

Der BeatStep Pro hat 16 knobs und 16 Pads, und im **Control mode** (der Button CONTROL) kann jeder knob und jedes Pad so eingestellt werden, dass es jede beliebige MIDI-Nachricht sendet. Stelle sie mit Arturias Programm **MIDI Control Center** ein (die Menünamen können in anderen Versionen etwas anders sein). Der FM-1 hat mehr Bedienelemente, als der Pro knobs hat, die Idee ist also zu wählen: Lege die Bedienelemente, die du am meisten nutzt, auf die 16 knobs und die 16 Pads, und spiele den Rest am FM-1 selbst.

Verbinde den Pro per MIDI mit dem FM-1: der 5-polige MIDI OUT des Pro in den TRS MIDI IN des FM-1, mit einem Adapter von 5-poligem MIDI auf 3,5-mm-TRS-MIDI (Typ A oder B: Wenn nichts ankommt, probiere den anderen Typ). Um die Pad-Lichter zurückzubekommen, muss der MIDI OUT des FM-1 auch in den MIDI IN des Pro gehen (die Lichter sind optional). Die USB-Buchsen der beiden sind beide „Device“-Buchsen und können nicht miteinander sprechen, außer du nutzt einen Computer oder eine USB-MIDI-Host-Box dazwischen.

1. Am FM-1: GLO settings, REMOTE MIDI CH = 11 (oder ein beliebiger Kanal, der nicht TONIC MIDI CH ist). Wenn du auch knobs für Sound-Parameter willst, stelle CC MODE = SELECTED (der Kanal des Tonic, TONIC MIDI CH = 10, bewegt die Parameter des **gewählten** Tracks) oder CHANNELS (ein Kanal pro Track).
2. Am Pro, im MIDI Control Center, bei gesetztem Control mode: Wähle für jedes **Pad** den Typ NOTE (oder CC), den Kanal 11 und die Note (oder CC-Nummer) aus der Tabelle *Noten und CC pro Button*; wähle MOMENTARY (der Button ist gedrückt, solange du das Pad hältst). Wähle für jeden **knob** den Typ CC, den Kanal 11 und die CC-Nummer aus der Tabelle *CC pro knob* (absolut), oder die Nummern 60 bis 66 im relativen Modus.
3. Gib für die knobs der Sound-Parameter (die andere CC-Tabelle, *CC pro Parameter*) dem knob den Kanal des Tonic (10 im Modus SELECTED) oder den Kanal des Tracks (Modus CHANNELS) und den CC des Parameters.
4. Sende die Einstellungen an den Pro, schalte ihn auf Control mode und probiere es aus: ein Pad für ENV, dann der knob für K1.

**Ein Layout-Vorschlag.** Das Pad oder der knob, das beziehungsweise der auf dem Panel ist, heißt wie dieses, sodass der Pro zu einer Kopie des FM-1 wird:

| Was | Am Pro | Nachrichten (Kanal 11) |
| --- | --- | --- |
| 6 oder 7 knobs: K1, K2, K3, K4, ALGORITHM, SELECT (und PRESET) | 6 oder 7 der 16 knobs | CC 73 bis 76, 71, 70 (und 72) |
| Deine wichtigsten Parameter, zum Beispiel MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | die anderen 9 oder 10 knobs | der CC aus *CC pro Parameter*, auf dem Kanal des Tonic (CC MODE SELECTED) |
| Die Buttons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | Pads | Noten 80 bis 93 |
| ACCENT, FILL, FUNC | Pads | Noten 96, 95, 94 |

Das sind 17 Pads für 16 Plätze: Lass das aus, das du am wenigsten nutzt (die eigenen Buttons PLAY und STOP des Pro senden MIDI Start und Stop, denen der FM-1 folgt, wenn du seine Clock einschaltest, siehe Digitakt Schritt 5, PLAY und REC können also am FM-1 selbst bleiben), oder nutze die Tasten FUNC, ACCENT und FILL von einem zweiten Controller oder vom FM-1.

- Ein Pad-Druck tut, was das Panel tut: Drücke das Pad für ENV, drehe dann den knob, der K1 ist, und er bewegt den Parameter, den K1 auf der Seite ENV bewegt. Drücke das Pad nochmal, und du bist auf der zweiten Seite, wie beim Button.
- Halte das Pad für FUNC (oder FILL) und drücke ein anderes Pad, um eine Button-Kombination zu nutzen. Die Pads können momentary sein, nicht toggle: Der FM-1 liest „down“ und „up“ des Pads.
- Der FM-1 sendet die knobs nicht zurück. Wenn die knobs des Pro Ringe oder Lichter haben, folgen sie dem FM-1 nicht.

### Ein MIDI-Keyboard anschließen

Der FM-1 kann nicht der Host eines USB-Keyboards sein. Nutze ein Keyboard mit einem 5-poligen MIDI OUT (mit einem Adapter von 5-polig auf TRS in den TRS MIDI IN), oder schicke ein USB-Keyboard über einen Computer oder eine USB-MIDI-Host-Box an die USB-Buchse des FM-1.

1. Am FM-1: GLO settings, REMOTE MIDI CH = der Kanal, auf dem das Keyboard sendet (1 ist der übliche).
2. Spiele die Noten F3 bis G5 (53 bis 79). Halte eine Taste für FUNC (Note 78, F#5), ACCENT (Note 73, C#5) oder FILL (Note 75, D#5) und drücke die anderen: Kopieren, Einfügen, Pattern-Wechsel, mute und solo funktionieren wie auf dem Panel. Ein Keyboard mit 49 Tasten deckt das ganze Panel ab; bei einem kleineren verschiebe es mit den Oktav-Buttons.

- **USB-Audio.** Dasselbe Kabel trägt, was die Kopfhörer hören, nach MASTER, als 2-Kanal-Eingang mit 44,1 kHz, ohne Treiber (GLO > USB AUDIO = FULL sendet den vollen Pegel, was auch MASTER sagt). Im ersten Moment, nachdem eine App ihn öffnet, kann es knacken.

## 7. Installieren, Backup, Wiederherstellen

- **Ausprobieren:** Der [Emulator](https://luigirossi-music.github.io/fm1-tonic/emu/) führt denselben Code im Browser aus.
- **Installieren oder aktualisieren:** Öffne den [Web-Installer](https://luigirossi-music.github.io/fm1-tonic/install/) in Chrome oder Edge, verbinde den FM-1 mit einem USB-Datenkabel, drücke Install und ziehe ihn nicht ab, während er schreibt. Eine andere Firmware behält dein Projekt nicht: Speichere es vorher in eine Datei. „Back to the stock firmware“ unten auf derselben Seite spielt die Firmware von M-VAVE zurück. Das Installieren anderer Firmware geschieht auf eigenes Risiko.
- **Backup:** Die [Backup-Seite](https://luigirossi-music.github.io/fm1-tonic/backup/) speichert das Projekt in eine `.x0b`-Datei (Back up), lädt es zurück (Restore: den FM-1 stoppen, dann RESTORE FROM USB? mit SEL beantworten), exportiert Presets als `.mtpreset`-Dateien und sichert / stellt die Plätze 1 bis 30 wieder her, eine `.tnp`-Datei pro Platz (mit Song und Noten darin). Kommandozeile: `python3 tools/x0x_backup.py backup my-song.x0b` (auch `restore`, `info`).
- **Wenn etwas schiefgeht:** OCT- und OCT+ fünf Sekunden halten = Update-Modus; sie beim Einschalten halten = Hardware-Kalibrierung. Nach einem Absturz startet ein roter CRASH-Bildschirm den FM-1 neu; stürzt er beim Start zweimal ab, geht er in den SAFE MODE (kein Sound, USB funktioniert: im Installer neu installieren; PLAY versucht einen normalen Start). Wenn auch das scheitert, spielt das Mac-Rescue-Skript in `tools/fm1_rescue.sh` die Firmware von M-VAVE zurück (es prüft jede Datei, die es schreibt; es nochmal auszuführen ist sicher).
- **Wenn ein Update abgelehnt wird.** Wenn der FM-1 die Firmware nicht wechselt (zum Beispiel bei „Back to the stock firmware“), zeigt sein Update-Bildschirm 8 Sekunden lang FAILED, eine Fehlernummer mit einem kurzen Grund (zum Beispiel ERROR -5 HEAD DIFFERS) und den Schritt, an dem er stehen blieb, und dann startet der FM-1 wieder FM1 TONIC. ERROR -5 heißt, dass der Startbereich (der „Head“) deines FM-1 nicht der der Firmware ist, zu der du wechseln willst. Bei diesem Fehler zeigt der Bildschirm außerdem 40 Sekunden lang das erste abweichende Byte, wie viele Bytes abweichen und beide Prüfsummen (CRC). Notiere diese Zahlen, wenn du um Hilfe bittest.
- **Ein eigener Bootloader.** Wenn du einen eigenen Bootloader auf den FM-1 gespielt hast (zum Beispiel m-bootloader, mit M-Flasher), kann der Rückweg zur offiziellen Firmware von M-VAVE von der Webseite aus mit ERROR -5 HEAD DIFFERS abgelehnt werden. Spiele zuerst den Standard-Bootloader von M-VAVE zurück (in M-Flasher: FLASH BOOTLOADER, dann STOCK (FROM .FWSC) mit dem offiziellen Paket), und wechsle dann zur Standard-Firmware zurück. Beim FM-1 des Autors hat damit wieder alles funktioniert.
- **Neuere FM-1-Geräte.** Manche neueren FM-1 haben einen anderen Flash-Chip (ID B36014 statt 856014). FM1 TONIC akzeptiert beide, sodass Speichern, Presets, Backup und Restore auch dort funktionieren (noch nicht an einem Gerät mit dem neuen Chip getestet).
- **Vollständiger Text** der Kapitel über Installation, Backup, Rescue und Parameter: `docs/reference/MANUAL_full_wip381.md`.

## 8. Die Engine

Jeder der 8 Tracks ist ein vollständiger Drum-Synthesizer: die Engine des FM1 TONIC, nichts gesampelt. Die 8 Tracks sind identisch und jeder hat dieselben **27 Einstellungen**, pro Track gehalten und mit dem Preset gespeichert. Dieses Kapitel ist die Referenz für alle. Wo eine Einstellung liegt, steht als Button · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

Ein Hit klingt, bis seine Hüllkurven ausgeklungen sind. Ein neuer Hit auf demselben Track schneidet den noch klingenden ab (Drums sind monophon), und ein Track in der choke group wird von den anderen abgeschnitten (3 ms Fade).

**Die knobs sind Kurven, keine Geraden.** Frequenzen, Zeiten und Q sind exponentiell: Die Mitte des knobs ist nicht die Mitte des Werts. Auf dem Bildschirm erscheinen Frequenzen in Hz oder kHz, der pitch mod AMOUNT in Halbtönen (sm) und pan als L / C / R, der OSC/NOISE MIX als zwei Prozentwerte (100.00/00.00 = nur oscillator, 00.00/100.00 = nur Noise); jeder andere knob zeigt eine einfache Zahl von 0 bis 127. Diese Tabelle zeigt, was die Zahlen bedeuten.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequency** (oscillator, Noise-Filter, EQ) | 20 Hz | 114 Hz | 650 Hz | 3,7 kHz | 20 kHz |
| **Decay** (oscillator, Noise, pitch-mod-Abfall) | 10 ms | 57 ms | 0,33 s | 1,8 s | 10 s |
| **Attack** (oscillator, Noise) | 0 | 20 ms | 0,16 s | 1 s | 5 s |
| **Filter Q** | 0,1 | 1,8 | 33 | 600 | 10000 |

Ein Decay ist die Zeit, die der Sound braucht, um bis zur Stille abzufallen (60 dB tiefer).

### Oscillator: der Ton

| Einstellung | Wo | Bereich | Was sie tut |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE ist rein und weich, TRI hohl, SAW hell und schnarrend. |
| **FREQUENCY** | ENV · knob 2 | 20 Hz bis 20 kHz | Die Tonhöhe. Kick etwa 40 bis 70 Hz, Toms 80 bis 250 Hz, Snare-Körper 150 bis 250 Hz. OCT- / OCT+ verschieben sie um eine Oktave. |
| **ATTACK** | ENV · knob 3 | 0 bis 5 s | 0 beginnt sofort. Erhöhe es für ein Anschwellen. Das erste Viertel des knobs liegt unter 20 ms. |
| **DECAY** | ENV · knob 4 | 10 ms bis 10 s | Wie lange er klingt: kurz = Klick oder Tick, lang = Boom. |

### Pitch mod: die Tonhöhe bewegt sich, während der Sound spielt

| Einstellung | Wo | Bereich | Was sie tut |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | Die Art der Bewegung (unten). |
| **AMOUNT** | SEL · knob 2 | 64 = keine; bis zu 8 Oktaven in jede Richtung | Über 64 geht die Tonhöhe nach oben, unter 64 nach unten. Bei DECAY beginnt der Sound so weit entfernt und gleitet zur eingestellten Tonhöhe. |
| **RATE** | SEL · knob 3 | hängt von SHAPE ab | DECAY: wie lange das Gleiten dauert, 10 ms bis 10 s (Kick-Drop = kurz, Laser = lang). SINE: die Geschwindigkeit des Wabberns, 0 bis 2000 Hz; nur die ersten paar Stufen sind ein Vibrato, höher ist FM (Glocken, Zaps), und eine höhere Rate lässt ihn auch länger anhalten. RANDOM: wie schnell die Tonhöhe zufällig wandert, 20 Hz bis 20 kHz; langsam driftet sie, schnell wird sie metallisch. |

### Noise: der Knack und das Zischen

Das Noise ist weißes Rauschen durch einen Filter und eine Hüllkurve. Der oscillator und das Noise sind getrennt: Der MIX entscheidet, wie viel von jedem du hörst.

| Einstellung | Wo | Bereich | Was sie tut |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass behält die Tiefen (Wumms, dunkel), high pass die Höhen (Hat, Zischeln), band pass ein Band um die Frequenz. |
| **FILTER FREQUENCY** | LFO · knob 2 | 20 Hz bis 20 kHz | Wo der Filter arbeitet. |
| **FILTER Q** | LFO · knob 3 | 0,1 bis 10000 | Resonanz. Niedrig = sanft, um knob 64 = eine starke Spitze, hoch = der Filter klingt als Ton mit Tonhöhe: band pass mit hohem Q und kurzer Hüllkurve ist ein gestimmtes Ping (Tom, Cowbell, Block). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP: ein schneller Anstieg und ein natürlicher Abfall, wie beim oscillator. LIN: ein geradliniger Anstieg und Abfall. CLAP: ein paar kurze Bursts, wie Hände. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | 0 bis 5 s | EXP und LIN: der Anstieg. CLAP: wie lange das Noise auf vollem Pegel bleibt, bevor die Bursts beginnen. |
| **ENVELOPE DECAY** | EDIT · knob 4 | 10 ms bis 10 s | Der Abfall. Bei CLAP legt er auch die Lücke zwischen den Bursts fest: kurz = ein schnelles Schnarren, lang = einzelne Claps. |

### Mix, EQ, Verzerrung

| Einstellung | Wo | Bereich | Was sie tut |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | 100.00/00.00 bis 00.00/100.00 | Der Bildschirm zeigt den Anteil des oscillators und den des Noise in Prozent. 100.00/00.00 = nur oscillator, 49.61/50.39 (die Mitte des knobs) = beide mit vollem Pegel, 00.00/100.00 = nur Noise. Ein neuer Track beginnt bei 100.00/00.00: kein Noise, bis du es bewegst. |
| **EQ FREQUENCY** | FX · knob 2 | 20 Hz bis 20 kHz | Die Mitte des einen EQ-Bands. |
| **DIST** | FX · knob 3 | 0 bis 127 | Verzerrung, sehr steil: Das erste Viertel ist eine sanfte Wärme, hinter der Mitte ist sie kräftig, ganz oben ein Fuzz. Sie ist unsymmetrisch, sodass sie Lautheit und Biss hinzufügt. |
| **EQ GAIN** | FX · knob 4 | 64 = flat; 40 dB in jede Richtung | Anhebung oder Absenkung des Bands (breit, eine Glocke). Der EQ kommt **vor** der Verzerrung, erst anzuheben und dann zu verzerren ergibt also einen schwereren Sound als umgekehrt. |

### Velocity: accents, die den Sound verändern

Der Sequencer spielt einen normalen step mit etwa einem Drittel der vollen Velocity und einen accent-step mit voller. Die drei VELOCITY-knobs (GLO · VELOCITY, knobs 1 bis 3) sagen, wie stark ein Teil ihr folgt.

| Einstellung | Wo | Was sie tut |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = der oscillator ignoriert die Velocity. Höher = bei normalen steps wird er leiser, accents bleiben voll. |
| **NOISE** | GLO · knob 2 | Dasselbe für das Noise. |
| **PITCH MOD** | GLO · knob 3 | Dasselbe für den Betrag des pitch mod: Bei normalen steps schrumpft die Bewegung. |

Sie ist steil: Ein kleiner Wert kürzt einen normalen step schon stark, und ab etwa knob 95 verliert ein normaler step diesen Teil ganz. Wenn alle drei auf 0 stehen, klingt ein accent genau wie ein normaler step: Der accent ist nur über diese knobs zu hören. Zum Beispiel hat eine Snare mit hohem VELOCITY OSC ihren Ton nur bei accents und spielt bei normalen steps nur Noise.

### Output: level, pan, cuts, sends

| Einstellung | Wo | Bereich | Was sie tut |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | Stille bis etwa +10 dB (Standard 101 = etwa -2,5 dB) | Die Lautstärke des Tracks. Die Stimme clippt bei Vollaussteuerung: Wenn es knistert, senke sie. |
| **PAN** | HOME · knob 2 | 0 links, 64 Mitte, 127 rechts | Position im Stereobild. |
| **LOW CUT** | HOME · knob 3 | 20 bis 663 Hz | Nimmt die Tiefen weg (12 dB pro Oktave). Bei 20 Hz tut er nichts Hörbares. |
| **HIGH CUT** | HOME · knob 4 | 20 kHz hinunter bis 1 kHz | Nimmt die Höhen weg (12 dB pro Oktave). Ganz rechts = offen. |
| **REVERB SEND** | FX, 2. Druck · knob 1 | 0 bis 127 | Wie viel vom Track in den Reverb geht. |
| **DELAY SEND** | FX, 2. Druck · knob 2 | 0 bis 127 | Dasselbe für das Delay. |
| **CHORUS SEND** | FX, 2. Druck · knob 3 | 0 bis 127 | Dasselbe für den Chorus (ein breiter, voller Chorus). |

Die sends gehen nach den cuts und dem Sidechain ab, vor dem pan, und arbeiten, egal was D/W von PERFORM und ALL FX sagen.

### Rund um die Stimme

Gemeinsam für alle Tracks:

- **Choke group** (EDIT, ALGORITHM nach rechts): Ein Hit eines Tracks der Gruppe stoppt die anderen sofort (geschlossene Hi-Hat stoppt offene Hi-Hat).
- **Sidechain** (FX, 2. Druck): Ein Input-Track regelt die Tracks, die du auf dem SIDECHAIN-Bildschirm wählst, herunter, solange er klingt; er ist ein Kompressor mit seitlichem Eingang; der Threshold-knob (SENDS, knob 4, oder knob 1 auf dem SIDECHAIN-Bildschirm) geht von 0.0 dB (ganz rechts = aus) bis -59 dB, dann -INF.
- **Master Low Cut** (PERFORM · knob 3, 20 bis 663 Hz): ein Low Cut auf dem ganzen Mix, vor dem Kompressor.
- **Kompressor** (GLO · COMP): 4:1, Soft Knee, Attack 0,1 bis 100 ms, Release 10 bis 1500 ms, Threshold -48 bis 0 dB, Make-up 0 bis 24 dB. Ein Limiter danach hält den Ausgang unter der Vollaussteuerung.
- **Reverb** (FX halten): Decay, Tone, Low Cut, Return-Pegel; ein körniger Raum aus der Frühzeit der Digitaltechnik. **Delay** (HOME halten): tempo-synchrone Zeit (1/32 bis 1/2), Feedback, Tone, TAPE (sauber digital bis abgenutztes Band), Low Cut, Return, Ping-Pong.

### Enhanced und classic

22 der 27 Einstellungen trägt ein Patternarium-Preset (die 21 Sound-Einstellungen, level inklusive, plus pan). Fünf sind **Extras des FM1 TONIC**: LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND und CHORUS SEND, ebenso wie die choke group, der Sidechain, die Master-Sektion, p-locks, chance und Microtiming. In **classic** (GLO > settings > TONIC ENGINE) sind die fünf Extras grau und stumm, der Sidechain auch, sodass das, was du baust, nur die Einstellungen nutzt, die eine `.mtpreset`-Datei trägt; die Werte kommen in enhanced zurück. Ein geladenes Patternarium-Preset behält seine genauen Werte, bis du diesen knob drehst.

### Klangrezepte

Das sind Ausgangspunkte: Ändere immer nur einen Wert und höre hin.

#### Kick

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

AMOUNT ist die Tiefe des Abfalls und RATE seine Geschwindigkeit. Für einen Klick stelle MIX 40 auf FX (MIXER), dann LFO: MODE HIGH PASS, FREQUENCY 2.9 kHz, und EDIT: DECAY 15. Für einen längeren Boom erhöhe ENV DECAY.

#### Snare

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | so lassen | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Mehr Knack: Erhöhe MIX. Mehr Körper: Senke MIX. Für leise Ghost Notes stelle GLO (VELOCITY) NOISE auf 30: Normale steps spielen das Noise leiser, und accents spielen es voll.

#### Geschlossene Hi-Hat

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | nicht hörbar (OSC/NOISE MIX 00.00/100.00), so lassen | | | |
| **ENV** (OSCILLATOR) | nicht hörbar (OSC/NOISE MIX 00.00/100.00), so lassen | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | so lassen | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

OSC/NOISE MIX 00.00/100.00 bedeutet nur Noise. Senke die LFO-Frequenz für eine dunklere Hi-Hat.

#### Offene Hi-Hat

Dasselbe wie die geschlossene Hi-Hat, mit **EDIT DECAY 68**. Lege die beiden Hi-Hats in eine **choke group**, damit die geschlossene die offene stoppt: Halte auf jedem der beiden Tracks FUNC und drehe EDIT knob 2 nach rechts.

#### Clap

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | nicht hörbar (OSC/NOISE MIX 00.00/100.00), so lassen | | | |
| **ENV** (OSCILLATOR) | nicht hörbar (OSC/NOISE MIX 00.00/100.00), so lassen | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | so lassen | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Mit diesen Werten bekommst du 3 bis 4 schnelle Bursts in etwa einer Zehntelsekunde. EDIT DECAY niedriger = ein strafferes Schnarren, höher = langsamere, getrenntere Claps und ein längerer Ausklang (75 bis 85). Ein wenig Reverb send (FX, 2. Druck: SENDS) macht daraus einen Raum-Clap.

#### Tom

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Nutze denselben Sound auf anderen Tracks mit einer anderen FREQUENCY (80 Hz für ein Floor Tom, 200 Hz für ein hohes Tom).

#### Zap

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Die Tonhöhe fällt in etwa 0,1 s um 4 Oktaven, und der ganze Zap ist nach etwa 0,15 s vorbei (mit DECAY 75 dauert er etwa 0,6 s). Schicke ihn ans Delay (FX, 2. Druck: SENDS) für einen klassischen Laser.

#### Rimshot

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | so lassen | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Ein kurzer, trockener Klick (etwa 45 ms). Erhöhe DIST für einen härteren Rim; schiebe den MIX nach links für mehr Ton.

#### Sub bass

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Eine tiefe Note von etwa 0,9 s mit einem kleinen Tonhöhenabfall am Anfang und etwas DIST, damit man sie auf kleinen Lautsprechern hört. Ändere FREQUENCY (30 bis 60 Hz) für eine andere Note, oder kürze DECAY für eine lange Kick.

#### Conga

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | so lassen | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Ein runder Ton mit einem sehr kurzen Noise-Schlag (insgesamt etwa 0,2 s). Erhöhe FREQUENCY (zum Beispiel 400 Hz) auf einem anderen Track für eine hohe Conga.

#### Clave

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | so lassen |

Ein trockener, hoher Ton von etwa 0,15 s mit einem kleinen zufälligen Tonhöhenzittern (AMOUNT +24.94 sm, RATE 901 Hz). Ändere FREQUENCY (zum Beispiel 400 Hz bis 1 kHz) für eine andere Stimmung.

#### Synth keys

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | so lassen | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **EDIT** (NOISE ENVELOPE) | nicht hörbar (OSC/NOISE MIX 100.00/00.00), so lassen | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | so lassen |

Fast ein E-Piano, fast ein Synth: eine verzerrte Triangle-Note von etwa 0,7 s. Die eigene Tonhöhe des Tracks ist 725 Hz; spiele sie auf der ARP-Seite und nutze OCT- / OCT+ für andere Oktaven. Mit GLO (VELOCITY) OSC 60 und PITCH MOD 65 klingen normale steps leiser als accents.

#### Japan suspense

| Button | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | so lassen | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | so lassen |

Ein Suspense-Sound von etwa 2,7 s: eine saw-Note, die von oben herabgleitet, gemischt mit pulsierendem, hochpassgefiltertem Noise (EDIT MODE CLAP). Mit GLO (VELOCITY) OSC 82 klingen accents viel lauter als normale steps.

**Tipps.** Um einen Teil allein zu hören, drehe den MIX ganz nach links (100.00/00.00, nur oscillator) oder ganz nach rechts (00.00/100.00, nur Noise). Damit accents den Sound verändern und nicht nur die Lautstärke, erhöhe die GLO-knobs. Um einen Wert nur auf einem step auszuprobieren, halte den step und drehe den knob (p-lock, Kapitel 4). Ein Sound, der dir gefällt, wird von SAVE behalten (Kapitel 5).

## 9. Credits

**FM1 TONIC wird von Luigi Rossi gemacht**, dem Entwickler und kreativen Kopf hinter dieser Firmware: die FM1 Tonic Drum Machine, ihr Sequencer, die Bildschirme, die Presets und die Web-Tools (Emulator, Installer, Backup). Es ist freie Software unter der GNU General Public License, Version 3; wenn du die Firmware weitergibst, musst du ihren Quellcode weitergeben.

**Luigi Rossi online:** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md listet Herkunft und Lizenz jeder Datei auf. Sie baut auf der Arbeit von folgenden auf:

- **libpo32** von Eric Lewis (MIT): der Ausgangspunkt des Drum-Synthese-Codes des FM1 TONIC. Nichts wird gesampelt.
- **X0X** von Charles Vestal, die Firmware, aus der FM1 TONIC gewachsen ist, und die Webseiten (Emulator, Installer, Backup); X0X ist ein Fork von **Felucca** von Leo Kuroshita (@kurogedelic), Hügelton Instruments: die Plattform (Hardware-Schicht, USB, Update-Loader, Installer, Speicher) und das Rescue-Board FM-1-transporter.
- Reverb und Delay sind von **9W9** von athousanddetails portiert, das auf **ER-99** von Matthew Cieplak (GPL-3.0) basiert. Der Master-Kompressor folgt Giannoulis, Massberg und Reiss; der Master-Filter ist das TPT-State-Variable-Filter von Vadim Zavalishin.
- **Melodee** von keremimo und **Jangada** von zednaked: was sie über den zweiten Kern des FM-1 herausgefunden haben.
- Schriften: **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), alle unter der SIL Open Font License.

M-VAVE und FM-1 sind Marken ihrer jeweiligen Inhaber. FM1 TONIC steht in keiner Verbindung zu M-VAVE, Sonic Charge oder Luigi Rossi und wird von ihnen nicht unterstützt.
