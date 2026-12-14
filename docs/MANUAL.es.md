# FM1 TONIC

Inspirado en Microtonic VST de Sonic Charge, FM1 TONIC es un sintetizador de batería de 8 voces donde cada sonido se sintetiza desde cero, sin ningún sample. Combina un motor de percusión profundo con un secuenciador de 1 a 64 steps (con accents, fills y 16 patterns por proyecto), un mixer integrado con level y pan, reverb, delay y un compresor master. Con 30 project places (2 presets de demostración + 28 lugares tuyos) y un flujo de trabajo pensado para el directo, pasa sin esfuerzo de beats rítmicos y contundentes a texturas ambient en evolución.

## Características

**Sonido**

- Sintetizador de batería de 8 voces: cada track tiene su propio oscillator, pitch mod, noise, mix, EQ y distorsión.
- Level y pan por track, y reverb send y delay send por track (más low cut y high cut en el engine Enhanced).
- Engine Enhanced o Classic (Classic = solo los ajustes básicos de sonido, sin los extras de FM1 TONIC).
- Randomizer de track: un sonido nuevo al azar para el track seleccionado, o para los 8 tracks a la vez (RANDOM ALL VOICES).
- ALTER: un pequeño cambio en un sonido, para una pista o para las 8 a la vez (RANDOM lo cambia todo, ALTER solo un poco).
- Morph de sonido A / B: cada pista guarda dos sonidos, A y B, y un slider mezcla las ocho pistas entre ellos; cada pista se puede bloquear en A o en B.
- Choke groups (por ejemplo hi-hat cerrado y abierto).
- Compresor sidechain: una pista (la entrada, por ejemplo el kick) baja las pistas que elijas, con un threshold de 0 dB hasta -INF.

**Secuenciador**

- Secuenciador de 64 steps, 16 patterns por proyecto (más un banco de patterns 2, patterns 17-32, en beta: FUNC + SELECT; un proyecto guardado aún conserva solo los patterns 1-16). Longitud fija de 8, 16, 32 o 64 steps, o longitud libre de 1 a 64.
- Song mode: compases con repeticiones (x1 a x16 o LOOP), que se editan en la pantalla SONG.
- Accent global (+1 a +10) y accent por track, fill con retrig (2x, 4x, 8x) y trig % (chance) en cada step.
- Parameter lock (limitado: 3 knobs por track en cada pattern).
- Record automation (limitado: 3 knobs por track).
- Grabación en vivo, quantized o unquantized. Swing, quantization y tempo.
- Teclado (ARP): toca un track como un teclado, y graba las notas en los steps (un piano roll).
- Copiar y pegar un pattern, el sonido de un track, los steps de un track en un pattern, y un pattern al vuelo mientras suena la canción.
- Mute y solo (en PERFORM y en el mixer de GLO; el modo se queda activado al salir de la página).
- Mantener SEQ (una pulsación larga) detiene todos los sonidos que aún suenan.
- Undo y redo.

**Mezcla e interpretación**

- Mixer master: level y pan de cada track (el punto rojo marca el centro).
- Compresor master.
- Página Performance: 2 efectos master (reverb y delay), un low cut y ALL FX OFF, con el pattern que suena en un pad elevado y el siguiente pattern en un pad morado parpadeante (GLO > PERFORM LOOK).
- Página Memory: cuánta memoria del proyecto está ocupada.
- Indicador de batería (tres niveles, arriba a la derecha) y un aviso LOW BATTERY a pantalla completa.

**Proyectos y guardado**

- 30 project places: 2 presets de demostración (lugares 1 y 2) y 28 tuyos.
- Autosave y quick save.
- Nombre del proyecto: GENERATE o MANUAL. Renombrar el proyecto.
- Copia de seguridad y restauración desde la página web. Exportar e importar presets `.mtpreset`.
- Los presets funcionan en los dos sentidos: carga presets `.mtpreset` de Patternarium y Microtonic, y exporta los tuyos de vuelta para el Microtonic VST (probado; el sonido es muy parecido, no idéntico).

**Pantalla, luces y ajustes**

- Indicador LED 4/4 (teclas blancas 1, 5, 9 y 13), luz de las teclas on u off.
- Caja de valor (un knob que giras muestra su nombre y su valor en una caja), zoom knob (el knob que giras crece un 35 %), tema de color.
- Volumen de salida NORMAL o LOUD. USB audio.

**MIDI**

- Selector de canal MIDI, notes out on u off, clock out on u off.
- Control changes (CC): 27 parámetros de sonido, por track seleccionado o por canal MIDI.
- Panel remoto: toca las teclas del propio FM-1, pulsa sus botones y gira sus knobs desde un teclado externo, un Digitakt o un Arturia BeatStep Pro.

## 1. El panel

![El panel de FM1 TONIC: knobs MASTER, SELECT, PRESETS, ALGORITHM y KNOB 1 a 4; botones FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- y OCT+; teclas negras TRACK 1 a 8, ACCENT, FILL, FUNC; teclas blancas 1 a 16](img/fm1-tonic-panel.svg "")

- **Knobs.** MASTER es el volumen. SELECT cambia de página (en una lista: arriba y abajo; en SEQ y ARP: la pista). PRESETS elige uno de los 30 lugares. KNOB 1 a 4 ajustan los cuatro valores de la página que se ve en la pantalla (el que giras se muestra más grande). ALGORITHM pasa a una segunda página, según la página (en SEQ y ARP cambia la página de steps; las tablas de páginas lo indican). Un pequeño triángulo azul en una esquina inferior de la pantalla significa que hay una segunda página detrás de ALGORITHM: triángulo derecho = gira ALGORITHM a la derecha, triángulo izquierdo = gíralo a la izquierda para volver.
- **Teclas negras.** 1 a 8 son TRACK 1 a 8, 9 es ACCENT, 10 es FILL, 11 es FUNC.
- **Teclas blancas 1 a 16** son los 16 steps de la pista seleccionada. Un pattern puede tener hasta 64 steps, que se muestran de 16 en 16 (ver SEQ). Las teclas son blancas, y la línea azul dentro de cada tecla es su luz: es lo único que se enciende o parpadea (un trig, el step que suena, el LED 4/4).
- **OCT- / OCT+** suben o bajan una octava el tono de la pista seleccionada (en ARP: la octava del teclado). En una pregunta, OCT+ = YES, OCT- = NO. En la pantalla SONG: OCT- borra la línea, OCT+ añade una línea.
- **La barra superior (el header).** En la mayoría de las páginas es tranquila: a la izquierda la **barra A / B** y a la derecha la **batería**. La barra A / B es una barra gruesa que siempre parte del centro: el relleno azul va hacia la izquierda (más del sonido A) o hacia la derecha (más del sonido B), una marca muestra dónde termina, y una A grande y una B grande están a los dos lados (la letra brillante es el lado que suena). Mientras el secuenciador toca, la barra late con el tempo. **Mantén FUNC** para ver los tres chips: [P1] el pattern que suena (en modo song, S y el número del compás; un pattern que espera para empezar parpadea dentro, por ejemplo P1>2), [PATTERN BANK 1 / 2] y [TRACK n] la pista seleccionada (en el banco 2 los chips son rojos), junto con el tempo, el símbolo de play y un punto rojo REC mientras grabas (parpadea como el botón REC). Las páginas PERFORM y ARP mantienen siempre su header completo. Un botón que pulsas muestra su mensaje sobre el header un momento. El nombre de la página no está escrito en la barra.

### Contenido

1. El panel {#s1}
  - Lista completa de funciones
2. Ruta de la señal {#s2}
3. Páginas, botón por botón {#s3}
  - Combinaciones de botones
  - Hoja rápida del tema
4. Tocar {#s4}
  - Patterns
  - Hoja rápida de patterns
  - Copiar y pegar todo
  - Hoja rápida de copiar y pegar
  - Aleatorio y alter
  - Hoja rápida del aleatorio y del alter
  - Modo de grabación y secuenciador
  - Modo song
  - Hoja rápida del modo song
5. Presets y guardado {#s5}
  - Guardar
  - Hoja rápida de guardado
6. Luces, MIDI y USB {#s6}
  - Control changes (CC)
7. Instalar, copia de seguridad, recuperación {#s7}
8. El engine {#s8}
  - Recetas de sonido
9. Créditos {#s9}

---

**Cómo leer las tablas de páginas.** Cada botón tiene una tabla, con una fila por página. El texto normal es lo que hace el control por sí solo. {r:Rojo} es lo que hace con **FUNC** pulsado, {o:naranja} es lo que hace con **FILL** pulsado (a la manera del Digitakt).

**Lo que funciona en todas las páginas** (las tablas siguientes no lo repiten):

| Teclas | Qué hace |
|---|---|
| Tecla negra 1 a 8 | Selecciona la pista y la toca (también durante la reproducción). |
| Tecla blanca 1 a 16 | Los steps: un toque = trig activado, otro toque = desactivado. Un pattern tiene hasta 64 steps, mostrados de 16 en 16. |
| Tecla blanca mantenida + ACCENT / FILL | Ese step recibe un accent / un fill (otra vez = se quita). |
| ACCENT o FILL mantenido | Los trigs de la pista que llevan ese accent / fill parpadean en las teclas blancas (los demás trigs quedan encendidos). |
| {r:FUNC + tecla negra 1 a 8} / {o:FILL + tecla negra 1 a 8} | Silencia la pista (mute) / la deja sola (solo) (otra vez = vuelve). |
| {r:FUNC + tecla blanca} | Cambia de pattern (durante la reproducción: al final del compás). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Copia el pattern / lo pega (pregunta ¿PASTE PATTERN?) / lo borra (pregunta ¿CLEAR PATTERN?). OCT+ = sí, OCT- = no. |
| {r:FUNC + tecla negra 1 a 8 mantenida, luego ACCENT / FILL / PLAY} | Copia el sonido de esa pista / lo pega / borra el pattern de esa pista (pide confirmación). |
| {r:FUNC + SEQ} | Modo song activado / desactivado (pide confirmación). |
| {r:FUNC + SELECT} | Banco de patterns 1 / 2 (patterns 1-16 / 17-32). Beta. |
| {r:FUNC + ARP} | Borra la song (pide confirmación). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Guardado rápido en el lugar cargado / cambia el nombre del proyecto. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + un knob | Ese knob vuelve a su valor por defecto. |
| GLO + ACCENT / GLO + FILL | Deshacer / rehacer (en cualquier página). |
| REC + PLAY, luego teclas y knobs | Grabación en vivo: las teclas negras 1 a 8 escriben trigs, los knobs escriben automatización (3 knobs por pista). |
| PLAY | Inicia y detiene el pattern. |
| OCT- / OCT+ | El tono de la pista una octava abajo / arriba. En una pregunta: NO / YES. En la pantalla SONG: OCT- borra la línea, OCT+ añade una línea. |

Excepciones: en PERFORM, en la página de patterns y en el mixer GLO las teclas negras son botones de mute; en ARP todas las teclas son teclas de teclado. Están todas en la lista siguiente.

**Donde las teclas hacen otra cosa.** Las teclas del panel (teclas negras 1 a 8 = pistas, ACCENT, FILL, FUNC, teclas blancas 1 a 16 = steps) y los atajos de arriba valen en todas las páginas de este manual, salvo en las páginas de esta lista, donde las teclas tienen otra función:

| Página | Qué hacen las teclas ahí |
|---|---|
| **ARP** | Todas las teclas, blancas y negras, son teclas de teclado que tocan la voz seleccionada. |
| **PERFORM, PATTERN** (SEQ, 2ª pulsación), **MIXER GLO** | Las teclas negras 1 a 8 son botones de mute (botones de solo en modo SOLO), no seleccionan la pista. Las teclas blancas 1 a 16 eligen el siguiente pattern. FUNC y FILL, con un toque, cambian entre el modo MUTE y el modo SOLO. |
| **SIDECHAIN** (SENDS, ALGORITHM a la derecha) | Las teclas negras 1 a 8 eligen qué pistas baja el compresor sidechain. |
| **CHOKE** (EDIT, ALGORITHM a la derecha) | Las teclas negras 1 a 8 eligen qué pistas están en el grupo choke. |
| **Pantallas SONG y PATTERNS** (modo song) | Las teclas blancas 1 a 16 escriben un pattern en el compás. FILL borra el compás. |
| **Modo copiar-pegar** (después de FUNC + ACCENT) | Las teclas blancas 1 a 16 son los lugares donde pegar. |
| **FUNC mantenido** | Las teclas blancas 1 a 16 son los patterns 1 a 16 (los patterns 17 a 32 en el banco 2, ver FUNC + SELECT); las teclas se encienden donde un pattern o una pista tiene notas. |

**Cosas que existen solo en algunas páginas.**

| Página | Teclas | Qué hace |
|---|---|---|
| Páginas de sonido: MIXER, SEL, ENV, LFO, EDIT, VELOCITY | Tecla blanca mantenida + knob 1 a 4 | **P-lock**: ese step recibe su propio valor del knob. Tecla blanca mantenida + SAVE + el mismo knob lo quita. Una pista guarda 3 knobs con p-lock por pattern. |
| Todas las páginas menos PERFORM, el mixer GLO, HOME, SONG, COMP y las listas | Tecla blanca mantenida + SELECT | La **chance** de ese step: de 5 a 100 %, luego 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | La frecuencia del oscilador una octava abajo / arriba. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, toque en EDIT}, EDIT o LFO mantenido + {r:FUNC + ACCENT / FILL / PLAY} | Entra / sale del grupo choke; DELETE AUTOMATION?; copia / pega / reinicia esta página de la pista. |
| SEQ | Knobs, SELECT, ALGORITHM, {o:FILL + SEQ} | Ver la tabla de SEQ en el capítulo 3. |
| GLO > VELOCITY | {o:FILL + knob 4}; tecla negra 8 mantenida + knob 4 | Un sonido aleatorio nuevo para TODAS las pistas; ALTER de todas las pistas (un pequeño cambio). |
| SEL | {r:FUNC + knob 4}; una tecla de pista (negra 1 a 8) mantenida + knob 4 | Un sonido aleatorio nuevo para la pista seleccionada; ALTER de esa pista (un pequeño cambio). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (o HOME mantenido + SELECT) | El tempo. |

### Lista completa de funciones

Todo lo que FM1 Tonic puede hacer, en un solo lugar. El capítulo 3 explica cómo.

**El engine de sonido (8 voces)**

- 8 voces de sintetizador de batería; cada sonido se crea desde cero, sin samples.
- Oscilador: seno, triángulo o diente de sierra, de 20 Hz a 20 kHz, con attack y decay.
- Pitch mod: forma decay, seno o aleatoria, con cantidad y velocidad.
- Ruido: un filtro (pasa bajos, pasa banda o pasa altos) con frecuencia y Q, y una envolvente de ruido (exponencial, lineal o clap) con attack y decay.
- Mezcla oscilador / ruido, EQ (frecuencia y ganancia) y distorsión.
- Acentos de velocity que cambian el sonido: cuánto mueve la velocity al oscilador, al ruido y al pitch mod.
- Por pista: nivel, pan, low cut y high cut.
- Engine Enhanced o Classic (Classic = solo los ajustes básicos del sonido).
- Un sonido aleatorio para una pista o para las 8 a la vez; el aleatorio nunca llega a la distorsión máxima.
- ALTER: un pequeño cambio en un sonido (cerca del 6 % de cada rango; el level, el pan, los sends y las opciones no se tocan), para una pista o para las 8 a la vez.
- Morph de sonido A / B: dos sonidos para cada pista y un slider que mezcla las ocho pistas entre ellos (el slider es la barra A / B del header); una pista se puede bloquear en A o en B.
- Grupos de choke (un hi-hat cerrado corta uno abierto).
- 13 Recetas de sonido como punto de partida: kick, snare, closed hat, open hat, clap, tom, zap, rimshot, sub bass, conga, clave, synth keys, japan suspense.

**Efectos**

- Tres efectos de send, con un send en cada pista: reverb, delay y chorus.
- Reverb: decay, tono, low cut y nivel de retorno.
- Delay: tiempo (con valores de tresillo y con puntillo), feedback, tono, desgaste de cinta, low cut, nivel de retorno y ping-pong.
- Chorus: un chorus ancho y lleno, con su propio send en cada pista, mostrado con rombos azules.
- Compresor sidechain: una pista de entrada (por ejemplo el kick) baja las pistas que elijas; umbral de 0 dB hasta -INF; indicador de nivel en vivo de la pista de entrada.
- Compresor master con attack, release, umbral y make-up, y una aguja que muestra la reducción de ganancia.
- Low cut master.

**Actuación**

- Página PERFORM: dry / wet de reverb y delay, low cut master y ALL FX activado / desactivado, el slider SOUND MORPH, y el pattern que suena en un pad elevado (o como un número grande: GLO > PERFORM LOOK).
- Mantener SEQ (una pulsación larga) apaga todos los sonidos que aún suenan.
- Elige el siguiente pattern con las teclas blancas mientras suena la canción.
- Mute y solo (varios solos a la vez) en PERFORM y en el mixer; el modo sigue activo al salir de la página.
- Copiar y pegar un pattern al vuelo mientras suena.
- Toca las voces con las teclas negras mientras suena la secuencia.

**Mixer**

- Mixer master con nivel y pan de las 8 pistas, animación de golpe y la marca roja del pan en el centro.

**Secuenciador**

- Secuenciador de 64 pasos, 16 patterns por proyecto; longitud fija de 8, 16, 32 o 64 pasos, o libre de 1 a 64.
- Banco de patterns 2 (patterns 17 a 32), en beta: un proyecto guardado todavía conserva solo los patterns 1 a 16, así que los patterns 17 a 32 se pierden al guardar y cargar.
- Modo song: compases con repeticiones (x1 a x16 o LOOP), editados en la pantalla SONG.
- Acento (global +1 a +10 y por pista), fill con retrig (2x, 4x, 8x) y trig % (probabilidad) en cada paso.
- Parameter lock y automatización grabada, limitados a 3 knobs por pista en cada pattern.
- Grabación en vivo, cuantizada o sin cuantizar; cuantización, swing (global o por pattern) y tempo.
- Keyboard piano roll: toca una pista como un teclado y graba las notas en los pasos, mostradas como un piano roll.
- Copiar, pegar y borrar un pattern, el sonido de una pista o los pasos de una pista en un pattern; borrar todos los patterns; deshacer y rehacer.

**Proyectos y presets**

- 30 lugares de proyecto (2 presets demo y 28 tuyos), con autoguardado y guardado rápido.
- Nombres de proyecto: generados o escritos a mano.
- Copia de seguridad y restauración desde la página web.
- Presets `.mtpreset` en los dos sentidos: cárgalos y exporta los tuyos.

**Pantalla y ajustes**

- Temas de color, incluida la skin Grigiotonic con knobs horizontales y la skin oscura Nerotonic; el color se elige aparte (SCREEN COLOUR: ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) y vale para las dos.
- Caja de valor: un knob que giras muestra su nombre y su valor en una caja (K1 y K2 en la mitad inferior de la pantalla, K3 y K4 en la mitad superior), la misma caja que tienen los sliders. Con GLO > ZOOM KNOB en YES, el knob K3 o K4 que giras también crece un 35 % donde está.
- PERFORM LOOK: el pattern en pads elevados (por defecto) o el número grande.
- Página Memory: cuánto se ha llenado la memoria del proyecto.
- Indicador de batería y aviso de LOW BATTERY.
- LED 4/4, luz de las teclas, volumen de salida NORMAL o LOUD, audio USB.

**MIDI**

- Canal MIDI, notes out y clock out.
- Control changes: 27 parámetros de sonido (incluido CC 114 = send de chorus), por pista elegida o por canal MIDI, y CC 115 = el slider A / B.
- Panel remoto: toca las teclas del propio FM-1, pulsa sus 14 botones y gira sus knobs desde un teclado MIDI externo, una groovebox o un controlador de pads (Arturia BeatStep Pro).


## 2. Ruta de la señal

![El engine de FM1 TONIC: cada una de las 8 pistas tiene un modulador de pitch y un oscillator, un filtro de noise y un envelope de noise, un mix, una distorsión y un EQ, luego cuts, level y pan; las 8 pistas pasan por el sidechain, el low cut master y el compresor hasta el volumen master; reverb, delay y chorus son efectos de send](img/fm1-engine.svg "Toda la ruta de la señal. La palabra pequeña de cada caja es el botón que abre esa página.")

Cada pista fabrica su sonido desde cero con el engine de batería de FM1 TONIC: un modulador de pitch y un oscillator, un filtro y un envelope de noise, un mix, una distorsión y un EQ, luego los cuts, el level y el pan de la pista; las 8 pistas pasan por el sidechain, el low cut master y el compresor hasta MASTER, con reverb, delay y chorus como efectos de send. El capítulo 8 explica cada ajuste.

**Enhanced y classic.** GLO > settings > Tonic Engine está en **enhanced** por defecto. En **classic** los extras de FM1 TONIC (los cuts de pista, los sends, el sidechain) quedan en gris y no hacen nada, así el sonido usa solo los ajustes que puede llevar un archivo `.mtpreset`. Sus valores se conservan y vuelven con enhanced. Level y pan siguen disponibles en classic. El modo es global, no se guarda en un preset.

## 3. Páginas, botón por botón

Una página con valores de **pista** (los knobs 1 a 4 de las páginas de sonido) pertenece a la pista seleccionada: cambia de pista con una tecla negra 1 a 8 y los valores cambian. EDIT o LFO mantenido + {r:FUNC + ACCENT / FILL / PLAY} copia, pega y reinicia **esta página** de la pista (solo en páginas de pista).

**Vuelves donde lo dejaste.** Cada botón con más de una página (FX, HOME, GLO, SEQ, EDIT) recuerda la página en la que estabas. Ve a la página de otro botón y vuelve a pulsarlo desde donde sea: regresas a la página que dejaste, con su pantalla SIDECHAIN o CHOKE si estaba abierta.

### FX

Pulsar = MIXER → SENDS → MIXER. Mantener (medio segundo) = REVERB. Desde la página de otro botón, FX vuelve a la última página FX que dejaste.

| Página | Knob 1 · 2 · 3 · 4 | También en esta página |
|---|---|---|
| **MIXER** (1ª pulsación) | mix OSC / NOISE · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = plano) | Tecla blanca mantenida + knob: p-lock. SAVE + knob: olvida ese lock o motion. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (en dB, como el de un compresor: todo a la derecha = 0.0 dB = el sidechain no hace nada, hacia la izquierda baja hasta -59 dB, y el último paso a la izquierda es -INF; al girarlo se abre la pantalla SIDECHAIN) | ALGORITHM a la derecha: también la pantalla SIDECHAIN (abajo), donde eliges la entrada. Los sends funcionan diga lo que diga el D/W de PERFORM y ALL FX. El send del chorus muestra rombos azules que salen de detrás del central al subirlo. |
| **SIDECHAIN** (SENDS, ALGORITHM a la derecha) | THRESHOLD · INPUT (pista 1 a 8) | Teclas negras 1 a 8: azul = bajada por el sidechain, gris = no, morado = la entrada. La entrada no se puede bajar. No se baja nada hasta que eliges. La barra azul junto al threshold es el nivel en vivo de la pista de entrada (una marca pequeña retiene el pico); la barra morada de la derecha es cuánto baja el sidechain ahora. ALGORITHM a la izquierda o HOME: volver. |
| **REVERB** (mantener FX) | DECAY · TONE | ALGORITHM a la derecha: REVERB 2. |
| **REVERB 2** | LOW CUT (de lo que entra en la reverb) · RETURN (nivel en la mezcla) | ALGORITHM a la izquierda: volver. |
| **DELAY** (mantener también HOME) | TIME (1/32 ... 1/2, con valores T y con puntillo) · FEEDBACK · TONE · TAPE (el primer octavo = digital limpio, luego cinta con más desgaste) | ALGORITHM a la derecha: DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM a la izquierda: volver. |

El sidechain es un compresor con una entrada lateral: escucha la pista de entrada y baja las pistas elegidas mientras la entrada suena más fuerte que el threshold (fijo: ratio 4:1, soft knee, attack 1 ms, release 30 ms). Un kick largo las baja durante mucho tiempo; una entrada en mute no baja nada; los sends de las pistas también se bajan. Un kick normal empieza a bajarlas hacia -10 dB y fuerte de -25 dB hacia abajo, así que casi todo el trabajo se hace en los tres cuartos izquierdos del knob; en -INF todo lo que toca la entrada las baja lo máximo que puede el compresor. Un punto rojo marca una pista bajada por el sidechain, un punto morado la entrada; el punto sigue la reducción de ganancia real (con el knob todo a la derecha no se baja nada y el punto queda oscuro). Un solo sidechain para todas las pistas, guardado con el preset (un preset hecho con una versión anterior conserva sus números pero suena distinto: el valor antiguo era una profundidad, ahora es un threshold).

### HOME

Pulsar = MIXER 2 → PERFORM → MIXER 2. Mantener = DELAY.

| Página | Knob 1 · 2 · 3 · 4 | También en esta página |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, nunca apagado) · HIGH CUT (de 20 kHz a 1 kHz) | Los dos cuts están en gris en classic. |
| **PERFORM** (2ª pulsación) | REVERB D/W · DELAY D/W (0-100 %, 0 al encender) · MASTER LOW CUT (20-663 Hz) · ALL FX (derecha activado, izquierda desactivado) | El pattern que suena se ve en un pad azul elevado (P1). Cuando hay un pattern en cola, el pad se desliza a la izquierda y un pad morado con el siguiente pattern parpadea a la derecha (con GLO > PERFORM LOOK = NUMBER ves el número grande, y una caja morada que dice PATTERN n). El slider SOUND MORPH está bajo el pattern, encima de los knobs. ALGORITHM: mueve el slider SOUND MORPH (la barra A / B) en pasos grandes; ACCENT + ALGORITHM: en pasos finos. SELECT: sigue a REVERB y DELAY (no mueve el slider). Teclas negras 1 a 8: mute. Teclas blancas 1 a 16: siguiente pattern (en modo song no hacen nada: manda la song, y la caja morada muestra el siguiente compás de la song). {r:FUNC toque}: modo MUTE, o quita todos los mutes. {o:FILL toque}: modo SOLO, o quita todos los solos. Sin p-locks. |

ALL FX en off silencia los dos sends D/W de PERFORM y el low cut master; los sends propios de las pistas siguen funcionando. Los mutes y solos los comparten PERFORM, la página de patterns y el mixer GLO; los solos no se guardan y terminan al cargar un preset. El modo que elegiste (MUTE o SOLO) se queda al salir de la página y volver. En las teclas negras una pista en mute parpadea y una pista en solo parpadea más rápido; la tecla blanca del pattern que suena parpadea despacio; las teclas no destellan con cada golpe en PERFORM, en la página de patterns ni en el mixer de GLO. Las páginas de efectos son globales (todas las pistas las comparten): en REVERB, DELAY, REVERB 2 y DELAY 2 SELECT recorre las cuatro; en PERFORM SELECT sigue a REVERB y ALGORITHM mueve el slider SOUND MORPH.

### SEL, ENV, LFO, EDIT (las páginas de la voz)

Las cuatro son páginas de pista: en ellas funcionan los p-locks y la chance.

| Botón | Knob 1 · 2 · 3 · 4 | También en esta página |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = nada) · RATE · RANDOM | FUNC + knob 4 (el botón morado): la pista seleccionada recibe un sonido aleatorio nuevo (solo los 21 ajustes de sonido; el aleatorio nunca llega a la distorsión máxima, y cuanto más sube el level de la pista sobre su valor por defecto, más baja ese techo (1 por 1); a mano todavía puedes girarlo hasta el final). El knob 4 solo muestra un recordatorio. **ALTER**: mantén una tecla de pista (teclas negras 1 a 8) y gira el knob 4: un pequeño cambio en el sonido de esa pista (cerca del 6 % de cada rango; el level, el pan, los sends y las opciones se quedan). Mientras mantienes la tecla, el botón morado dice ALTR en lugar de RNDM. Con el secuenciador parado oyes el sonido alterado, como con el aleatorio de una pista; mientras el pattern suena lo oyes dentro del pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ mueven la frecuencia una octava. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · botón CHOKE · ATTACK · DECAY | {r:FUNC + knob 2 a la derecha}: la pista entra en el choke group; a la izquierda: sale. El knob 2 solo muestra un mensaje. ALGORITHM a la derecha: la pantalla CHOKE. {r:FUNC, toque en EDIT}: ¿DELETE AUTOMATION? (OCT+ sí, OCT- no). |
| **CHOKE** (EDIT, ALGORITHM a la derecha) | - | Teclas negras 1 a 8: azul = en el grupo. Un golpe de una pista del grupo detiene a las demás al instante, como un hi-hat cerrado detiene a uno abierto. ALGORITHM a la izquierda: volver. Se guarda con el preset. |

DELETE AUTOMATION quita los p-locks y el motion grabado de la pista seleccionada en el pattern que suena (las otras pistas, los otros patterns y las chances se quedan; undo funciona). Mantener FUNC + EDIT y luego pulsar ACCENT, FILL o PLAY es la copia de página, no un borrado.

### GLO

Pulsar = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM right on GLOBAL).

| Página | Knob 1 · 2 · 3 · 4 | También en esta página |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (cuánto mueve la velocity a cada uno) · RANDOM ALL | {r:FILL + knob 4}: un sonido aleatorio nuevo para LAS 8 pistas, igual de seguro que el aleatorio de una pista (el nivel y el pan se quedan, la distorsión nunca llega al máximo). El knob 4 solo muestra un recordatorio. Sin deshacer. Página de pista: los p-locks funcionan. El botón RANDOM ALL es un rombo (el RANDOM de una pista en SEL es redondo), así que no se confunden. **ALTER ALL**: mantén la tecla negra 8 (pista 8) y gira el knob 4: un pequeño cambio en los 8 sonidos (el botón dice ALTR, y no suena nada). |
| **MIXER** | LEVEL de las cuatro pistas mostradas | Ocho sliders altos; SELECT cambia entre las pistas 1 a 4 / 5 a 8 y, como dice la pista azul en pantalla, alterna level / pan (pan centro = rojo). Un golpe ilumina su slider. Las teclas son las de PERFORM: {r:FUNC toque}: modo MUTE, o quitar todos los mutes; {o:FILL toque}: modo SOLO, o borrar todos los solos; las teclas negras 1 a 8 silencian (modo MUTE) o ponen en solo (modo SOLO) esa pista, y una pista que el solo silencia se ve gris; teclas blancas 1 a 16: siguiente pattern (no en modo song). Un punto rojo bajo un slider = bajada por el sidechain, morado = entrada del sidechain. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Compresor master, ratio 4:1, una aguja muestra la reducción de ganancia. Por defecto: nada comprimido (0.0 dB / 0.0 dB). Solo SAVE lo guarda. |
| **GLOBAL** (GLO, after COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM a la derecha: la página MEMORY. GLO otra vez: la lista SETTINGS. El TEMPO es el número grande en un pad elevado en medio de la página. El knob 4 no se usa. SWING ya no está en esta página: está en SEQ (knob 4), un solo valor para todos los patterns (salvo que el ajuste SWING sea PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM right) | - | Una batería muestra cuánta memoria del proyecto está ocupada (patterns, song, motion, notas de ARP). Morado desde el 90 %, FULL al 100 %: entonces se rechaza el guardado. ALGORITHM a la izquierda: vuelve a GLOBAL. GLO otra vez: la lista SETTINGS. |
| **SETTINGS** | lista (SELECT mueve) | Filas: clock out, notes out, canal MIDI de Tonic, output level, USB audio, key light, 4/4 LED, tema de color (GRIGIOTONIC o NEROTONIC), screen colour, perform look (squares / number), zoom knob, Tonic Engine, name projects, swing, save, autosave, clear pattern, factory reset, performance, cores, about, battery. Las que no son obvias se explican justo debajo. Los cambios se guardan solos más o menos un segundo y medio después de que dejes de tocar (el secuenciador debe estar parado). |

El aleatorio y el alter se explican por completo, con una hoja rápida, en el capítulo 4 (Aleatorio y alter).

#### Ajustes de GLO: los que no son obvios

Los ajustes están en la lista de GLO (SELECT sube y baja, ALGORITHM cambia el valor). Los valores por defecto van en negrita.

| Ajuste | Opciones | Qué hace |
|---|---|---|
| **OUTPUT** | NORMAL / **LOUD** | LOUD (el ajuste de fábrica) hace que las salidas del FM-1 suenen 6 dB más fuertes (el fondo de escala del códec) y añade otros 6 dB de ganancia antes del limiter master, que evita que los picos saturen (con LIMIT en ON). NORMAL deja 6 dB de margen: úsalo si el sonido es demasiado fuerte y vigila el compresor y el limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB: el ordenador recibe lo que oyen los auriculares, después del knob MASTER. FULL: el ordenador recibe siempre el nivel completo y MASTER solo cambia las salidas propias del FM-1 (altavoz, auriculares, line out). Usa FULL para grabar a nivel completo y seguir monitorizando bajito. |
| **GLOBAL ACCENT** | **+3**, de +1 a +10 | Qué tan fuerte es el acento de la fila de acento TOTAL (la pista AC en SEQ): +10 = completo (cada pista que suena en ese paso va a velocity máxima), +3 = tres décimas del refuerzo sobre un paso normal, +1 = una décima. El acento propio de una pista sigue siendo completo. Se guarda con el proyecto. |
| **4/4 LED** | OFF / **ON** | ON (el ajuste de fábrica): las teclas blancas 1, 5, 9 y 13 brillan débilmente para marcar los cuatro tiempos del compás (no en PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (por defecto, también para proyectos antiguos): en la página PERFORM y en la página de patterns (SEQ, 2ª pulsación) el pattern es un pad azul elevado (P1); cuando pones otro pattern en cola el pad se desliza a la izquierda y un pad morado con el siguiente pattern parpadea a la derecha. NUMBER: el número grande del pattern y una caja morada que dice PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (el ajuste de fábrica, también para proyectos antiguos): el knob que giras en K3 o K4 crece un 35 % donde está, y el knob de pan girado del GLOBAL MIXER crece también un 90 %. NO: los knobs mantienen su tamaño. La caja de valor se ve en los dos casos. Los knobs K1 y K2 quedan bajo la caja de valor (mitad inferior), así que solo K3 y K4 muestran el crecimiento. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE inventa el nombre de un proyecto guardado (ALGORITHM = otro). MANUAL: la pantalla de nombre es un editor de letras (ver capítulo 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (el ajuste de fábrica): un solo swing para todos los patterns; girar SWING en SEQ o en GLOBAL lo fija en todos los patterns. PER PATTERN: cada pattern guarda su propio swing y el knob solo cambia el pattern que suena. Al pasar a GLOBAL el swing del pattern que suena se copia a todos; un proyecto antiguo con swings distintos se carga con el swing del pattern 1 para todos. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC pone en gris y silencia los extras de FM1 TONIC (cuts de pista, sends, sidechain) para que el sonido use solo los ajustes que puede llevar un archivo `.mtpreset` (capítulos 2 y 8). |
| **2ND CORE** | **ON** / OFF | El chip del FM-1 tiene dos núcleos y Tonic reparte entre ellos el cálculo del sonido. Surte efecto en el siguiente encendido. Si el FM-1 se cuelga alguna vez con dos núcleos, se pone solo en OFF; vuelve a ponerlo en ON aquí. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | La skin: GRIGIOTONIC es la gris claro, NEROTONIC la oscura (fondo negro, palabras blancas). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | El color de la luz de la skin, para GRIGIOTONIC y NEROTONIC: rojo, naranja, amarillo, verde, azul (por defecto) o violeta. Cada skin acepta cada color. |

#### Hoja rápida del tema

| BOTONES | QUÉ HACE |
|---|---|
| {r:GLO} x5 | lista de ajustes |
| {r:SELECT} | ir a THEME |
| {r:ALGORITHM} | elegir la skin |

### SEQ y ARP

| Página | Knob 1 · 2 · 3 · 4 | También en esta página |
|---|---|---|
| **SEQ** (1ª pulsación) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (1 a 64) · SWING | Teclas blancas: los steps. SEQ y ARP muestran un chip TRACK grande con la pista seleccionada (la página de patterns, SEQ 2ª pulsación, no lo tiene); al grabar, un punto rojo y REC están dentro. ALGORITHM: las páginas de steps (de 16 en 16; solo con AUTOSCROLL off, con AUTOSCROLL on no hace nada aquí): la página (1-16, 17-32 ...) aparece grande en el tercer knob un momento y luego el knob vuelve a ser FREE LEN. La página nunca se queda en steps que no existen: si el loop se acorta por debajo de la página en que estabas, vuelve a la última página que tiene la longitud. SELECT: la pista (1 a 8, luego AC = el accent global). Mantén un step + ACCENT / FILL: flags (accent = azul oscuro, fill = amarillo, ambos = verde). {r:FUNC + SEQ}: modo song on / off (confirma con OCT+). {o:FILL + SEQ}: la pantalla SONG. **Mantener SEQ** (unos 0,6 s): todos los sonidos que aún suenan se desvanecen, el secuenciador se para, la página no cambia. |
| **PATTERN** (SEQ, 2ª pulsación) | SONG ON / OFF | Teclas negras 1 a 8: mute; teclas blancas 1 a 16: eligen el siguiente pattern (no en modo song). Tecla apagada = pattern vacío, luz tenue = tiene notas, parpadeo lento = el actual, parpadeo rápido = el siguiente (en cola). {r:FUNC toque} y {o:FILL toque} como en PERFORM. SEQ otra vez: volver. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (-3 a +3; también OCT- / OCT+) | La pantalla SEQ, pero todas las teclas (blancas y negras) tocan la voz seleccionada como un teclado. Las teclas C (tenues) tocan el pitch propio de la voz en la octava 0. SELECT: la voz (1 a 8). ALGORITHM: las páginas de steps (AUTOSCROLL off), mostradas en el tercer knob. AUTOSCROLL es el mismo ajuste que en SEQ. Con REC + PLAY cada tecla graba el golpe y su nota (patterns 1 a 16); la duración de la nota no se graba, una nota grabada suena con la duración propia del sonido. SEQ: volver. {r:FUNC + ARP}: borra la song (¿DELETE SONG?). |

Alargar un pattern copia lo que hay en la parte nueva (de 8 a 16 copia los steps 1 a 8 en el 9 a 16); acortarlo solo lo acorta.

### PLAY, REC, SAVE

| Botón | Qué hace |
|---|---|
| **PLAY** | Reproducir y parar. PLAY solo inicia y detiene. {r:FUNC + PLAY}: borra el pattern (pregunta antes); mantenlo pulsado 1 segundo y ¿CLEAR PATTERN? se convierte en ¿CLEAR ALL PATTERNS? (tras YES el secuenciador va al pattern 1). |
| **REC** | REC y luego PLAY: grabación en vivo. Cada tecla negra 1 a 8 escribe un trig de su pista en el step más cercano; cada knob de sonido que giras se graba como automatización. No en PERFORM ni en la página de patterns. {r:FUNC + REC}: QUANTIZED REC (por defecto) / UNQUANTIZED REC (el golpe conserva su tiempo exacto, dentro del step); si está sonando, también activa la grabación. |
| **SAVE** | Ver capítulo 5. {r:FUNC + SAVE}: quick save. {r:FUNC + HOME}: renombrar. |

### Combinaciones de botones

Todas las combinaciones de botones y teclas, agrupadas por el botón que mantienes primero. Tecla negra 9 = ACCENT, 10 = FILL, 11 = FUNC. {r:Rojo} = FUNC mantenido, {o:naranja} = FILL mantenido. La última columna dice dónde funciona. **«Todas las páginas» significa todas las páginas salvo ARP y PERFORM**: en ARP, FUNC, ACCENT y FILL son teclas de teclado, y en PERFORM FUNC y FILL son las teclas del modo MUTE y SOLO, así que sus combinaciones no funcionan allí. La única excepción es FUNC + PLAY (borrar el pattern), que también funciona en ARP con la tecla negra 11 mantenida. GLO + ACCENT / FILL y las combinaciones hechas solo de botones y knobs (HOME + SELECT, ENV + un knob ...) sí funcionan.

**FUNC mantenido (tecla negra 11)**

| Teclas | Qué hace | Dónde |
|---|---|---|
| {r:FUNC + tecla negra 1 a 8} | Silencia la pista (otra vez = vuelve). Actúa al soltar la tecla. | Todas las páginas |
| {r:FUNC + tecla blanca 1 a 16} | Cambia a ese pattern (durante la reproducción: al final del compás). | Todas las páginas; no en la pantalla SONG ni en modo song (lo decide la song) |
| {r:FUNC + ACCENT} | Copia el pattern. La pantalla dice PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, todas las teclas de pattern parpadean (un pattern vacío más tenue) y SEQ parpadea: pulsa una tecla de pattern y la copia queda ahí, y ese pattern pasa a ser el actual. Pulsa FUNC solo antes de elegir para quedarte en el modo y pegar varias veces. SEQ sale del modo y abre la página del secuenciador; {r:FUNC + ACCENT} otra vez o cualquier otro botón también lo deja. | Todas las páginas |
| {r:FUNC + FILL} | Pega el pattern copiado al soltar FILL. Pregunta PASTE PATTERN? (OCT+ = sí, OCT- = no). | Todas las páginas |
| {r:FUNC + FILL mantenido + tecla blanca} | Pega el pattern copiado en ese lugar al instante (sin pregunta). | Todas las páginas |
| {r:FUNC + PLAY} | Borra el pattern (pregunta CLEAR PATTERN?). No inicia la música. Mantenido 1 segundo se convierte en CLEAR ALL PATTERNS? (OCT+ = sí; tras YES el secuenciador va al pattern 1). | Todas las páginas, también ARP (allí mantén la tecla negra 11, una tecla de piano en ARP: PLAY no inicia / detiene mientras está mantenida) |
| {r:FUNC + tecla negra 1 a 8 mantenida, luego ACCENT} | Copia el sonido de esa pista (no sus steps). | Todas las páginas |
| {r:FUNC + ACCENT} mantenido, una tecla negra 1 a 8 mantenida, luego una tecla blanca | Copia solo esa pista de ese pattern (la pantalla dice, por ejemplo, T3 P5 COPIED) e inicia el modo copiar-pegar: las teclas blancas parpadean y la pantalla dice PRESS PATTERN TO PASTE. Una tecla blanca pega entonces solo esa pista (steps, accents, fills, desfases, notas, motion y chance) en ese pattern; las demás pistas del pattern se quedan. | Todas las páginas |
| {r:FUNC + tecla negra 1 a 8 mantenida, luego FILL} | Pega el sonido copiado en esa pista (también mute, volumen y pan; la pista no queda en mute por eso). Sin pregunta. | Todas las páginas |
| {r:FUNC + tecla negra 1 a 8 mantenida, luego PLAY} | Borra el pattern de esa pista (pregunta CLEAR TRACK PATTERN?). | Todas las páginas |
| {r:FUNC + EDIT o LFO mantenido, luego ACCENT} | Copia esta página de la pista seleccionada (solo sus parámetros). | Páginas que tienen parámetros de pista (no GLO, HOME, SEQ) |
| {r:FUNC + EDIT o LFO mantenido, luego FILL} | La pega en la pista seleccionada, en la misma página. | Páginas que tienen parámetros de pista (no GLO, HOME, SEQ) |
| {r:FUNC + EDIT o LFO mantenido, luego PLAY} | Devuelve esta página de la pista a sus valores de encendido. Sin pregunta; undo lo deshace. | Páginas que tienen parámetros de pista (no GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, pulsado solo | DELETE AUTOMATION?: quita los p-locks y el motion grabado de la pista seleccionada en el pattern que suena (pregunta). | Todas las páginas |
| {r:FUNC + SEQ} | Modo song activado / desactivado (pregunta: OCT+ = sí). | Todas las páginas |
| {r:FUNC + SELECT (girar a la derecha / izquierda)} | Cambia los patterns a los que llegan las teclas blancas: derecha = banco 2 (patterns 17-32), izquierda = banco 1 (patterns 1-16). La barra superior dice PATTERN BANK 1 / 2, en rojo en el banco 2. Beta: un proyecto guardado aún conserva solo los patterns 1-16, así que los patterns 17-32 se pierden al guardar y cargar. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG?: borra toda la song y sale del modo song (pregunta). | Todas las páginas |
| {r:FUNC + HOME} | Cambia el nombre del proyecto y lo guarda en el mismo lugar. | Todas las páginas |
| {r:FUNC + SAVE} | Guardado rápido en el lugar cargado. Sin pregunta. | Todas las páginas |
| {r:FUNC + REC} | Alterna QUANTIZED REC / UNQUANTIZED REC. Durante la reproducción también activa la grabación. | Todas las páginas |
| {r:FUNC + OCT- / OCT+} | Nada. | |
| {r:FUNC + knob 2 (gira a la derecha / izquierda)} | La pista seleccionada entra / sale del grupo choke. | Solo EDIT, página NOISE ENVELOPE |
| {r:FUNC + knob 4} | Un sonido aleatorio nuevo para la pista seleccionada. | Solo SEL (PITCH MOD) |

**FILL mantenido (tecla negra 10)**

| Teclas | Qué hace | Dónde |
|---|---|---|
| {o:FILL + tecla negra 1 a 8} | Deja sola esa pista (otra tecla mueve el solo, la misma tecla lo termina). | Todas las páginas |
| {o:FILL + SEQ} | Vuelve a la pantalla SONG desde cualquier página (en modo song; si no, NOT IN SONG MODE). | Todas las páginas |
| {o:FILL}, pulsado y soltado solo | Borra el compás bajo el cursor (sin pregunta). | Solo la pantalla SONG |
| {o:FILL} + una tecla blanca mantenida (o primero FILL, luego teclas blancas) | Ese step recibe un fill (la pista suena 2x, 4x u 8x sobre él); otra vez = quitado. | Páginas donde las teclas blancas son steps |
| {o:FILL} mantenido | Los trigs de la pista seleccionada que llevan un fill parpadean en las teclas blancas (los demás trigs quedan encendidos). | Páginas donde las teclas blancas son steps |
| {o:FILL + knob 4} | Un sonido aleatorio nuevo para TODAS las pistas. | Solo GLO > VELOCITY |
| {r:FUNC + FILL} | Pegar. Ver la lista de FUNC arriba. | |

**ACCENT mantenido (tecla negra 9)**

| Teclas | Qué hace | Dónde |
|---|---|---|
| Tecla blanca mantenida + ACCENT (o primero ACCENT, luego teclas blancas) | Ese step recibe un accent (fuerte); otra vez = quitado. | Páginas donde las teclas blancas son steps |
| ACCENT mantenido | Los trigs de la pista seleccionada que llevan un accent parpadean en las teclas blancas (los demás trigs quedan encendidos). | Páginas donde las teclas blancas son steps |
| {r:FUNC + ACCENT} | Copiar. Ver la lista de FUNC arriba. | |

**GLO mantenido**

| Teclas | Qué hace | Dónde |
|---|---|---|
| GLO + ACCENT | Deshacer. | Todas las páginas, también ARP |
| GLO + FILL | Rehacer. | Todas las páginas, también ARP |

**HOME mantenido**

| Teclas | Qué hace | Dónde |
|---|---|---|
| HOME + SELECT | El tempo. | Todas las páginas |
| HOME mantenido solo (medio segundo) | La página DELAY. | Todas las páginas |
| HOME + tecla blanca | Nada. | |

**FX mantenido**

| Teclas | Qué hace | Dónde |
|---|---|---|
| FX mantenido solo (medio segundo) | La página REVERB. | Todas las páginas |

**ENV mantenido**

| Teclas | Qué hace | Dónde |
|---|---|---|
| ENV + un knob | Ese knob vuelve a su valor de encendido. | Páginas con knobs |
| ENV + tecla blanca | El accent de ese step activado / desactivado. | Páginas donde las teclas blancas son steps |
| ENV + tecla negra 1 a 8 | Toca esa pista fuerte. Grabando: el step recibe un accent. | Todas las páginas |

**SAVE mantenido**

| Teclas | Qué hace | Dónde |
|---|---|---|
| SAVE + un knob | Se olvida el motion grabado de ese knob. | Páginas con knobs |
| Tecla blanca mantenida + SAVE + el mismo knob | Quita el p-lock de ese knob en ese step. | Páginas de sonido |

**Una tecla blanca mantenida (un step)**

| Teclas | Qué hace | Dónde |
|---|---|---|
| Tecla blanca mantenida + knob 1 a 4 | **P-lock**: ese step recibe su propio valor del knob (3 knobs con lock por pista y pattern). | Páginas de sonido: MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| Tecla blanca mantenida + SELECT | La chance de ese step: de 5 a 100 %, luego 1:2, 2:2, 1:3 ... 8:8. | Todas las páginas menos PERFORM, el mixer GLO, HOME, SONG, COMP y las listas |
| Tecla blanca mantenida + ACCENT / FILL | Flag de accent / fill. | Ver ACCENT y FILL arriba |

**Una tecla negra mantenida (tecla de pista 1 a 8)**

| Teclas | Qué hace | Dónde |
|---|---|---|
| Tecla negra 1 a 8 mantenida + knob 4 | **ALTER**: un pequeño cambio en el sonido de esa pista (el botón dice ALTR en lugar de RNDM; con el secuenciador parado lo oyes). | Solo SEL (PITCH MOD) |
| Tecla negra 8 mantenida + knob 4 | **ALTER ALL**: un pequeño cambio en los 8 sonidos (en silencio). | Solo GLO > VELOCITY |

**Transporte y otros**

| Teclas | Qué hace | Dónde |
|---|---|---|
| REC + PLAY, luego teclas y knobs | Grabación en vivo: las teclas negras 1 a 8 escriben trigs, los knobs escriben automatización. | No en PERFORM ni en la página de patterns |
| SEQ, mantenido (0,6 s) | Todos los sonidos que aún suenan se desvanecen, el secuenciador se para (SOUNDS STOPPED). La página no cambia. | Todas las páginas |
| ACCENT + ALGORITHM (girar) | El slider del morph de sonido A / B, en pasos finos (1 valor por clic, más rápido si giras deprisa). En PERFORM ALGORITHM solo lo mueve en pasos grandes (4 valores por clic, hasta 12 si giras deprisa) y el sonido se desliza entre ellos; en la página de patterns lo hace SELECT solo. | Todas las páginas |
| OCT- / OCT+ | El tono de la pista seleccionada una octava abajo / arriba. En una pregunta: NO / YES. En ARP: la octava del teclado. En la pantalla SONG: OCT- borra la línea, OCT+ añade una línea. | Todas las páginas |
| Un botón mantenido solo (cerca de un segundo) | Una tarjeta dice qué hace el botón en esta página, con sus combinaciones. | Todos los botones salvo FX y HOME |

## 4. Tocar

- **Steps.** Elige una pista, pulsa una tecla blanca para poner un step y púlsala otra vez para quitarlo. **Accent** (fuerte) y **fill** (la pista suena cuatro veces durante ese step): mantén la tecla blanca y pulsa ACCENT y / o FILL (otra vez = flag quitado), o mantén primero ACCENT / FILL y pulsa teclas blancas.
- **Patterns.** {r:FUNC + tecla blanca} cambia el pattern. {r:FUNC + ACCENT} copia, {r:FUNC + FILL} pega (mantén FILL y pulsa una tecla blanca para pegar en ese lugar), {r:FUNC + PLAY} borra. Pegar el pattern pregunta **¿PASTE PATTERN?** (OCT+ = sí, OCT- = no) y borrar pregunta ¿CLEAR PATTERN?. Con una tecla negra 1 a 8 mantenida además, copian, pegan y borran solo esa pista; pegar el sonido de una pista o una página, pegar con FILL y una tecla blanca, y el modo de copiar y pegar al vuelo pegan de inmediato, sin pregunta.
- **Copiar y pegar al vuelo.** Después de {r:FUNC + ACCENT} toda la pantalla dice **PRESS PATTERN TO PASTE** y **PRESS SEQ TO EXIT** con letras azules grandes. Todas las teclas de pattern parpadean (un pattern con notas parpadea fuerte, un pattern VACÍO parpadea más suave, el copiado se queda encendido) y el botón **SEQ** también parpadea. Pulsa una tecla de pattern y la copia se pega ahí, ese pattern pasa a ser el actual y el modo termina. Para pegar en muchos sitios, **toca FUNC solo** antes de elegir: el modo se queda y el pattern actual no cambia. Para salir del modo pulsa **SEQ**: abre la **página del secuenciador**, no la página de patterns (la siguiente pulsación de SEQ vuelve a ser normal). Cualquier otro botón también sale, y también {r:FUNC + ACCENT} otra vez (la pantalla dice COPY MODE OFF). Mantén {r:FUNC + ACCENT} y pulsa una tecla blanca = ese pattern es la copia. No disponible en PERFORM ni en la página de patterns, donde FUNC es el modo MUTE.
- **Morph de sonido A / B.** Un slider mezcla todas las pistas entre su sonido A y su sonido B (ALGORITHM en PERFORM, SELECT en la página de patterns, ACCENT + ALGORITHM en las demás); cada pista se puede bloquear en A o en B en la página NOISE FILTER, knob 4. Ver *Morph de sonido A / B y lock*.
- **Parar los sonidos.** Mantén SEQ pulsado casi un segundo (una pulsación larga) y todos los sonidos que aún suenan se desvanecen al instante y el secuenciador se para (SOUNDS STOPPED). La página no cambia, y una pulsación corta de SEQ cambia de página como siempre. Te libra de un sonido largo y fuerte. Por eso SEQ ya no tiene tarjeta de ayuda.
- **Alter.** Un pequeño cambio en un sonido: en SEL mantén una tecla de pista (teclas negras 1 a 8) y gira el knob 4, o en GLO > VELOCITY mantén la tecla negra 8 y gira el knob 4 para alterar las ocho pistas.
- **Mute y solo.** {r:FUNC + tecla negra 1 a 8} hace mute (otra vez = unmute). {o:FILL + tecla negra 1 a 8} deja sola esa pista (otra tecla mueve el solo, la misma tecla lo termina). Los solos no se guardan y terminan al cargar un preset. No en ARP.
- **P-locks y chance.** Mantén una tecla blanca y gira un knob en una página de voz: ese step recibe su propio valor, todos los demás steps conservan el sonido. Mientras suena, lo oyes la próxima vez que pasa el step. Para quitar uno: mantén el step, mantén SAVE, gira el mismo knob. Una pista guarda 3 knobs con lock por pattern (la pantalla dice 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL cuando no queda sitio). Mantén un step y gira SELECT: su chance, bajando desde 100 % de 5 en 5 %, luego 1:2, 2:2, 1:3 ... 8:8. Mientras giras, la chance ocupa toda la pantalla (TRIG % y el step), grande, para leerla de un vistazo.
- **Chains.** Un pattern puede marcarse para pasar al siguiente cuando termina (después del pattern 8 viene el 1). Un flag solo cuenta en un pattern con notas. Un preset con chains se carga sonando a través de ellas (SONG ON); el knob 1 de la página de patterns de SEQ lo apaga y el pattern se repite en bucle.
- **Modo song.** {r:FUNC + SEQ}, confirma con OCT+ (OCT- = volver). Si aún no hay song, se abre la pantalla PATTERNS: las teclas blancas 1 a 16 añaden patterns, OCT- (o FUNC + una tecla blanca) quita el último, OCT+ es OK. PLAY toca un compás por pattern, en bucle. El mismo gesto sale del modo song. En la **pantalla SONG** (una fila por compás) el knob 1 = el compás, el knob 2 = su pattern, el knob 3 = repeticiones (x1 a x16, luego LOOP = hasta que pares); girar ALGORITHM mueve el compás como el knob 1; las teclas blancas escriben un pattern en el compás del cursor y avanzan (iluminada = el pattern tiene notas, apagada = vacío, la del compás del cursor parpadea); OCT+ añade una línea después del cursor; OCT- o FILL (pulsado y soltado) borra la línea al instante (borrar el último compás = se borra la song y termina el modo song). {r:FUNC + ARP} borra la song entera.

### Patterns

Un **pattern** es un bucle del secuenciador: hasta 64 steps para cada una de las 8 pistas, con sus accents, fills, p-locks y movimientos de knobs grabados. El banco 1 guarda los patterns 1 a 16; el banco 2 guarda los patterns 17 a 32 (beta: un proyecto guardado aún conserva solo los patterns 1 a 16).

**Las teclas de pattern.** Mantén FUNC y las teclas blancas 1 a 16 pasan a ser los patterns 1 a 16 (17 a 32 en el banco 2). {r:FUNC + SELECT} girado a la derecha o a la izquierda cambia el banco; la barra superior dice PATTERN BANK 1 / 2, en rojo en el banco 2. En la página de patterns (SEQ, 2ª pulsación) las teclas muestran los patterns: una tecla apagada está vacía, una luz tenue tiene notas, un parpadeo lento es el pattern que suena ahora, un parpadeo rápido es el siguiente, que espera al final del compás.

**Cambiar de pattern.** Mientras suena la música, el nuevo pattern empieza al final del compás, así que la música nunca se corta. En PERFORM y en la página de patterns las teclas blancas eligen el siguiente pattern sin FUNC. En modo song decide la song y estas teclas no hacen nada.

**Copiar, pegar, borrar.** {r:FUNC + ACCENT} copia el pattern en el que estás, {r:FUNC + FILL} pega la copia en él (pregunta antes), {r:FUNC + PLAY} lo borra (pregunta antes); mantén {r:FUNC + PLAY} pulsado 1 segundo y pregunta ¿CLEAR ALL PATTERNS? (tras YES el secuenciador va al pattern 1). Con una tecla negra 1 a 8 mantenida a la vez, los mismos tres gestos valen solo para esa pista.

**Copiar una pista de un pattern.** Mantén {r:FUNC + ACCENT}, mantén una tecla de pista (teclas negras 1 a 8) y pulsa una tecla blanca (un pattern): se copia esa pista de ese pattern (la pantalla dice, por ejemplo, T3 P5 COPIED) y empieza el modo copiar-pegar como con un pattern entero. Una tecla blanca pega entonces solo esa pista (steps, accents, fills, desfases, notas, motion y chance) en ese pattern; las demás pistas del pattern se quedan.

**Copiar y pegar al vuelo.** {r:FUNC + ACCENT} también inicia el modo copiar-pegar: todas las teclas de pattern parpadean y la pantalla dice PRESS PATTERN TO PASTE. Pulsa una tecla de pattern y la copia queda ahí al instante, sin preguntar. Para pegar en varios patterns, toca FUNC solo antes de elegir; SEQ sale del modo. Funciona mientras suena la song.

**No en todas las páginas.** En ARP, FUNC, ACCENT y FILL son teclas de teclado, y en PERFORM FUNC y FILL son las teclas MUTE y SOLO, así que estas combinaciones no funcionan ahí.

#### Hoja rápida de patterns

| BOTONES | QUÉ HACE |
|---|---|
| {r:FUNC + tecla blanca} | cambia de pattern |
| {r:FUNC + SELECT} (girar) | banco 1 / 2 |
| {r:FUNC + ACCENT} | copiar |
| {r:FUNC + FILL} | pegar (OCT+ = sí) |
| {r:FUNC + FILL} + tecla blanca | pega ahí al instante |
| {r:FUNC + ACCENT}, tocar FUNC, teclas de pattern | pegar en varios (SEQ = salir) |
| {r:FUNC + ACCENT} mantenido + tecla blanca | ese pattern es la copia |
| {r:FUNC + PLAY} | borrar (OCT+ = sí) |
| {r:FUNC + PLAY} mantenido 1 s | borrar TODOS los patterns (OCT+ = sí) |
| {r:FUNC + ACCENT} mantenido + tecla negra 1-8 mantenida + tecla blanca | copiar esa pista de ese pattern (luego las teclas blancas la pegan) |
| {r:FUNC + tecla negra 1-8} mantenida + ACCENT / FILL / PLAY | esa pista: copia sonido / pega / borra pattern |
| Tecla blanca (PERFORM, página de patterns) | siguiente pattern |

### Copiar y pegar todo

Un solo gesto lo hace todo: {r:FUNC + ACCENT} copia, {r:FUNC + FILL} pega, {r:FUNC + PLAY} borra. Lo que toca el gesto depende de lo que mantengas además: nada = el pattern entero; una tecla de pista (teclas negras 1 a 8) = esa pista; EDIT o LFO = una página del sonido de una pista.

**El pattern entero.** {r:FUNC + ACCENT} copia el pattern en el que estás. {r:FUNC + FILL} lo pega en el pattern en el que estás (pregunta PASTE PATTERN?, OCT+ = sí). Para pegar en otro al instante, mantén {r:FUNC + FILL} y pulsa una tecla blanca (sin pregunta). {r:FUNC + PLAY} borra el pattern (pregunta); mantenido 1 segundo pregunta CLEAR ALL PATTERNS?.

**Un pattern como copia, y muchos pegados.** Mantén {r:FUNC + ACCENT} y pulsa una tecla blanca: ese pattern es la copia. Después de copiar, la pantalla dice PRESS PATTERN TO PASTE: todas las teclas de pattern parpadean, pulsa una y la copia aterriza ahí. Toca FUNC solo para quedarte en el modo y pegar muchas veces; SEQ (abre la página del secuenciador) o cualquier otro botón lo deja. Funciona mientras suena la música y mientras suena la song.

**Los pasos de una pista en un pattern.** Mantén {r:FUNC + ACCENT}, mantén una tecla de pista y pulsa una tecla blanca: esa pista de ese pattern se copia (la pantalla dice, por ejemplo, T3 P5 COPIED) con sus steps, acentos, fills, desplazamientos, notas, motion y chance. En el modo de copiar y pegar, una tecla blanca pega solo esa pista en ese pattern; las otras pistas no cambian. {r:FUNC + tecla de pista mantenida, luego PLAY} borra los steps de esa pista en el pattern actual (pregunta CLEAR TRACK PATTERN?).

**El sonido de una pista.** {r:FUNC + tecla de pista mantenida, luego ACCENT} copia el sonido (todas sus páginas, no los steps). Elige la otra pista y {r:FUNC + su tecla mantenida, luego FILL} pega el sonido, con mute, volumen y pan, sin pregunta (la pista no se silencia por ello).

**Una página de un sonido.** En una página de sonido mantén EDIT o LFO y pulsa {r:FUNC + ACCENT} (copiar), {r:FUNC + FILL} (pegar en la pista seleccionada, misma página) o {r:FUNC + PLAY} (volver a los valores de encendido, sin pregunta). Solo en páginas con valores de pista (no GLO, HOME, SEQ).

**No en todas partes, y deshacer.** En ARP, FUNC, ACCENT y FILL son teclas del teclado, y en PERFORM y en la página de patterns FUNC y FILL son las teclas de MUTE y SOLO: allí estas combinaciones no funcionan. GLO + ACCENT deshace y GLO + FILL rehace, en cada página: un pegado o un borrado que no querías se puede deshacer.

#### Hoja rápida de copiar y pegar

| BOTONES | QUÉ HACE |
|---|---|
| {r:FUNC + ACCENT} | copiar el pattern |
| {r:FUNC + FILL} | pegar (PASTE PATTERN?, OCT+ = sí) |
| {r:FUNC + FILL} mantenido + tecla blanca | pegar en ese pattern al instante |
| {r:FUNC + ACCENT}, tocar FUNC, teclas de pattern | pegar en muchos sitios (SEQ = salir) |
| {r:FUNC + ACCENT} mantenido + tecla blanca | ese pattern es la copia |
| {r:FUNC + PLAY} | borrar el pattern (OCT+ = sí) |
| {r:FUNC + PLAY} mantenido 1 s | borrar TODOS los patterns (OCT+ = sí) |
| {r:FUNC + ACCENT} mantenido + tecla de pista mantenida + tecla blanca | copiar esa pista de ese pattern (luego las teclas blancas la pegan) |
| {r:FUNC + tecla de pista} mantenida, luego PLAY | borrar los steps de esa pista |
| {r:FUNC + tecla de pista} mantenida, luego ACCENT | copiar el sonido de esa pista |
| {r:FUNC + otra tecla de pista} mantenida, luego FILL | pegar el sonido en esa pista |
| {r:FUNC + EDIT o LFO} mantenido, luego ACCENT / FILL / PLAY | copiar / pegar / reiniciar esta página del sonido de la pista |
| {r:FUNC + EDIT} tocado | DELETE AUTOMATION? (el motion de la pista) |
| GLO + ACCENT / GLO + FILL | deshacer / rehacer |

### Aleatorio y alter

Dos formas de encontrar sonidos nuevos. El aleatorio (RANDOM) da a una pista un sonido totalmente nuevo; el ALTER solo mueve un sonido un poco (cerca del 6 % de cada rango).

**Aleatorio, una pista.** En SEL (la página PITCH MOD) pulsa {r:FUNC + knob 4} (el botón morado, RNDM): la pista seleccionada recibe un sonido aleatorio nuevo. Solo cambian los 21 ajustes del sonido: nivel, pan y sends no cambian, y el aleatorio nunca llega a la distorsión máxima (cuanto más sube el nivel de la pista sobre el de fábrica, más baja ese techo). Con el secuenciador parado oyes el sonido nuevo. El knob 4 solo muestra un recordatorio.

**Aleatorio, las 8 pistas.** En GLO > VELOCITY pulsa {o:FILL + knob 4} (el botón RANDOM ALL, un rombo; el RANDOM sencillo de SEL es redondo): las 8 pistas reciben un sonido nuevo, con la misma seguridad (nivel y pan no cambian, la distorsión nunca al máximo). El knob 4 solo muestra un recordatorio.

**Alter, una pista.** En SEL mantén una tecla de pista (teclas negras 1 a 8) y gira el knob 4: un pequeño cambio en el sonido de esa pista (cerca del 6 % de cada rango; nivel, pan, sends y elecciones no cambian). Mientras mantienes la tecla, el botón morado dice ALTR en vez de RNDM. Con el secuenciador parado oyes el sonido alterado; mientras el pattern suena lo oyes en el pattern.

**Alter, las 8 pistas.** En GLO > VELOCITY mantén la tecla negra 8 (pista 8) y gira el knob 4: un pequeño cambio en los 8 sonidos (el botón dice ALTR, y no suena nada).

**Cuál usar.** Usa el aleatorio para encontrar algo nuevo y el alter para pulir un sonido que ya te gusta.

#### Hoja rápida del aleatorio y del alter

| BOTONES | QUÉ HACE |
|---|---|
| {r:SEL}, luego {r:FUNC + knob 4} | sonido aleatorio, esta pista |
| {r:GLO}, luego {o:FILL + knob 4} | sonido aleatorio, las 8 pistas |
| SEL, tecla de pista (negra 1-8) mantenida + knob 4 | ALTER: un pequeño cambio, esa pista |
| GLO, tecla negra 8 mantenida + knob 4 | ALTER: un pequeño cambio, las 8 pistas |
| knob 4 solo | solo un recordatorio |
### Morph de sonido A / B y lock

Cada pista guarda **dos sonidos, A y B**, y un slider hace el morph de las ocho pistas entre ellos: en el extremo izquierdo oyes A, en el extremo derecho oyes B, y en medio una mezcla suave.

**El slider.** En la página PERFORM gira el knob ALGORITHM; en la página de patterns (SEQ, 2ª pulsación) gira el knob SELECT. En cualquier otra página mantén ACCENT y gira ALGORITHM. La página PERFORM también lo muestra como el slider SOUND MORPH bajo el número del pattern. En las demás páginas la línea superior muestra el slider y la batería; mantén FUNC para ver el pattern, el banco y la pista.

**La barra A / B.** En el header el slider es una barra gruesa que siempre parte del centro: el relleno azul va del centro hacia la izquierda (más A) o hacia la derecha (más B), una marca muestra dónde termina, y una A y una B grandes están a los dos lados (la letra brillante es el lado que suena). Mientras el secuenciador toca, la barra late con el tempo. Sigue la rapidez con que giras: girado despacio se mueve 1 valor por clic (control fino), girado rápido acelera, así que cruzas toda la barra en pocos clics.

**Haz tu sonido B.** Pon el slider en el extremo derecho y edita. Si el slider está en uno de los dos sonidos, cambias ese sonido. En cualquier otro punto, el más antiguo de los dos sonidos se mueve adonde está el slider, y los demás knobs de la pista conservan lo que oyes, así que nada da saltos. LEVEL, PAN y los SENDS no hacen morph, y un ajuste que eliges (una forma de onda, por ejemplo) cambia en la mitad.

**A / B IDENTICAL, ALTER B?** Si mueves el slider mientras el sonido B sigue siendo igual al sonido A en todas las pistas, el FM-1 pregunta **ALTER B?** (la pantalla dice A / B IDENTICAL), para que B no sea una copia de A por error. OCT+ = sí: el sonido B de las ocho pistas recibe una pequeña variación (del mismo tamaño que ALTER: alrededor del 6 % de cada rango; level, pan, sends y las opciones se quedan como están), el sonido A y el slider se quedan donde están, así que puedes hacer morph enseguida. OCT- (o HOME) = no: el slider se mueve igualmente. La pregunta sale cada vez que mueves el slider mientras A y B son iguales, pero después de salir espera 15 segundos antes de poder salir otra vez, sea cual sea tu respuesta. Si aunque sea un solo ajuste de una sola pista en B es distinto de A, la pregunta no sale. El MIDI CC 115 nunca pregunta.

**Bloquear una pista.** En la página NOISE FILTER (botón LFO) el knob 4 es el lock de la pista seleccionada: gira a la derecha para OPEN, luego A, luego B (gira a la izquierda para volver; ENV mantenido + girar = OPEN). Una pista bloqueada ignora el slider y toca su propio A o su propio B, y lo que editas va solo a ese sonido. Las demás pistas siguen al slider. El lock se guarda con cada pattern, así que al cambiar de pattern llegan al instante los locks del nuevo pattern. Borrar un pattern borra sus locks.

**Guardar.** Los dos sonidos se guardan con el proyecto, el autosave, las copias de seguridad y cada preset de SAVE AS. Los locks no forman parte de un preset de SAVE AS. Los proyectos y presets antiguos se cargan como eran.

### Modo de grabación y secuenciador

Hay dos maneras de poner notas en un pattern: la **entrada por steps** (colocas los steps uno a uno, con la música parada o sonando) y la **grabación en vivo** (tocas las teclas y giras los knobs mientras el pattern corre). Esta parte es el secuenciador por steps. La grabación en vivo sigue más abajo.

#### El secuenciador por steps

El secuenciador tiene 16 patterns por proyecto, más un segundo banco de 16 (patterns 17 a 32, una beta: {r:FUNC + SELECT} cambia el banco, la barra superior dice PATTERN BANK 1 / 2; un proyecto guardado aún conserva solo los patterns 1-16). Cada pattern tiene 8 pistas, y cada pista tiene hasta 64 steps. Las teclas blancas 1 a 16 son los 16 steps de la página que ves; las teclas negras 1 a 8 son las pistas.

| Quieres | Haces |
|---|---|
| Elegir una pista | Tecla negra 1 a 8 (también toca la pista). En la página SEQ SELECT también elige la pista (1 a 8, luego AC = el accent global). En la página ARP SELECT elige la voz. |
| Poner un step o quitarlo | Tecla blanca. |
| Hacer un step fuerte (**accent**) | Mantén la tecla blanca y pulsa ACCENT (otra vez = quitado). O mantén primero ACCENT y pulsa teclas blancas. Accent = azul oscuro. |
| Hacer de un step un **fill** | Mantén la tecla blanca y pulsa FILL (otra vez = quitado). O mantén primero FILL y pulsa teclas blancas. Fill = amarillo, accent y fill juntos = verde (rojo en Grigiotonic). Un step con fill suena varias veces dentro de su step; GLO > FILL RATE fija cuántas (2x, 4x u 8x; cuatro veces salvo que lo cambies). |
| Dar una **chance** a un step | Mantén la tecla blanca y gira SELECT: desde 100 % bajando de 5 en 5 %, luego 1:2, 2:2, 1:3 ... 8:8. |
| Dar a un step su propio valor de sonido (**p-lock**) | Mantén la tecla blanca y gira un knob en una página de sonido. Ver Grabación en vivo más abajo para la explicación completa. |
| Cambiar la longitud del pattern | Página SEQ, knob 1 = FIXED LEN (8, 16, 32 o 64 steps), knob 3 = FREE LEN (cualquier longitud de 1 a 64). |
| Ver los otros steps | ALGORITHM cambia las páginas de steps (1-16, 17-32 ...). La página aparece grande en el tercer knob un momento. Con AUTOSCROLL on, la página sigue al step que suena (ALGORITHM no hace nada entonces). Una página que el pattern no tiene nunca se muestra. |
| Hacer que el groove haga swing | Página SEQ, knob 4 = SWING (0 = recto, 100 = un shuffle fuerte). El swing es global por defecto: un solo valor para todos los patterns (pon el ajuste GLO SWING en PER PATTERN para dar a cada pattern el suyo). GLOBAL > SWING es el mismo control. |
| Cambiar la longitud del step | GLO > QUANTIZATION: la rejilla del pattern, de 1/8 a 1/32. Una rejilla más fina significa steps más cortos. |
| Cambiar de pattern | {r:FUNC + tecla blanca 1 a 16}: al sonar cambia al final del compás. |
| Copiar, pegar, borrar | {r:FUNC + ACCENT} copia, {r:FUNC + FILL} pega, {r:FUNC + PLAY} borra. Con una tecla negra mantenida además, solo esa pista. Ver capítulo 4, Patterns. |
| Tocar una pista como un teclado | La página ARP: cada tecla toca la voz seleccionada. Con REC + PLAY las teclas graban el golpe y su nota (ver Grabación en vivo). |

Sobre las teclas iluminadas: las teclas blancas muestran los steps de la pista seleccionada y el step que suena cambia de estado; las luces se explican al final del capítulo 4.

#### Grabación en vivo

La grabación en vivo escribe lo que tocas mientras el pattern corre: los trigs de las teclas negras y los movimientos de los knobs.

1. Pulsa **REC**. La pantalla dice RECORD ON: KEYS + KNOBS (REC otra vez: RECORD OFF).
2. Pulsa **PLAY**. No se escribe nada mientras el secuenciador está parado. {r:FUNC + REC} durante la reproducción activa la grabación al instante.
3. Toca. Cada tecla negra 1 a 8 escribe un trig de su pista, y cada knob de sonido que giras se graba como automatización, en el pattern que está sonando. Funciona en todas las páginas salvo PERFORM y la página de patterns, donde las teclas negras son botones de mute.

Grabar solo añade: un trig que tocas se pone, pero ningún trig existente se quita. Para quitar steps, pulsa sus teclas blancas; {r:FUNC + PLAY} borra el pattern.

**Quantized y unquantized.** {r:FUNC + REC} alterna entre los dos (la pantalla dice QUANTIZED REC o UNQUANTIZED REC).

| | QUANTIZED REC (por defecto) | UNQUANTIZED REC |
|---|---|---|
| Dónde va el trig | En el step más cercano: si tocas a menos de medio step antes del siguiente, va al siguiente step. La longitud del step es GLO > QUANTIZATION. | En el step que suena cuando tocas. |
| Timing | Exactamente en el step. | El step se queda en la rejilla, pero recuerda cuánto te retrasaste dentro del step, y lo toca con ese retraso. Un golpe con menos de un 1,5 % de step de retraso se queda en la rejilla. Se recuerdan hasta 96 golpes así. |
| Luz de REC | Fija con el secuenciador parado, parpadeando con el pulso al sonar. | Dos parpadeos rápidos y uno lento, una y otra vez. |

**Accents.** Mantén ENV y toca una tecla negra: ese step se graba con un accent. (La tecla suena fuerte también.)

**La página ARP.** Cada tecla toca la voz seleccionada a un pitch (las teclas C son el pitch propio de la voz), y el sonido suena con su propia duración. Con REC + PLAY la tecla graba el trig y su nota (en pantalla aparece NOTE +3), pero no la duración: el step toca la duración propia del sonido. Las notas se guardan para los patterns 1 a 16, una nota por pista y por step.

**Automatización: grabar un knob.** Gira un knob de sonido de una página de voz mientras grabas y suena:

- Los steps en los que lo giras reciben su valor. Una pausa de hasta 4 steps entre dos steps escritos se rellena con una línea recta, así que un barrido lento no tiene huecos. Los steps que no tocaste conservan lo que tenían.
- Mientras giras, oyes el knob. La próxima vuelta oyes los valores grabados; el knob se mueve entre steps con suavidad.
- Si giras el knob mientras suena pero sin grabar, tu valor gana durante una pasada y la grabación se queda.
- **Límite: 3 knobs por pista en cada pattern.** La pantalla dice 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK cuando giras un cuarto. MOTION FULL significa que todo el proyecto no tiene sitio para más. La chance de un step no cuenta entre los 3.

**¿Automatización o p-lock?** Son lo mismo, guardado en el mismo sitio, y comparten los mismos 3 knobs por pista y pattern. Un **p-lock** es un solo step: mantén una tecla blanca y gira un knob (sonando o parado), y solo ese step recibe el valor. La **automatización** es un movimiento grabado a lo largo de muchos steps.

| Quieres | Haces |
|---|---|
| Activar la grabación y luego tocar | REC, luego PLAY |
| Activar la grabación mientras suena | {r:FUNC + REC} |
| Quantized / unquantized | {r:FUNC + REC} otra vez |
| Grabar un trig | Tecla negra 1 a 8 (ARP: cualquier tecla, con su nota) |
| Grabar un accent | Mantén ENV, tecla negra |
| Grabar un knob | Gira un knob de sonido |
| Hacer p-lock de un step | Mantén la tecla blanca, gira un knob |
| Olvidar los movimientos y locks grabados de un knob en este pattern | SAVE mantenido, gira ese knob |
| Quitar el lock de un knob en un step | Mantén el step, mantén SAVE, gira el mismo knob |
| Borrar los p-locks y movimientos grabados de la pista seleccionada en el pattern que suena | {r:FUNC + EDIT}, pulsado solo (pregunta) |
| Poner la chance de un step | Mantén la tecla blanca, gira SELECT |

### Modo song

El modo song toca tus patterns en un orden elegido, un compás tras otro. Una song es una lista de **compases**: cada compás dice qué pattern suena y cuántas veces (x1 a x16, o LOOP). Una song tiene hasta 192 compases y se guarda con el proyecto (usa memoria del proyecto, ver GLO > MEMORY).

#### Entrar y salir del modo song

| Quieres | Haces |
|---|---|
| Entrar en el modo song | **Para** primero la música (si no, la pantalla dice STOP FIRST). {r:FUNC + SEQ}, luego **OCT+** para confirmar (OCT- o HOME cancelan). |
| ... cuando la song ya tiene compases | Se abre la pantalla SONG y la song empieza a sonar desde el compás 1. |
| ... cuando aún no hay song | Se abre la **pantalla PATTERNS**: las teclas blancas 1 a 16 añaden patterns a la song, una tras otra (el mismo pattern tantas veces como quieras). OCT- quita el último (si no queda ninguno: cancela). **OCT+** hace la song: un compás por pattern, y estás en la pantalla SONG. Luego PLAY. |
| Salir del modo song | {r:FUNC + SEQ} otra vez, **OCT+** para confirmar (¿EXIT SONG MODE?). La música se para y vuelves a los patterns. |
| Borrar toda la song | {r:FUNC + ARP}, OCT+ = sí (¿DELETE SONG?). El modo song termina. Sin song la pantalla dice NO SONG YET. |

#### La pantalla SONG: editar la song

La pantalla SONG muestra cinco compases a la vez, una fila por compás: el número del compás, el pattern (P1, P2 ...) y la repetición (x2 ... o LOOP). La fila después del último compás dice END. Tiene una página de knobs:

| Knob | Qué hace |
|---|---|
| **1 BAR** | Mueve el cursor a un compás. |
| **2 PATTERN** | El pattern del compás bajo el cursor (un compás en END se convierte en un compás nuevo). |
| **3 REPEAT** | Cuántas veces suena el compás: x1 a x16, luego **LOOP**: el compás suena una y otra vez hasta que pares, y la song nunca pasa al compás siguiente. |
| **ALGORITHM** (girar) | Mueve el cursor a un compás, como el knob 1 (se detiene en el compás 1 y en END, no da la vuelta). |

| Quieres | Haces |
|---|---|
| Escribir un pattern en el compás | Tecla blanca 1 a 16 = pattern 1 a 16 en todas las pistas del compás bajo el cursor, y el cursor pasa al compás siguiente. En la fila END añade un compás. Así puedes escribir una song entera pulsando teclas blancas. |
| Borrar un compás | Pulsa **OCT-**, o pulsa **FILL** y suéltalo: el compás bajo el cursor se borra al instante (sin pregunta). Borrar el último compás = se borra la song y termina el modo song. |
| Añadir un compás | **OCT+**: una línea nueva justo después del cursor, con los mismos patterns que la línea anterior (una línea LOOP se copia como una línea normal), y el cursor pasa a ella. En la fila END añade una línea al final. Una song llena (192 compases) dice SONG FULL. En esta pantalla OCT- / OCT+ no cambian la octava. |
| Ver qué patterns están llenos | Las 16 teclas blancas muestran los patterns: **encendida** = el pattern tiene notas, **apagada** = vacío, y el pattern del compás bajo el cursor **parpadea**. |
| Oír un pattern | Las teclas negras 1 a 8 tocan su pista (y graban con REC + PLAY, como en HOME). No editan la song. |
| Volver a la pantalla SONG desde otra página | {o:FILL + SEQ}. (Fuera del modo song: NOT IN SONG MODE.) |
| Cambiar de pattern mientras suena la song | No se puede: en modo song decide la song ({r:FUNC + tecla blanca} no hace nada, y tampoco las teclas blancas en PERFORM, en la página de patterns y en el mixer de GLO). Edita el compás en su lugar. |

#### Tocar la song

- **PLAY** empieza desde el compás bajo el cursor (desde el compás 1 si el cursor está en END). Un compás con repetición suena tantas veces como diga. Tras el último compás la song vuelve a empezar desde el compás 1. Mientras suena, la barra superior muestra el número del compás.
- **SONG ON / OFF.** En la página de patterns (SEQ, 2ª pulsación) el knob 1 es SONG ON / OFF. OFF pausa el avance: el compás que suena se repite en bucle. ON: la song sigue adelante.
- **PERFORM en modo song** (HOME, 2ª pulsación): el número grande es el pattern que suena ahora, y una caja morada que parpadea dice **PATTERN n**: el pattern que la song toca al final de este compás (el compás siguiente; el mismo compás otra vez con una repetición, LOOP o SONG OFF; el compás 1 tras el último compás). La caja solo se ve cuando ese pattern es distinto del que suena, y no con la música parada ni grabando. Las teclas blancas no hacen nada ahí.
- Los patterns dentro de los compases suenan tal como son: se oyen las páginas de steps, longitudes, p-locks y automatización de cada pattern. Copiar y pegar patterns funciona mientras suena la song (ver Copiar y pegar al vuelo).
- La pantalla SONG no muestra caja de valor: la celda que giras solo se resalta.

#### Hoja rápida del modo song

| QUÉ | BOTONES |
|---|---|
| **MODO SONG: ENTRAR** | {r:FUNC + SEQ} (luego OCT+ = sí) |
| **MODO SONG: SALIR** | {r:FUNC + SEQ} de nuevo (luego OCT+ = sí) |
| **MODO SONG: EDITAR** | {o:FILL + SEQ} |
| **EN EDITAR SONG: AÑADIR UNA FILA** | **OCT+** |
| **EN EDITAR SONG: BORRAR UNA FILA** | **OCT-** |
| **MODO SONG: BORRAR LA SONG** | {r:FUNC + ARP} (luego OCT+ = sí) |

## 5. Presets y guardado

**Los presets funcionan en los dos sentidos.** El FM-1 carga presets `.mtpreset` de **Patternarium** y de **Microtonic**, y los presets que haces en el FM1 TONIC se pueden exportar de vuelta a `.mtpreset` y usar en el **Microtonic VST**. Está probado: los presets exportados se abren y suenan en Microtonic. El sonido es muy, muy parecido al original, no idéntico. Importar y exportar se hace en la página web (la página de copia de seguridad: «Restore my presets» y «Export my presets as .mtpreset»). La song y las notas de un lugar no forman parte de un `.mtpreset`. Lo que añadió FM1 TONIC (notas ARP, golpes retrasados, cuts y sends de pista, compresor, reverb, delay, mute) no tiene sitio en un `.mtpreset` y se deja fuera.

Gira **PRESETS** por los 30 lugares: el 01 y el 02 son presets de demostración, del 03 al 30 son tuyos (un lugar vacío se carga con sonidos y sin pattern: del 03 al 08 tienen sus propios sonidos, el 09 suena como el 01, el 10 como el 02, y así en rotación). Una pregunta lo confirma antes: OCT+ lo carga, OCT- conserva tu sonido. Cargar se rechaza mientras suena.

### Guardar

- **SAVE** muestra UNA sola pantalla, ¿SAVE HERE?: el número del lugar y el nombre del proyecto. **SELECT** elige otro lugar (1 a 30; el ámbar muestra a quién reemplazaría, o EMPTY PLACE). **ALGORITHM** hace otro nombre inventado (con NAME PROJECTS en MANUAL abre el editor de letras). **OCT+** guarda, **OCT-** cancela, HOME sale. Si no se ha cargado nada desde el encendido, SAVE empieza en el primer lugar vacío con un nombre inventado.
- {r:FUNC + SAVE} hace quick save en el lugar cargado sin preguntar el slot, también mientras suena. Un lugar vacío se guarda al instante como UNTITLED 01, 02 ...; uno ocupado pregunta ¿OVERWRITE SLOT? (OCT+ sí).
- {r:FUNC + HOME} renombra el proyecto cargado (ALGORITHM = otro nombre, OCT+ guarda, OCT- o HOME cancelan). Con NAME PROJECTS en MANUAL (GLO settings) la pantalla del nombre pasa a ser un editor de letras: el knob 4 recorre los caracteres, OCT+ (la pantalla dice OK) toma la letra, OCT- borra la última, y luego pulsa SAVE (8 letras como máximo; la pantalla muestra PRESS SAVE y TURN KNOB 4 en letras grandes).
- **Qué se guarda.** Con AUTOSAVE en ON, tu proyecto de trabajo se guarda solo 4 segundos después de que dejes de tocar, salvo el compresor, la reverb y el delay: esos solo los guarda SAVE, dentro del preset. PERFORM siempre empieza limpio al encender (D/W 0 %, low cut master 20 Hz, ALL FX on). AUTOSAVE viene APAGADO de fábrica: pulsa SAVE (o FUNC + SAVE) para guardar tu trabajo. Los settings se guardan igualmente solos, y también el sonido, los dos sonidos A / B y el slider (un momento después de cambiarlos), así que un corte de corriente no los pierde: solo los patterns esperan a SAVE. Pon AUTOSAVE en ON en GLO > SETTINGS si quieres que el proyecto se guarde solo. Settings de fábrica: clock out y notes out off, canal MIDI de Tonic 10, canal MIDI remoto off, CC mode off (CC CH BASE 1-8), output LOUD, USB audio follows knob, 4/4 LED on, tema GRIGIOTONIC (gris; TONIC es el azul oscuro), zoom knob yes, name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. Una unidad nueva o un FACTORY RESET los recibe; una unidad que ya tiene un proyecto guardado conserva sus propios settings.

**Copia, restauración y borrado (página web).** *Back up my presets* descarga un zip con un archivo por lugar, de `01_nombre.tnp` a `30_nombre.tnp`; la canción, los movimientos de knobs grabados y las notas ARP de un lugar van dentro del mismo archivo, así que un lugar es siempre un archivo. *Restore my presets* toma ese zip, archivos `.tnp` sueltos o archivos `.mtpreset` y escribe cada uno en el lugar de su nombre de archivo (o en el primer lugar vacío); un archivo sin parte de canción también borra la canción y las notas anteriores de ese lugar. Los números 31 a 40 de copias antiguas se omiten con un mensaje. *Clear all places* vacía los lugares 1 a 30 y solo funciona después de descargar una copia. Pulsa STOP en el FM-1 antes: lo rechaza mientras suena.

#### Hoja rápida de guardado

| QUÉ | BOTONES |
|---|---|
| **GUARDAR (pregunta SAVE HERE?)** | **SAVE** |
| **EN SAVE HERE?: OTRO LUGAR** | **SELECT** |
| **EN SAVE HERE?: OTRO NOMBRE** | **ALGORITHM** |
| **EN SAVE HERE?: GUARDAR** | **OCT+** |
| **EN SAVE HERE?: CANCELAR** | **OCT-** (o **HOME**) |
| **GUARDADO RÁPIDO (lugar cargado)** | {r:FUNC + SAVE} |
| **CAMBIAR EL NOMBRE DEL PROYECTO** | {r:FUNC + HOME} |
| **CARGAR UN LUGAR** | botón **PRESETS**, luego **OCT+** |

## 6. Luces, MIDI y USB

- **Luces.** PLAY se enciende en cada 4º step (rojo mientras graba). REC: apagado cuando no graba; fijo cuando está parado (quantized) y parpadeando con el pulso mientras suena; dos parpadeos rápidos y uno lento para unquantized. El botón de la página actual está encendido. Las teclas blancas muestran los steps de la pista seleccionada (el step que suena se invierte); 1, 5, 9 y 13 pueden brillar débilmente (GLO > 4/4 LED). Teclas negras 1 a 8: la pista seleccionada brillante (parpadea si está en mute), las pistas con notas tenues, y mientras suena la tecla de una pista parpadea en cada uno de sus golpes (no en ARP, PERFORM, la página de patterns ni el mixer de GLO, donde las teclas negras muestran mute y solo y quedan fijas). Con FUNC mantenido las teclas muestran qué patterns y pistas tienen notas; la tecla del pattern que suena parpadea despacio, la de una pista en mute más rápido y la de una pista en solo lo más rápido (por el reloj, así que siguen parejas pase lo que pase en la pantalla). En la pantalla SONG las teclas blancas muestran los patterns (ver Modo song).
- **Batería.** La esquina superior derecha de la pantalla muestra la batería en tres niveles: 3 segmentos verdes = llena, 2 ámbar, 1 = un segmento rojo que parpadea (casi vacía); 3 segmentos azules = alimentada por USB. El nivel baja de inmediato y solo sube después de mantenerse 3 segundos. Cuando cae al nivel 1 aparece un mensaje a pantalla completa **LOW BATTERY (PLUG YOUR DEVICE)**: enchufa, o pulsa **HOME** para cerrarlo. La música sigue sonando debajo, y hasta que pulses HOME no se oyen las teclas, los botones ni los knobs. Solo vuelve después de que la batería haya estado más alta otra vez (o en USB) y caiga de nuevo al nivel 1.
- **MIDI.** Por USB o por el TRS MIDI IN, el canal 10 por defecto toca las voces con notas de batería General MIDI en el orden de las voces: 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (velocity = volumen). Se sigue un clock entrante; Start, Stop y Continue controlan el pattern. Ajustes de GLO: TONIC MIDI CH (u OFF), REMOTE MIDI CH (u OFF, ver abajo), CC MODE y CC CH BASE (control changes, ver abajo), CLOCK OUT (clock y start / stop), NOTES OUT (el pattern como notas).
- **Panel remoto.** GLO > REMOTE MIDI CH (OFF por defecto) hace que un segundo canal MIDI toque las teclas propias del FM-1. Las 27 teclas del panel son las 27 notas de F3 a G5 (notas MIDI 53 a 79, do central = 60), dispuestas como un teclado de piano: la primera tecla, F3, es la nota 53, la última, G5, es la nota 79. Un note on pulsa la tecla, un note off la suelta, así que una nota larga mantiene la tecla pulsada. Todo lo que hace una tecla en el panel funciona igual: las teclas negras 1 a 8 seleccionan o silencian las pistas, las teclas blancas 1 a 16 son los steps o los patterns, y las teclas negras 9, 10 y 11 son ACCENT (nota 73), FILL (nota 75) y FUNC (nota 78; también responden a las notas 96, 95 y 94, mira Panel remoto: botones y knobs). Un acorde vale en cualquier orden de notas: ACCENT, FILL y FUNC se aplican siempre primero, así que FUNC + ACCENT + una tecla blanca funciona cuando las tres notas llegan juntas. All Notes Off (controlador 123) suelta todas las teclas. Las notas del canal remoto no tocan las voces; dale un canal distinto de TONIC MIDI CH. Las notas fuera de 53 a 79 se ignoran.

| Tecla | Notas |
| --- | --- |
| Teclas blancas 1 a 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Teclas negras 1 a 8 (pistas) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Tecla negra 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control changes (CC)

Un control change gira un knob desde fuera: el número de CC es el **parámetro** (los mismos números para todas las pistas) y la **pista** se elige de dos maneras. GLO > **CC MODE** decide (OFF por defecto: nada reacciona a los CC hasta que lo actives):

| CC MODE | Qué hace |
| --- | --- |
| OFF | Se ignoran todos los control changes. |
| SELECTED | Un CC en el canal de Tonic (TONIC MIDI CH) mueve el parámetro de la pista **seleccionada**. |
| CHANNELS | Un bloque de 8 canales, uno por pista: el primer canal de GLO > **CC CH BASE** es la pista 1, el siguiente la pista 2, y así sucesivamente (base 1 = canales 1-8). Cualquier pista puede moverse en cualquier momento, sin seleccionarla antes. |
| BOTH | Las dos cosas a la vez. Si el canal de Tonic está dentro del bloque, en ese canal gana el bloque. |

Las notas siguen tocando las voces en TONIC MIDI CH y el panel remoto conserva su propio canal, así que da al bloque canales que esos dos no usen (el bloque por defecto 1-8 deja libres el 10 y el 11). Un CC mueve el valor igual que el knob, así que la pantalla, SAVE y el autosave lo siguen; no abre el dial grande, no fija un lock en un step y no se graba. Un CC 0-127 es el 0-127 del knob; un interruptor de tres posiciones (waveform, modo de filtro, modo de envelope) divide el rango en tres. En el engine CLASSIC los extras (low cut, high cut, reverb send, delay send, chorus send) ignoran los CC igual que sus knobs en gris.

**CC por parámetro** (los mismos números para todas las pistas):

| CC | Parámetro | CC | Parámetro |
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
| 114 | CHORUS SEND | 115 | A / B SLIDER (todo el kit) |

CC 115 es el slider del morph de sonido A / B (0 = A, 127 = B). Es un solo slider para las ocho pistas, así que funciona en cualquier pista o canal que acepte el modo CC, y el sonido se desliza hacia el nuevo punto, de modo que un controlador a saltos no produce ruido de escalones.

### Panel remoto: botones y knobs (CC y notas por botón y knob)

El panel remoto (GLO > REMOTE MIDI CH) tiene también los **14 botones** y los **7 knobs** del FM-1, así que un controlador con pads y knobs puede pulsar y girar todo. Estos mensajes se oyen **solo en el canal remoto**, y solo cuando REMOTE MIDI CH no está en OFF. No necesitan CC MODE. Pulsar un pad es exactamente pulsar el botón: un toque, un botón mantenido y cada combinación de botones funcionan como en el panel (mantén un pad y pulsa una tecla, FUNC + un botón, etcétera), y un botón pulsado desde un pad cambia la página igual que el de verdad. Las luces también vuelven: mientras el canal remoto está activo, el FM-1 envía un note on (encendido) o un note off (apagado) por cada luz de botón que cambia, en la misma nota que el pad, así que un controlador que ilumina sus pads por MIDI muestra qué botón está encendido y cuál parpadea.

**Notas y CC por botón** (note on o CC 64-127 = pulsado, note off o CC 0-63 = soltado):

| Botón | Nota | CC | Botón | Nota | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT y FILL** son las teclas negras 11, 9 y 10 del panel, así que se pueden pulsar de tres maneras:

| Tecla | Nota (una tecla del panel) | Nota | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

Las notas y los CC 94 a 96 van en el orden ACCENT, FILL, FUNC de arriba abajo. Las luces de ACCENT, FILL y FUNC se apagan en las notas 96, 95 y 94.

**CC por knob** (los knobs no tienen valor propio: los gira un controlador):

| Knob | CC absoluto (0-127) | CC relativo |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Absoluto.** Envía el knob de un controlador tal cual (0-127). El primer valor solo le dice al FM-1 dónde está el knob, así que nada salta al encender; después, cada cambio del valor es un giro del knob del FM-1. K1 a K4 se mueven un paso por cada paso del controlador, así que una vuelta completa de un knob del controlador recorre todo el rango 0-127 de un knob del FM-1. SELECT, ALGORITHM y PRESET eligen entre pocas cosas, así que necesitan 4 pasos del controlador para un clic.
- **Relativo.** El controlador envía 64 para ningún giro, 65 para un clic a la derecha, 63 para un clic a la izquierda (el modo llamado Relative #1 en los controladores Arturia). Úsalo si quieres que el knob no tenga final.
- Los knobs funcionan en todas las páginas y en todas las preguntas, como los de verdad (el knob PRESET elige el preset en una pregunta, ACCENT + ALGORITHM mueve el slider A / B, etcétera). Las etiquetas de los knobs (K1 a K4) de cada página son las mismas que en el panel.
- All Notes Off (controlador 123) en el canal remoto suelta todas las teclas y todos los botones.

### Conectar un Digitakt o un Digitone

El socket USB del FM-1 y el del Digitakt o Digitone son ambos sockets de «device», así que no pueden hablar entre sí. Usa el MIDI OUT (5 pines) del Digitakt o Digitone hacia el TRS MIDI IN del FM-1, con un adaptador MIDI de 5 pines a TRS de 3,5 mm (tipo A o B: si no llega nada, prueba el otro tipo).

1. En el FM-1: GLO settings, TONIC MIDI CH = 10 (las voces) y REMOTE MIDI CH = 11 (el panel), o dos canales distintos cualesquiera.
2. En el Digitakt o Digitone: usa dos pistas MIDI y pon sus canales en esos dos números. La primera toca las voces con las notas de batería (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). La segunda es el panel remoto: dibuja las notas de la tabla de arriba en su rejilla de steps o en su piano roll.
3. Una pista MIDI toca hasta 4 notas en un step, con una sola duración para todas: la duración de la nota es el tiempo que se mantienen las teclas, así que una nota larga para FUNC con otras notas en steps posteriores es FUNC + esas teclas, y un acorde de FUNC + ACCENT + una tecla blanca es un step.
4. Para mover el sonido desde los CC lanes del Digitakt o Digitone: pon GLO > CC MODE = CHANNELS, crea una pista MIDI por cada pista de Tonic en los canales 1 a 8 (o desde CC CH BASE) y asigna sus CC lanes a los números de la tabla de arriba; cada pista MIDI tiene un número limitado de CC lanes (16 en el Digitakt II, menos en el primer Digitakt), así que elige los parámetros que quieres automatizar en cada pista.
5. Para seguir el tempo y el start / stop del Digitakt o Digitone, activa su salida de MIDI clock y transport; el FM-1 sigue un clock entrante.

### Conectar un Arturia BeatStep Pro

El BeatStep Pro tiene 16 knobs y 16 pads, y en el **modo Control** (el botón CONTROL) cada knob y cada pad se puede configurar para enviar el mensaje MIDI que quieras. Se configuran con el programa **MIDI Control Center** de Arturia (los nombres de los menús pueden ser un poco distintos en otras versiones). El FM-1 tiene más controles de los que el Pro tiene knobs, así que la idea es elegir: pon los controles que más usas en los 16 knobs y los 16 pads, y toca el resto en el propio FM-1.

Conecta el Pro al FM-1 con MIDI: el MIDI OUT de 5 pines del Pro al TRS MIDI IN del FM-1, con un adaptador MIDI de 5 pines a TRS de 3,5 mm (tipo A o B: si no llega nada, prueba el otro tipo). Para que vuelvan las luces de los pads, el MIDI OUT del FM-1 debe ir también al MIDI IN del Pro (las luces son opcionales). Los conectores USB de los dos son los dos de tipo "device" y no pueden hablar entre sí, a menos que uses un ordenador o una caja host USB MIDI entre ellos.

1. En el FM-1: GLO settings, REMOTE MIDI CH = 11 (o cualquier canal que no sea TONIC MIDI CH). Si además quieres knobs para parámetros de sonido, pon CC MODE = SELECTED (el canal de Tonic, TONIC MIDI CH = 10, mueve los parámetros de la pista **seleccionada**) o CHANNELS (un canal por pista).
2. En el Pro, en el MIDI Control Center, con el modo Control puesto: para cada **pad** elige el tipo NOTE (o CC), el canal 11 y la nota (o el número de CC) de la tabla *Notas y CC por botón*; elige MOMENTARY (el botón está pulsado mientras mantienes el pad). Para cada **knob** elige el tipo CC y el canal 11, y el número de CC de la tabla *CC por knob* (absoluto), o los números 60 a 66 en modo relativo.
3. Para los knobs de parámetros de sonido (la otra tabla de CC, *CC por parámetro*), da al knob el canal de Tonic (10 en modo SELECTED) o el canal de la pista (modo CHANNELS) y el CC del parámetro.
4. Envía los ajustes al Pro, pásalo al modo Control y prueba: un pad para ENV, luego el knob de K1.

**Una distribución sugerida.** El pad o el knob que está en el panel se llama por su nombre, así que el Pro se convierte en una copia del FM-1:

| Qué | En el Pro | Mensajes (canal 11) |
| --- | --- | --- |
| 6 o 7 knobs: K1, K2, K3, K4, ALGORITHM, SELECT (y PRESET) | 6 o 7 de los 16 knobs | CC 73 a 76, 71, 70 (y 72) |
| Tus parámetros más importantes, por ejemplo MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | los otros 9 o 10 knobs | el CC de *CC por parámetro*, en el canal de Tonic (CC MODE SELECTED) |
| Los botones FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | pads | notas 80 a 93 |
| ACCENT, FILL, FUNC | pads | notas 96, 95, 94 |

Son 17 pads para 16 sitios: deja fuera el que menos uses (los botones PLAY y STOP propios del Pro envían MIDI start y stop, que el FM-1 sigue si activas su clock, mira el paso 5 del Digitakt, así que PLAY y REC se pueden dejar en el propio FM-1), o usa las teclas FUNC, ACCENT y FILL desde un segundo controlador o desde el FM-1.

- Pulsar un pad hace lo que hace el panel: pulsa el pad de ENV, luego gira el knob que es K1 y mueve el parámetro que K1 mueve en la página ENV. Pulsa el pad otra vez y estás en la segunda página, como con el botón.
- Mantén el pad de FUNC (o de FILL) y pulsa otro pad para usar una combinación de botones. Los pads pueden ser momentary, no toggle: el FM-1 lee "abajo" y "arriba" del pad.
- El FM-1 no devuelve los knobs. Si los knobs del Pro tienen anillos o luces, no siguen al FM-1.

### Conectar un teclado MIDI

El FM-1 no puede ser el host de un teclado USB. Usa un teclado con MIDI OUT de 5 pines (con un adaptador de 5 pines a TRS hacia el TRS MIDI IN), o envía un teclado USB a través de un ordenador o de una caja host USB MIDI hacia el socket USB del FM-1.

1. En el FM-1: GLO settings, REMOTE MIDI CH = el canal en el que envía el teclado (1 es el habitual).
2. Toca las notas F3 a G5 (53 a 79). Mantén una tecla para FUNC (nota 78, F#5), ACCENT (nota 73, C#5) o FILL (nota 75, D#5) y pulsa las demás: copiar, pegar, cambiar de pattern, mute y solo funcionan como en el panel. Un teclado de 49 teclas cubre todo el panel; en uno más pequeño, muévelo con los botones de octava.

- **USB audio.** El mismo cable lleva lo que oyen los auriculares, después de MASTER, como una entrada de 2 canales a 44,1 kHz, sin driver (GLO > USB AUDIO = FULL envía el nivel completo diga lo que diga MASTER). El primer instante después de que una app lo abra puede producir un clic.

## 7. Instalar, copia de seguridad, recuperación

- **Pruébalo:** el [emulador](https://luigirossi-music.github.io/fm1-tonic/emu/) ejecuta el mismo código en el navegador.
- **Instalar o actualizar:** abre el [instalador web](https://luigirossi-music.github.io/fm1-tonic/install/) en Chrome o Edge, conecta el FM-1 con un cable USB de datos, pulsa Install y no lo desconectes mientras escribe. Otro firmware no conserva tu proyecto: guárdalo antes en un archivo. «Back to the stock firmware» al final de la misma página vuelve a poner el firmware de M-VAVE. Instalar otro firmware es bajo tu propio riesgo.
- **Copia de seguridad:** la [página de backup](https://luigirossi-music.github.io/fm1-tonic/backup/) guarda el proyecto en un archivo `.x0b` (Back up), lo vuelve a cargar (Restore: para el FM-1 y luego responde ¿RESTORE FROM USB? con SEL), exporta presets como archivos `.mtpreset`, y copia / restaura los lugares 1 a 30, un archivo `.tnp` por lugar (con su canción y notas dentro). Línea de comandos: `python3 tools/x0x_backup.py backup my-song.x0b` (también `restore`, `info`).
- **Si algo sale mal:** mantén OCT- y OCT+ cinco segundos = modo de actualización; mantenerlos al encender = calibración del hardware. Tras un cuelgue, una pantalla roja CRASH reinicia el FM-1; si se cuelga dos veces al arrancar entra en SAFE MODE (sin sonido, el USB funciona: reinstala desde el instalador; PLAY intenta un arranque normal). Si ni eso funciona, el script de rescate para Mac `tools/fm1_rescue.sh` vuelve a poner el firmware de M-VAVE (comprueba cada archivo que escribe; ejecutarlo otra vez es seguro).
- **Si se rechaza una actualización.** Si el FM-1 no quiere cambiar de firmware (por ejemplo con «Back to the stock firmware»), su pantalla de actualización muestra FAILED, un número de error con una razón breve (por ejemplo ERROR -5 HEAD DIFFERS) y el paso en que se detuvo, durante 8 segundos, y después el FM-1 arranca FM1 TONIC otra vez. ERROR -5 significa que la zona de arranque (el «head») de tu FM-1 no es la del firmware al que vas. En ese error la pantalla muestra además el primer byte que difiere, cuántos bytes difieren y los dos checksums (CRC), durante 40 segundos. Apunta esos números si pides ayuda.
- **Un bootloader personalizado.** Si pusiste un bootloader personalizado en el FM-1 (por ejemplo m-bootloader, con M-Flasher), volver al firmware oficial de M-VAVE desde la página web puede ser rechazado con ERROR -5 HEAD DIFFERS. Primero vuelve a poner el bootloader original de M-VAVE (en M-Flasher: FLASH BOOTLOADER, luego STOCK (FROM .FWSC) con el paquete oficial) y después vuelve al firmware original. En el FM-1 del autor, así todo volvió a funcionar.
- **FM-1 más nuevos.** Algunos FM-1 nuevos llevan otro chip flash (ID B36014 en lugar de 856014). FM1 TONIC acepta los dos, así que guardar, presets, copia de seguridad y restauración también funcionan en ellos (aún no probado en una unidad con el chip nuevo).
- **Texto completo** de los capítulos de instalación, backup, rescate y parámetros: `docs/reference/MANUAL_full_wip381.md`.

## 8. El engine

Cada una de las 8 pistas es un sintetizador de batería completo: el engine de FM1 TONIC, sin nada sampleado. Las 8 pistas son idénticas y cada una tiene los mismos **27 ajustes**, guardados por pista y con el preset. Este capítulo es la referencia de todos ellos. Dónde vive cada ajuste se escribe como botón · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

Un golpe suena hasta que sus envelopes se apagan. Un golpe nuevo en la misma pista corta al que aún suena (las baterías son monofónicas), y una pista del choke group es cortada por las demás (fundido de 3 ms).

**Los knobs son curvas, no líneas rectas.** Las frecuencias, los tiempos y la Q son exponenciales: la mitad del knob no es la mitad del valor. En pantalla las frecuencias se muestran en Hz o kHz, el AMOUNT del pitch mod en semitonos (sm) y el pan como L / C / R, el OSC/NOISE MIX como dos porcentajes (100.00/00.00 = solo oscillator, 00.00/100.00 = solo noise); todos los demás knobs muestran un número simple de 0 a 127. Usa esta tabla para ver qué significan esos números.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequency** (oscillator, noise filter, EQ) | 20 Hz | 114 Hz | 650 Hz | 3,7 kHz | 20 kHz |
| **Decay** (oscillator, noise, caída del pitch mod) | 10 ms | 57 ms | 0,33 s | 1,8 s | 10 s |
| **Attack** (oscillator, noise) | 0 | 20 ms | 0,16 s | 1 s | 5 s |
| **Filter Q** | 0,1 | 1,8 | 33 | 600 | 10000 |

Un decay es el tiempo que tarda el sonido en caer al silencio (60 dB abajo).

### Oscillator: el tono

| Ajuste | Dónde | Rango | Qué hace |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE es puro y suave, TRI hueco, SAW brillante y zumbón. |
| **FREQUENCY** | ENV · knob 2 | 20 Hz a 20 kHz | El pitch. Kick de unos 40 a 70 Hz, toms de 80 a 250 Hz, cuerpo de snare de 150 a 250 Hz. OCT- / OCT+ lo mueven una octava. |
| **ATTACK** | ENV · knob 3 | 0 a 5 s | 0 empieza al instante. Súbelo para un crescendo. El primer cuarto del knob está por debajo de 20 ms. |
| **DECAY** | ENV · knob 4 | 10 ms a 10 s | Cuánto suena: corto = click o tic, largo = boom. |

### Pitch mod: el pitch se mueve mientras suena

| Ajuste | Dónde | Rango | Qué hace |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | El tipo de movimiento (abajo). |
| **AMOUNT** | SEL · knob 2 | 64 = nada; hasta 8 octavas a cada lado | Por encima de 64 el pitch sube, por debajo de 64 baja. Con DECAY el sonido empieza tan lejos y se desliza hasta el pitch ajustado. |
| **RATE** | SEL · knob 3 | depende de SHAPE | DECAY: cuánto dura el deslizamiento, de 10 ms a 10 s (caída de kick = corta, láser = larga). SINE: la velocidad del vaivén, de 0 a 2000 Hz; solo los primeros pasos son un vibrato, más alto es FM (campanas, zaps), y un rate más alto también lo hace durar más. RANDOM: lo rápido que el pitch divaga al azar, de 20 Hz a 20 kHz; lento = derivas, rápido = suena metálico. |

### Noise: el chasquido y el siseo

El noise es ruido blanco que pasa por un filtro y un envelope. El oscillator y el noise son independientes: el MIX decide cuánto oyes de cada uno.

| Ajuste | Dónde | Rango | Qué hace |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass conserva los graves (golpe sordo, oscuro), high pass los agudos (hi-hat, siseo), band pass una banda alrededor de la frecuencia. |
| **FILTER FREQUENCY** | LFO · knob 2 | 20 Hz a 20 kHz | Dónde trabaja el filtro. |
| **FILTER Q** | LFO · knob 3 | 0,1 a 10000 | Resonancia. Baja = suave, alrededor del knob 64 = un pico fuerte, alta = el filtro suena como un tono con altura: band pass con una Q alta y un envelope corto es un ping afinado (tom, cowbell, block). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP: una subida rápida y una caída natural, como el oscillator. LIN: subida y caída en línea recta. CLAP: unas pocas ráfagas cortas, como unas manos. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | 0 a 5 s | EXP y LIN: la subida. CLAP: cuánto se queda el noise a nivel completo antes de que empiecen las ráfagas. |
| **ENVELOPE DECAY** | EDIT · knob 4 | 10 ms a 10 s | La caída. En CLAP también fija el espacio entre ráfagas: corto = un zumbido rápido, largo = palmas separadas. |

### Mix, EQ, distorsión

| Ajuste | Dónde | Rango | Qué hace |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | 100.00/00.00 a 00.00/100.00 | La pantalla muestra la parte de oscillator y la parte de noise en porcentaje. 100.00/00.00 = solo oscillator, 49.61/50.39 (el medio del knob) = ambos a nivel completo, 00.00/100.00 = solo noise. Una pista nueva empieza en 100.00/00.00: no hay noise hasta que lo mueves. |
| **EQ FREQUENCY** | FX · knob 2 | 20 Hz a 20 kHz | El centro de la única banda de EQ. |
| **DIST** | FX · knob 3 | 0 a 127 | Distorsión, muy pronunciada: el primer cuarto es un calor suave, pasado el medio es fuerte, arriba del todo es un fuzz. Es asimétrica, así que añade volumen y aspereza. |
| **EQ GAIN** | FX · knob 4 | 64 = plano; 40 dB a cada lado | Realce o corte de la banda (ancha, una sola campana). El EQ va **antes** de la distorsión, así que realzar y luego distorsionar da un sonido más pesado que al revés. |

### Velocity: accents que cambian el sonido

El secuenciador toca un step normal a un tercio aproximado de la velocity máxima y un step con accent a la máxima. Los tres knobs VELOCITY (GLO · VELOCITY, knobs 1 a 3) dicen cuánto la sigue cada parte.

| Ajuste | Dónde | Qué hace |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = el oscillator ignora la velocity. Más alto = en los steps normales suena más bajo, los accents siguen a tope. |
| **NOISE** | GLO · knob 2 | Lo mismo para el noise. |
| **PITCH MOD** | GLO · knob 3 | Lo mismo para la cantidad de pitch mod: en los steps normales el movimiento se encoge. |

Es muy pronunciado: un valor pequeño ya recorta mucho un step normal, y desde más o menos el knob 95 un step normal pierde esa parte por completo. Con los tres a 0, un accent suena exactamente como un step normal: el accent solo se oye a través de estos knobs. Por ejemplo, una snare con VELOCITY OSC alto tiene su tono solo en los accents y toca solo noise en los steps normales.

### Output: level, pan, cuts, sends

| Ajuste | Dónde | Rango | Qué hace |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | silencio hasta unos +10 dB (por defecto 101 = unos -2,5 dB) | El volumen de la pista. La voz satura en el fondo de escala: si crepita, bájalo. |
| **PAN** | HOME · knob 2 | 0 izquierda, 64 centro, 127 derecha | Posición en el campo estéreo. |
| **LOW CUT** | HOME · knob 3 | 20 a 663 Hz | Quita los graves (12 dB por octava). A 20 Hz no hace nada audible. |
| **HIGH CUT** | HOME · knob 4 | de 20 kHz a 1 kHz | Quita los agudos (12 dB por octava). Todo a la derecha = abierto. |
| **REVERB SEND** | FX, 2ª pulsación · knob 1 | 0 a 127 | Cuánto de la pista va a la reverb. |
| **DELAY SEND** | FX, 2ª pulsación · knob 2 | 0 a 127 | Lo mismo para el delay. |
| **CHORUS SEND** | FX, 2ª pulsación · knob 3 | 0 a 127 | Lo mismo para el chorus (un chorus ancho y pleno). |

Los sends salen después de los cuts y del sidechain, antes del pan, y funcionan diga lo que diga el D/W de PERFORM y ALL FX.

### Alrededor de la voz

Compartido por todas las pistas:

- **Choke group** (EDIT, ALGORITHM a la derecha): un golpe de una pista del grupo detiene a las demás al instante (el hi-hat cerrado detiene al abierto).
- **Sidechain** (FX, 2ª pulsación): una pista de entrada hace que las pistas que elijas en la pantalla SIDECHAIN bajen mientras ella suena; es un compresor con entrada lateral; el knob de threshold (SENDS, knob 4, o knob 1 en la pantalla SIDECHAIN) va de 0.0 dB (todo a la derecha = off) hasta -59 dB, y luego -INF.
- **Low cut master** (PERFORM · knob 3, 20 a 663 Hz): un low cut sobre toda la mezcla, antes del compresor.
- **Compresor** (GLO · COMP): 4:1, soft knee, attack de 0,1 a 100 ms, release de 10 a 1500 ms, threshold de -48 a 0 dB, make-up de 0 a 24 dB. Un limiter después mantiene la salida por debajo del fondo de escala.
- **Reverb** (mantener FX): decay, tone, low cut, nivel de return; una sala granulada de los primeros tiempos del digital. **Delay** (mantener HOME): tiempo sincronizado con el tempo (1/32 a 1/2), feedback, tone, TAPE (digital limpio a cinta gastada), low cut, return, ping-pong.

### Enhanced y classic

22 de los 27 ajustes son lo que lleva un preset de Patternarium (los 21 ajustes de sonido, level incluido, más el pan). Cinco son **extras de FM1 TONIC**: LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND y CHORUS SEND, igual que el choke group, el sidechain, la sección master, los p-locks, la chance y el microtiming. En **classic** (GLO > settings > TONIC ENGINE) los cinco extras quedan en gris y en silencio, y el sidechain también, así que lo que construyes usa solo los ajustes que lleva un archivo `.mtpreset`; los valores vuelven en enhanced. Un preset de Patternarium cargado conserva sus valores exactos hasta que giras ese knob.

### Recetas de sonido

Son puntos de partida: cambia un valor cada vez y escucha.

#### Kick

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

AMOUNT es la profundidad de la caída y RATE su velocidad. Para un click, pon MIX 40 en FX (MIXER), luego en LFO: MODE HIGH PASS, FREQUENCY 2.9 kHz, y en EDIT: DECAY 15. Para un boom más largo, sube ENV DECAY.

#### Snare

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | déjalo | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Más chasquido: sube MIX. Más cuerpo: bájalo. Para ghost notes suaves, pon GLO (VELOCITY) NOISE en 30: los steps normales tocan el noise más bajo y los accents lo tocan a tope.

#### Hi-hat cerrado

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | no se oye (OSC/NOISE MIX 00.00/100.00), déjalo | | | |
| **ENV** (OSCILLATOR) | no se oye (OSC/NOISE MIX 00.00/100.00), déjalo | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | déjalo | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

OSC/NOISE MIX 00.00/100.00 significa solo noise. Baja la frecuencia de LFO para un hi-hat más oscuro.

#### Hi-hat abierto

Igual que el hi-hat cerrado, con **EDIT DECAY 68**. Pon los dos hi-hats en un **choke group** para que el cerrado detenga al abierto: en cada una de las dos pistas mantén FUNC y gira el knob 2 de EDIT a la derecha.

#### Clap

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | no se oye (OSC/NOISE MIX 00.00/100.00), déjalo | | | |
| **ENV** (OSCILLATOR) | no se oye (OSC/NOISE MIX 00.00/100.00), déjalo | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | déjalo | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Con estos valores obtienes 3 o 4 ráfagas rápidas en una décima de segundo. EDIT DECAY más bajo = un zumbido más apretado, más alto = palmas más lentas y separadas y una cola más larga (75 a 85). Un poco de reverb send (FX, 2ª pulsación: SENDS) lo convierte en un clap de sala.

#### Tom

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Usa el mismo sonido en otras pistas con otra FREQUENCY (80 Hz para un tom de suelo, 200 Hz para un tom agudo).

#### Zap

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

El pitch cae 4 octavas en unos 0,1 s y todo el zap termina en unos 0,15 s (con DECAY 75 dura unos 0,6 s). Mándalo al delay (FX, 2ª pulsación: SENDS) para un láser clásico.

#### Rimshot

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | déjalo | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Un clic seco y corto (unos 45 ms). Sube DIST para un rim más agresivo; baja el MIX hacia la izquierda para más cuerpo de tono.

#### Sub bass

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Una nota grave de unos 0,9 s con una pequeña caída de pitch al inicio y algo de DIST para que se oiga en altavoces pequeños. Cambia FREQUENCY (de 30 a 60 Hz) para otra nota, o recorta DECAY para un kick largo.

#### Conga

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | déjalo | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Un tono redondo con un golpe de noise muy corto (unos 0,2 s en total). Sube FREQUENCY (por ejemplo 400 Hz) en otra pista para una conga aguda.

#### Clave

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | déjalo |

Un tono agudo y seco de unos 0,15 s, con un pequeño temblor aleatorio del pitch (AMOUNT +24.94 sm, RATE 901 Hz). Cambia FREQUENCY (por ejemplo de 400 Hz a 1 kHz) para otra afinación.

#### Synth keys

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | déjalo | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **EDIT** (NOISE ENVELOPE) | no se oye (OSC/NOISE MIX 100.00/00.00), déjalo | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | déjalo |

Casi un piano eléctrico, casi un synth: una nota triangle distorsionada de unos 0,7 s. El pitch propio de la pista es 725 Hz; tócalo en la página ARP y usa OCT- / OCT+ para otras octavas. Con GLO (VELOCITY) OSC 60 y PITCH MOD 65, los pasos normales suenan más bajos que los acentos.

#### Japan suspense

| Botón | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | déjalo | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | déjalo |

Un sonido de suspense de unos 2,7 s: una nota saw que baja desde arriba, mezclada con noise pulsante filtrado con paso alto (EDIT MODE CLAP). Con GLO (VELOCITY) OSC 82 los acentos suenan mucho más fuerte que los pasos normales.

**Consejos.** Para oír una parte sola, gira el MIX del todo a la izquierda (100.00/00.00, solo oscillator) o del todo a la derecha (00.00/100.00, solo noise). Para que los accents cambien el sonido y no solo el volumen, sube los knobs de GLO. Para probar un valor en un solo step, mantén el step y gira el knob (p-lock, capítulo 4). Un sonido que te guste se conserva con SAVE (capítulo 5).

## 9. Créditos

**FM1 TONIC está hecho por Luigi Rossi**, el desarrollador y la mente creativa de este firmware: la caja de ritmos FM1 Tonic, su secuenciador, sus pantallas, sus presets y las herramientas web (emulador, instalador, backup). Es software libre bajo la GNU General Public License, versión 3; si compartes el firmware debes compartir su código fuente.

**Luigi Rossi en línea:** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md lista el origen y la licencia de cada archivo. Se apoya en el trabajo de:

- **libpo32** de Eric Lewis (MIT): el punto de partida del código de síntesis de batería de FM1 TONIC. Nada está sampleado.
- **X0X** de Charles Vestal, el firmware del que creció FM1 TONIC, y las páginas web (emulador, instalador, backup); X0X es un fork de **Felucca** de Leo Kuroshita (@kurogedelic), Hügelton Instruments: la plataforma (capa de hardware, USB, cargador de actualización, instalador, almacenamiento) y la placa de recuperación FM-1-transporter.
- La reverb y el delay están portados de **9W9** de athousanddetails, basado en **ER-99** de Matthew Cieplak (GPL-3.0). El compresor master sigue a Giannoulis, Massberg y Reiss; el filtro master es el filtro de variable de estado TPT de Vadim Zavalishin.
- **Melodee** de keremimo y **Jangada** de zednaked: lo que descubrieron sobre el segundo núcleo del FM-1.
- Fuentes: **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), todas bajo SIL Open Font License.

M-VAVE y FM-1 son marcas de sus propietarios. FM1 TONIC no está conectado con M-VAVE, Sonic Charge ni Luigi Rossi, ni cuenta con su aval.
