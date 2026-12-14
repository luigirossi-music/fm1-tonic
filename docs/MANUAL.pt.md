# FM1 TONIC

Inspirado no Microtonic VST da Sonic Charge, o FM1 TONIC é um sintetizador de bateria de 8 vozes em que cada som é sintetizado do zero, sem nenhum sample. Ele combina um motor de percussão profundo com um sequencer de 1 a 64 steps (com accents, fills e 16 patterns por projeto), um mixer integrado com level e pan, reverb, delay e um compressor master. Com 30 project places (2 presets de demonstração + 28 lugares seus) e um fluxo de trabalho pensado para o palco, ele vai sem esforço de beats rítmicos e marcantes a texturas ambient em evolução.

## Características

**Som**

- Sintetizador de bateria de 8 vozes: cada track tem o seu próprio oscillator, pitch mod, noise, mix, EQ e distorção.
- Level e pan por track, e reverb send e delay send por track (mais low cut e high cut no engine Enhanced).
- Engine Enhanced ou Classic (Classic = só os ajustes básicos de som, sem os extras do FM1 TONIC).
- Randomizer de track: um som novo aleatório para a track selecionada, ou para as 8 tracks de uma vez (RANDOM ALL VOICES).
- ALTER: uma pequena mudança num som, para uma track ou para as 8 de uma vez (RANDOM muda tudo, ALTER só um pouco).
- Morph de som A / B: cada track guarda dois sons, A e B, e um slider mistura as oito tracks entre eles; cada track pode ser travada em A ou em B.
- Choke groups (por exemplo hi-hat fechado e aberto).
- Compressor sidechain: uma faixa (a entrada, por exemplo o kick) abaixa as faixas que você escolher, com um threshold de 0 dB até -INF.

**Sequencer**

- Sequencer de 64 steps, 16 patterns por projeto (mais um banco de patterns 2, patterns 17-32, em beta: FUNC + SELECT; um projeto salvo ainda guarda só os patterns 1-16). Comprimento fixo de 8, 16, 32 ou 64 steps, ou comprimento livre de 1 a 64.
- Song mode: compassos com repetições (x1 a x16 ou LOOP), editados na tela SONG.
- Accent global (+1 a +10) e accent por track, fill com retrig (2x, 4x, 8x) e trig % (chance) em cada step.
- Parameter lock (limitado: 3 knobs por track em cada pattern).
- Record automation (limitado: 3 knobs por track).
- Gravação ao vivo, quantized ou unquantized. Swing, quantization e tempo.
- Teclado (ARP): toque uma track como um teclado, e grave as notas nos steps (um piano roll).
- Copiar e colar um pattern, o som de uma track, os steps de uma track num pattern, e um pattern na hora enquanto a música toca.
- Mute e solo (no PERFORM e no mixer do GLO; o modo continua ligado quando você sai da página).
- Segurar SEQ (toque longo) para todos os sons que ainda estão soando.
- Undo e redo.

**Mixagem e performance**

- Mixer master: level e pan de cada track (o ponto vermelho marca o centro).
- Compressor master.
- Página Performance: 2 efeitos master (reverb e delay), um low cut e ALL FX OFF, com o pattern que está tocando num pad elevado e o próximo pattern num pad roxo que pisca (GLO > PERFORM LOOK).
- Página Memory: quanto da memória do projeto está ocupada.
- Indicador de bateria (três níveis, no canto superior direito) e um aviso LOW BATTERY em tela cheia.

**Projetos e salvamento**

- 30 project places: 2 presets de demonstração (lugares 1 e 2) e 28 seus.
- Autosave e quick save.
- Nome do projeto: GENERATE ou MANUAL. Renomear o projeto.
- Backup e restauração pela página web. Exportação e importação de presets `.mtpreset`.
- Os presets funcionam nos dois sentidos: carregue presets `.mtpreset` do Patternarium e do Microtonic, e exporte os seus de volta para o Microtonic VST (testado; o som é muito parecido, não idêntico).

**Tela, luzes e ajustes**

- Indicador LED 4/4 (teclas brancas 1, 5, 9 e 13), luz das teclas on ou off.
- Caixa de valor (um knob que você gira mostra seu nome e seu valor numa caixa), zoom knob (o knob girado cresce 35 %), tema de cor.
- Volume de saída NORMAL ou LOUD. USB audio.

**MIDI**

- Seletor de canal MIDI, notes out on ou off, clock out on ou off.
- Control changes (CC): 27 parâmetros de som, por track selecionada ou por canal MIDI.
- Painel remoto: toque as teclas do próprio FM-1, aperte seus botões e gire seus knobs a partir de um teclado externo, de um Digitakt ou de um Arturia BeatStep Pro.

## 1. O painel

![O painel do FM1 TONIC: knobs MASTER, SELECT, PRESETS, ALGORITHM e KNOB 1 a 4; botões FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- e OCT+; teclas pretas TRACK 1 a 8, ACCENT, FILL, FUNC; teclas brancas 1 a 16](img/fm1-tonic-panel.svg "")

- **Knobs.** MASTER é o volume. SELECT muda de página (em uma lista: para cima e para baixo; em SEQ e ARP: a faixa). PRESETS escolhe um dos 30 lugares. KNOB 1 a 4 ajustam os quatro valores da página que aparece na tela (o que você gira é ampliado). ALGORITHM passa para uma segunda página, conforme a página (em SEQ e ARP muda a página de steps; as tabelas de páginas indicam). Um pequeno triângulo azul em um canto inferior da tela significa que existe uma segunda página atrás de ALGORITHM: triângulo direito = gire ALGORITHM para a direita, triângulo esquerdo = gire-o para a esquerda para voltar.
- **Teclas pretas.** De 1 a 8 são TRACK 1 a 8, 9 é ACCENT, 10 é FILL, 11 é FUNC.
- **Teclas brancas de 1 a 16** são os 16 steps da faixa selecionada. Um pattern pode ter até 64 steps, mostrados 16 de cada vez (veja SEQ). As teclas são brancas, e a linha azul dentro de cada tecla é a sua luz: é a única parte que acende ou pisca (um trig, o step que toca, o LED 4/4).
- **OCT- / OCT+** movem o tom da faixa selecionada em uma oitava (em ARP: a oitava do teclado). Em uma pergunta, OCT+ = YES, OCT- = NO. Na tela SONG: OCT- apaga a linha, OCT+ adiciona uma linha.
- **A barra superior (o cabeçalho).** Na maioria das páginas ela fica discreta: à esquerda a **barra A / B** e à direita a **bateria**. A barra A / B é uma barra grossa que sempre parte do meio: o preenchimento azul vai para a esquerda (mais do som A) ou para a direita (mais do som B), um marcador mostra onde ela termina, e um A grande e um B grande ficam nos dois lados (o lado que soa é a letra clara). Enquanto o sequenciador toca, a barra pulsa com o tempo. **Mantenha FUNC** para ver os três chips: [P1] o pattern que toca (no modo song S e o número do compasso; um pattern esperando para começar pisca dentro, por exemplo P1>2), [PATTERN BANK 1 / 2] e [TRACK n] a faixa selecionada (no banco 2 os chips ficam vermelhos), junto com o tempo, o símbolo de play e um ponto vermelho REC enquanto grava (pisca como o botão REC). As páginas PERFORM e ARP mantêm o cabeçalho completo o tempo todo. Um botão que você aperta mostra a sua mensagem sobre o cabeçalho por um instante. O nome da página não está escrito na barra.

### Índice

1. O painel {#s1}
  - Lista completa de funções
2. O caminho do sinal {#s2}
3. Páginas, botão por botão {#s3}
  - Combinações de botões
  - Folha rápida do tema
4. Tocar {#s4}
  - Os patterns
  - Folha rápida dos patterns
  - Copiar e colar tudo
  - Folha rápida de copiar e colar
  - Aleatório e alter
  - Folha rápida do aleatório e do alter
  - Gravação e modo sequenciador
  - Modo song
  - Folha rápida do modo song
5. Presets e salvamento {#s5}
  - Salvar
  - Folha rápida de salvamento
6. Luzes, MIDI e USB {#s6}
  - Control changes (CC)
7. Instalar, backup, recuperação {#s7}
8. O engine {#s8}
  - Receitas de som
9. Créditos {#s9}

---

**Como ler as tabelas de páginas.** Cada botão tem uma tabela, com uma linha por página. O texto normal é o que o controle faz sozinho. {r:Vermelho} é o que ele faz com **FUNC** pressionado, {o:laranja} é o que ele faz com **FILL** pressionado (ao estilo do Digitakt).

**O que vale em todas as páginas** (as tabelas seguintes não repetem isso):

| Teclas | O que faz |
|---|---|
| Tecla preta de 1 a 8 | Seleciona a faixa e a toca (também durante a reprodução). |
| Tecla branca de 1 a 16 | Os steps: um toque = trig ligado, outro toque = desligado. Um pattern tem até 64 steps, mostrados 16 de cada vez. |
| Tecla branca mantida + ACCENT / FILL | Esse step recebe um accent / um fill (de novo = retira). |
| ACCENT ou FILL mantido | Os trigs da faixa que têm esse accent / fill piscam nas teclas brancas (os outros trigs continuam acesos). |
| {r:FUNC + tecla preta de 1 a 8} / {o:FILL + tecla preta de 1 a 8} | Coloca a faixa em mute / em solo (de novo = volta ao normal). |
| {r:FUNC + tecla branca} | Troca de pattern (durante a reprodução: no fim do compasso). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Copia o pattern / cola (pergunta PASTE PATTERN?) / apaga (pergunta CLEAR PATTERN?). OCT+ = sim, OCT- = não. |
| {r:FUNC + tecla preta de 1 a 8 mantida, depois ACCENT / FILL / PLAY} | Copia o som dessa faixa / cola / apaga o pattern dessa faixa (pede confirmação). |
| {r:FUNC + SEQ} | Modo song ligado / desligado (pede confirmação). |
| {r:FUNC + SELECT} | Banco de patterns 1 / 2 (patterns 1-16 / 17-32). Beta. |
| {r:FUNC + ARP} | Apaga a song (pede confirmação). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Salvamento rápido no lugar carregado / renomeia o projeto. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + um knob | Esse knob volta ao valor padrão. |
| GLO + ACCENT / GLO + FILL | Desfazer / refazer (em qualquer página). |
| REC + PLAY, depois teclas e knobs | Gravação ao vivo: as teclas pretas de 1 a 8 escrevem trigs, os knobs escrevem automação (3 knobs por faixa). |
| PLAY | Inicia e para o pattern. |
| OCT- / OCT+ | O tom da faixa uma oitava abaixo / acima. Em uma pergunta: NO / YES. Na tela SONG: OCT- apaga a linha, OCT+ adiciona uma linha. |

Exceções: em PERFORM, na página de patterns e no mixer GLO as teclas pretas são botões de mute; em ARP todas as teclas são teclas de teclado. Estão todas na lista seguinte.

**Onde as teclas fazem outra coisa.** As teclas do painel (teclas pretas de 1 a 8 = faixas, ACCENT, FILL, FUNC, teclas brancas de 1 a 16 = steps) e os atalhos acima valem em todas as páginas deste manual, exceto nas páginas desta lista, onde as teclas têm outra função:

| Página | O que as teclas fazem ali |
|---|---|
| **ARP** | Todas as teclas, brancas e pretas, são teclas de teclado que tocam a voz selecionada. |
| **PERFORM, PATTERN** (SEQ, 2ª pressão), **MIXER GLO** | As teclas pretas de 1 a 8 são botões de mute (botões de solo no modo SOLO), não selecionam a faixa. As teclas brancas de 1 a 16 escolhem o próximo pattern. FUNC e FILL, com um toque, alternam entre o modo MUTE e o modo SOLO. |
| **SIDECHAIN** (SENDS, ALGORITHM à direita) | As teclas pretas de 1 a 8 escolhem quais faixas o compressor sidechain abaixa. |
| **CHOKE** (EDIT, ALGORITHM à direita) | As teclas pretas de 1 a 8 escolhem quais faixas estão no grupo choke. |
| **Telas SONG e PATTERNS** (modo song) | As teclas brancas de 1 a 16 escrevem um pattern no compasso. FILL apaga o compasso. |
| **Modo copiar-colar** (depois de FUNC + ACCENT) | As teclas brancas de 1 a 16 são os lugares onde colar. |
| **FUNC mantido** | As teclas brancas de 1 a 16 são os patterns de 1 a 16 (os patterns de 17 a 32 no banco 2, veja FUNC + SELECT); as teclas acendem onde um pattern ou uma faixa tem notas. |

**Coisas que existem só em algumas páginas.**

| Página | Teclas | O que faz |
|---|---|---|
| Páginas de som: MIXER, SEL, ENV, LFO, EDIT, VELOCITY | Tecla branca mantida + knob 1 a 4 | **P-lock**: esse step recebe um valor próprio do knob. Tecla branca mantida + SAVE + o mesmo knob o remove. Uma faixa guarda 3 knobs com p-lock por pattern. |
| Todas as páginas, exceto PERFORM, o mixer GLO, HOME, SONG, COMP e as listas | Tecla branca mantida + SELECT | A **chance** desse step: de 5 a 100 %, depois 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | A frequência do oscilador uma oitava abaixo / acima. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, toque em EDIT}, EDIT ou LFO mantido + {r:FUNC + ACCENT / FILL / PLAY} | Entra no / sai do grupo choke; DELETE AUTOMATION?; copia / cola / zera esta página da faixa. |
| SEQ | Knobs, SELECT, ALGORITHM, {o:FILL + SEQ} | Veja a tabela de SEQ no capítulo 3. |
| GLO > VELOCITY | {o:FILL + knob 4}; tecla preta 8 mantida + knob 4 | Um novo som aleatório para TODAS as faixas; ALTER de todas as faixas (uma pequena mudança). |
| SEL | {r:FUNC + knob 4}; uma tecla de faixa (preta de 1 a 8) mantida + knob 4 | Um novo som aleatório para a faixa selecionada; ALTER dessa faixa (uma pequena mudança). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (ou HOME mantido + SELECT) | O tempo (andamento). |

### Lista completa de funções

Tudo o que o FM1 Tonic sabe fazer, num só lugar. O capítulo 3 explica como.

**O engine de som (8 vozes)**

- 8 vozes de sintetizador de bateria; cada som é criado do zero, sem samples.
- Oscilador: seno, triângulo ou dente de serra, de 20 Hz a 20 kHz, com attack e decay.
- Pitch mod: forma decay, seno ou aleatória, com quantidade e velocidade.
- Ruído: um filtro (passa-baixo, passa-banda ou passa-alto) com frequência e Q, e um envelope de ruído (exponencial, linear ou clap) com attack e decay.
- Mistura oscilador / ruído, EQ (frequência e ganho) e distorção.
- Acentos de velocity que mudam o som: quanto a velocity move o oscilador, o ruído e o pitch mod.
- Por faixa: nível, pan, low cut e high cut.
- Engine Enhanced ou Classic (Classic = só os ajustes básicos do som).
- Um som aleatório para uma faixa ou para as 8 de uma vez; o aleatório nunca chega à distorção máxima.
- ALTER: uma pequena mudança num som (cerca de 6 % de cada faixa de valores; nível, pan, sends e escolhas não são tocados), para uma faixa ou para as 8 de uma vez.
- Morph de som A / B: dois sons para cada faixa e um slider que mistura as oito faixas entre eles (o slider é a barra A / B no cabeçalho); uma faixa pode ser travada em A ou em B.
- Grupos de choke (um hi-hat fechado corta um aberto).
- 13 Receitas de som como ponto de partida: kick, snare, closed hat, open hat, clap, tom, zap, rimshot, sub bass, conga, clave, synth keys, japan suspense.

**Efeitos**

- Três efeitos de send, com um send em cada faixa: reverb, delay e chorus.
- Reverb: decay, tom, low cut e nível de retorno.
- Delay: tempo (com valores de tercina e pontuados), feedback, tom, desgaste de fita, low cut, nível de retorno e ping-pong.
- Chorus: um chorus largo e cheio, com o seu próprio send em cada faixa, mostrado com losangos azuis.
- Compressor sidechain: uma faixa de entrada (por exemplo o kick) baixa as faixas que você escolher; limiar de 0 dB até -INF; indicador de nível ao vivo da faixa de entrada.
- Compressor master com attack, release, limiar e make-up, e uma agulha que mostra a redução de ganho.
- Low cut master.

**Performance**

- Página PERFORM: dry / wet de reverb e delay, low cut master e ALL FX ligado / desligado, o slider SOUND MORPH, e o pattern que toca mostrado num pad elevado (ou como um número grande: GLO > PERFORM LOOK).
- Segurar SEQ (toque longo) apaga aos poucos todos os sons que ainda estão soando.
- Escolha o próximo pattern com as teclas brancas enquanto a música toca.
- Mute e solo (vários solos ao mesmo tempo) no PERFORM e no mixer; o modo continua ativo quando você sai da página.
- Copiar e colar um pattern na hora, enquanto ele toca.
- Toque as vozes com as teclas pretas enquanto a sequência roda.

**Mixer**

- Mixer master com nível e pan das 8 faixas, animação de batida e a marca vermelha do pan no centro.

**Sequenciador**

- Sequenciador de 64 passos, 16 patterns por projeto; comprimento fixo de 8, 16, 32 ou 64 passos, ou livre de 1 a 64.
- Banco de patterns 2 (patterns 17 a 32), em beta: um projeto salvo ainda guarda só os patterns 1 a 16, por isso os patterns 17 a 32 se perdem ao salvar e carregar.
- Modo song: compassos com repetições (x1 a x16 ou LOOP), editados na tela SONG.
- Acento (global +1 a +10 e por faixa), fill com retrig (2x, 4x, 8x) e trig % (probabilidade) em cada passo.
- Parameter lock e automação gravada, limitados a 3 knobs por faixa em cada pattern.
- Gravação ao vivo, quantizada ou não quantizada; quantização, swing (global ou por pattern) e tempo.
- Keyboard piano roll: toque uma faixa como um teclado e grave as notas nos passos, mostradas como um piano roll.
- Copiar, colar e apagar um pattern, o som de uma faixa ou os passos de uma faixa num pattern; apagar todos os patterns; desfazer e refazer.

**Projetos e presets**

- 30 lugares de projeto (2 presets de demonstração e 28 seus), com salvamento automático e salvamento rápido.
- Nomes de projeto: gerados ou digitados à mão.
- Backup e restauração pela página web.
- Presets `.mtpreset` nos dois sentidos: carregue-os e exporte os seus.

**Tela e ajustes**

- Temas de cor, incluindo a skin Grigiotonic com knobs horizontais e a skin escura Nerotonic; a cor se escolhe à parte (SCREEN COLOUR: ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) e vale para as duas.
- Caixa de valor: um knob que você gira mostra seu nome e seu valor numa caixa (K1 e K2 na metade de baixo da tela, K3 e K4 na metade de cima), a mesma caixa que os sliders têm. Com GLO > ZOOM KNOB em YES, o knob K3 ou K4 que você gira também cresce 35 % onde está.
- PERFORM LOOK: o pattern em pads elevados (o padrão) ou o número grande.
- Página Memory: o quanto a memória do projeto está cheia.
- Indicador de bateria e aviso de LOW BATTERY.
- LED 4/4, luz das teclas, volume de saída NORMAL ou LOUD, áudio USB.

**MIDI**

- Canal MIDI, notes out e clock out.
- Control changes: 27 parâmetros de som (incluindo CC 114 = send de chorus), por faixa escolhida ou por canal MIDI, e CC 115 = o slider A / B.
- Painel remoto: toque as teclas do próprio FM-1, aperte seus 14 botões e gire seus knobs a partir de um teclado MIDI externo, de uma groovebox ou de um controlador de pads (Arturia BeatStep Pro).


## 2. O caminho do sinal

![O engine do FM1 TONIC: cada uma das 8 faixas tem um modulador de tom e oscillator, um filtro de noise e um envelope de noise, um mix, uma distorção e um EQ, depois cuts, level e pan; as 8 faixas passam pelo sidechain, pelo low cut master e pelo compressor até o volume master; reverb, delay e chorus são efeitos de send](img/fm1-engine.svg "O caminho completo do sinal. A palavrinha em cada caixa é o botão que abre essa página.")

Cada faixa faz o seu som do zero com o engine de bateria do FM1 TONIC: um modulador de tom e oscillator, um filtro e um envelope de noise, um mix, uma distorção e um EQ, depois os cuts, o level e o pan da faixa; as 8 faixas passam pelo sidechain, pelo low cut master e pelo compressor até o MASTER, com reverb, delay e chorus como efeitos de send. O capítulo 8 explica cada ajuste.

**Enhanced e classic.** GLO > settings > Tonic Engine vem em **enhanced** por padrão. Em **classic** os extras do FM1 TONIC (os cuts da faixa, os sends, o sidechain) ficam acinzentados e não fazem nada, então o som usa só os ajustes que um arquivo `.mtpreset` pode levar. Os valores deles são guardados e voltam com o enhanced. Level e pan continuam disponíveis em classic. O modo é global, não é salvo em um preset.

## 3. Páginas, botão por botão

Uma página com valores de **faixa** (knobs 1 a 4 das páginas de som) pertence à faixa selecionada: troque de faixa com uma tecla preta de 1 a 8 e os valores mudam. EDIT ou LFO mantido + {r:FUNC + ACCENT / FILL / PLAY} copia, cola e zera **esta página** da faixa (só nas páginas de faixa).

**Volta onde você parou.** Cada botão com mais de uma página (FX, HOME, GLO, SEQ, EDIT) lembra a página em que você estava. Vá para a página de outro botão e toque nele de novo, de onde estiver: você volta à página que deixou, com a sua tela SIDECHAIN ou CHOKE se estava aberta.

### FX

Toque = MIXER → SENDS → MIXER. Mantido (meio segundo) = REVERB. A partir da página de outro botão, FX volta à última página de FX que você deixou.

| Página | Knob 1 · 2 · 3 · 4 | Também nesta página |
|---|---|---|
| **MIXER** (1º toque) | Mix OSC / NOISE · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = flat) | Tecla branca mantida + knob: p-lock. SAVE + knob: esquece esse lock ou movimento. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (em dB, como o de um compressor: todo à direita = 0.0 dB = o sidechain não faz nada, para a esquerda desce até -59 dB, e o último passo à esquerda é -INF; girá-lo abre a tela SIDECHAIN) | ALGORITHM à direita: também a tela SIDECHAIN (abaixo), onde você escolhe a entrada. Os sends funcionam seja o que for que PERFORM D/W e ALL FX digam. O send do chorus mostra losangos azuis que saem de trás do losango do meio conforme você o aumenta. |
| **SIDECHAIN** (SENDS, ALGORITHM à direita) | THRESHOLD · INPUT (faixa de 1 a 8) | Teclas pretas de 1 a 8: azul = abaixada pelo sidechain, cinza = não, roxo = a entrada. A entrada não pode ser abaixada. Nada é abaixado até você escolher. A barra azul ao lado do threshold é o nível ao vivo da faixa de entrada (uma marquinha segura o pico); a barra roxa à direita mostra quanto o sidechain abaixa agora. ALGORITHM à esquerda ou HOME: volta. |
| **REVERB** (FX mantido) | DECAY · TONE | ALGORITHM à direita: REVERB 2. |
| **REVERB 2** | LOW CUT (do que entra no reverb) · RETURN (level no mix) | ALGORITHM à esquerda: volta. |
| **DELAY** (mantenha HOME também) | TIME (1/32 ... 1/2, com valores T e pontuados) · FEEDBACK · TONE · TAPE (o primeiro oitavo = digital limpo, depois fita com mais desgaste) | ALGORITHM à direita: DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM à esquerda: volta. |

O sidechain é um compressor com uma entrada lateral: escuta a faixa de entrada e abaixa as faixas escolhidas enquanto a entrada soa mais forte que o threshold (fixos: ratio 4:1, soft knee, attack 1 ms, release 30 ms). Um kick longo as abaixa por mais tempo; uma entrada em mute não abaixa nada; os sends das faixas também são abaixados. Um kick normal começa a abaixá-las perto de -10 dB e forte de -25 dB para baixo, então quase todo o trabalho fica nos três quartos da esquerda do knob; em -INF tudo o que a entrada toca as abaixa o máximo que o compressor consegue. Um ponto vermelho mostra uma faixa abaixada pelo sidechain, um ponto roxo a entrada; o ponto acompanha a redução de ganho real (com o knob todo à direita nada é abaixado e o ponto fica escuro). Um sidechain para todas as faixas, salvo com o preset (um preset feito com uma versão anterior mantém seus números mas soa diferente: o valor antigo era uma profundidade, agora é um threshold).

### HOME

Toque = MIXER 2 → PERFORM → MIXER 2. Mantido = DELAY.

| Página | Knob 1 · 2 · 3 · 4 | Também nesta página |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, nunca desligado) · HIGH CUT (20 kHz até 1 kHz) | Os dois cuts ficam acinzentados em classic. |
| **PERFORM** (2º toque) | REVERB D/W · DELAY D/W (0-100 %, 0 ao ligar) · MASTER LOW CUT (20-663 Hz) · ALL FX (direita ligado, esquerda desligado) | O pattern que está tocando aparece num pad azul elevado (P1). Quando há um pattern em fila, o pad desliza para a esquerda e um pad roxo com o próximo pattern pisca à direita (com GLO > PERFORM LOOK = NUMBER você vê o número grande, e uma caixa roxa que diz PATTERN n). O slider SOUND MORPH fica sob o pattern, acima dos knobs. ALGORITHM: move o slider SOUND MORPH (a barra A / B) em passos grandes; ACCENT + ALGORITHM: em passos finos. SELECT: passa para REVERB e DELAY (não move o slider). Teclas pretas de 1 a 8: mute. Teclas brancas de 1 a 16: próximo pattern (no modo song não fazem nada: quem manda é a song, e a caixa roxa mostra o próximo compasso da song). {r:FUNC toque}: modo MUTE, ou tira o mute de todas. {o:FILL toque}: modo SOLO, ou limpa todos os solos. Sem p-locks. |

ALL FX desligado silencia os dois sends D/W do PERFORM e o low cut master; os sends próprios das faixas continuam funcionando. Mutes e solos são compartilhados pelo PERFORM, pela página de patterns e pelo mixer GLO; os solos não são salvos e acabam quando um preset é carregado. O modo escolhido (MUTE ou SOLO) continua quando você sai da página e volta. Nas teclas pretas uma faixa em mute pisca e uma faixa em solo pisca mais rápido; a tecla branca do pattern que toca pisca devagar; as teclas não piscam a cada toque no PERFORM, na página de patterns e no mixer do GLO. As páginas de efeitos são globais (todas as faixas as compartilham): em REVERB, DELAY, REVERB 2 e DELAY 2 o SELECT percorre as quatro; no PERFORM o SELECT passa para REVERB e o ALGORITHM move o slider SOUND MORPH.

### SEL, ENV, LFO, EDIT (as páginas de voz)

Todas as quatro são páginas de faixa: p-locks e chance funcionam nelas.

| Botão | Knob 1 · 2 · 3 · 4 | Também nesta página |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = nenhum) · RATE · RANDOM | FUNC + knob 4 (o botão roxo): a faixa selecionada recebe um som aleatório novo (só os 21 ajustes de som; o aleatório nunca chega à distorção máxima, e quanto mais o nível da faixa está acima do padrão, mais baixo é esse teto (1 por 1); à mão você ainda pode girar até o fim). O knob 4 sozinho só mostra um lembrete. **ALTER**: mantenha uma tecla de faixa (teclas pretas de 1 a 8) e gire o knob 4: uma pequena mudança no som dessa faixa (cerca de 6 % de cada faixa de valores; nível, pan, sends e escolhas ficam). Enquanto você mantém a tecla, o botão roxo diz ALTR em vez de RNDM. Com o sequenciador parado você ouve o som alterado, como no aleatório único; enquanto o pattern toca você o ouve no pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ movem a frequência em uma oitava. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · botão CHOKE · ATTACK · DECAY | {r:FUNC + knob 2 à direita}: a faixa entra no grupo choke; à esquerda: sai. O knob 2 sozinho só mostra uma mensagem. ALGORITHM à direita: a tela CHOKE. {r:FUNC, toque em EDIT}: DELETE AUTOMATION? (OCT+ sim, OCT- não). |
| **CHOKE** (EDIT, ALGORITHM à direita) | - | Teclas pretas de 1 a 8: azul = no grupo. Um toque de uma faixa do grupo para as outras na hora, como um hat fechado para um aberto. ALGORITHM à esquerda: volta. Salvo com o preset. |

DELETE AUTOMATION remove os p-locks e o movimento gravado da faixa selecionada no pattern que está tocando (as outras faixas, os outros patterns e as chances ficam; o undo funciona). Manter FUNC + EDIT e depois apertar ACCENT, FILL ou PLAY é a cópia da página, não um apagar.

### GLO

Toque = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM right on GLOBAL).

| Página | Knob 1 · 2 · 3 · 4 | Também nesta página |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (quanto a velocity move cada um) · RANDOM ALL | {r:FILL + knob 4}: um som aleatório novo para TODAS as 8 faixas, tão seguro quanto o aleatório de uma faixa (o nível e o pan ficam, a distorção nunca chega ao máximo). O knob 4 sozinho só mostra um lembrete. Sem desfazer. Página de faixa: os p-locks funcionam. O botão RANDOM ALL é um losango (o RANDOM único em SEL é redondo), para que os dois não sejam confundidos. **ALTER ALL**: mantenha a tecla preta 8 (faixa 8) e gire o knob 4: uma pequena mudança nos 8 sons (o botão diz ALTR, e nada toca). |
| **MIXER** | LEVEL das quatro faixas mostradas | Oito sliders altos; SELECT alterna as faixas 1 a 4 / 5 a 8 e, como diz a dica azul na tela, alterna level / pan (centro do pan = vermelho). Um toque acende o seu slider. As teclas são as de PERFORM: {r:FUNC toque}: modo MUTE, ou tirar todos os mutes; {o:FILL toque}: modo SOLO, ou apagar todos os solos; as teclas pretas de 1 a 8 põem essa faixa em mute (modo MUTE) ou em solo (modo SOLO), e uma faixa que o solo silencia fica cinza; teclas brancas de 1 a 16: próximo pattern (não no modo song). Um ponto vermelho sob um slider = abaixada pelo sidechain, roxo = entrada do sidechain. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Compressor master, ratio 4:1, uma agulha mostra a redução de ganho. Padrão: nada comprimido (0.0 dB / 0.0 dB). Guardado só por SAVE. |
| **GLOBAL** (GLO, depois de COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM para a direita: a página MEMORY. GLO de novo: a lista SETTINGS. O TEMPO é o número grande num pad elevado no meio da página. O knob 4 não é usado. SWING não está mais nesta página: está em SEQ (knob 4), um único valor para todos os patterns (a menos que o ajuste SWING seja PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM à direita) | - | Uma bateria mostra quão cheia está a memória do projeto (patterns, song, movimento, notas ARP). Roxa a partir de 90 %, FULL a 100 %: um salvamento é então recusado. ALGORITHM para a esquerda: volta para GLOBAL. GLO de novo: a lista SETTINGS. |
| **SETTINGS** | lista (SELECT move) | Linhas: clock out, notes out, canal MIDI do Tonic, output level, USB audio, luz das teclas, LED 4/4, tema de cor (GRIGIOTONIC ou NEROTONIC), screen colour, zoom knob, Tonic Engine, nome dos projetos, swing, save, autosave, limpar pattern, factory reset, performance, cores, about, bateria. As menos óbvias são explicadas logo abaixo. As mudanças são guardadas sozinhas cerca de um segundo e meio depois que você para de mexer (o sequencer precisa estar parado). |

O aleatório e o alter são explicados por inteiro, com uma folha rápida, no capítulo 4 (Aleatório e alter).

#### Ajustes GLO: os que não são óbvios

Os ajustes estão na lista GLO (SELECT move para cima e para baixo, ALGORITHM muda o valor). Os padrões estão em negrito.

| Ajuste | Opções | O que faz |
|---|---|---|
| **OUTPUT** | NORMAL / **LOUD** | LOUD (o ajuste de fábrica) deixa as saídas do FM-1 6 dB mais quentes (o fundo de escala do codec) e soma mais 6 dB de ganho antes do limiter master, que impede os picos de saturar (com LIMIT em ON). NORMAL mantém 6 dB de headroom: use se o som estiver alto demais, e fique de olho no compressor e no limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB: o computador recebe o que os fones ouvem, depois do knob MASTER. FULL: o computador sempre recebe o level completo, e o MASTER só muda as saídas do próprio FM-1 (alto-falante, fones, line out). Use FULL para gravar em level completo e mesmo assim monitorar baixo. |
| **GLOBAL ACCENT** | **+3**, de +1 a +10 | A força do acento da linha de acento TOTAL (a faixa AC no SEQ): +10 = cheio (cada faixa que toca nesse passo vai na velocity máxima), +3 = três décimos do reforço sobre um passo normal, +1 = um décimo. O acento próprio de uma faixa continua cheio. Salvo com o projeto. |
| **LED 4/4** | OFF / **ON** | ON (o ajuste de fábrica): as teclas brancas 1, 5, 9 e 13 brilham de leve para marcar os quatro tempos do compasso (não no PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (o padrão, também para projetos antigos): na página PERFORM e na página de patterns (SEQ, 2º toque) o pattern é um pad azul elevado (P1); quando você põe outro pattern em fila, o pad desliza para a esquerda e um pad roxo com o próximo pattern pisca à direita. NUMBER: o número grande do pattern e uma caixa roxa que diz PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (o ajuste de fábrica, também para projetos antigos): o knob que você gira em K3 ou K4 cresce 35 % onde está, e o knob de pan girado do GLOBAL MIXER cresce também 90 %. NO: os knobs mantêm o tamanho. A caixa de valor aparece nos dois casos. Os knobs K1 e K2 ficam sob a caixa de valor (metade de baixo), então só K3 e K4 mostram o crescimento. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE inventa o nome de um projeto salvo (ALGORITHM = outro). MANUAL: a tela do nome é um editor de letras (veja o capítulo 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (o ajuste de fábrica): um único swing para todos os patterns; girar SWING em SEQ ou em GLOBAL o define em todos os patterns. PER PATTERN: cada pattern guarda o seu próprio swing e o knob muda só o pattern que está tocando. Ao passar para GLOBAL, o swing do pattern que toca é copiado para todos; um projeto antigo com swings diferentes carrega com o swing do pattern 1 para todos. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC acinzenta e silencia os extras do FM1 TONIC (cuts da faixa, sends, sidechain) para que o som use só os ajustes que um arquivo `.mtpreset` pode levar (capítulos 2 e 8). |
| **2ND CORE** | **ON** / OFF | O chip do FM-1 tem dois cores e o Tonic divide entre eles o cálculo do som. Vale a partir da próxima vez que você ligar. Se o FM-1 travar alguma vez com dois cores, ele muda sozinho para OFF; volte a colocar ON aqui. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | A skin: GRIGIOTONIC é a cinza claro, NEROTONIC a escura (fundo preto, palavras brancas). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | A cor da luz da skin, para GRIGIOTONIC e NEROTONIC: vermelho, laranja, amarelo, verde, azul (padrão) ou violeta. Cada skin aceita cada cor. |

#### Folha rápida do tema

| BOTÕES | O QUE FAZ |
|---|---|
| {r:GLO} x5 | lista de ajustes |
| {r:SELECT} | ir para THEME |
| {r:ALGORITHM} | escolher a skin |

### SEQ e ARP

| Página | Knob 1 · 2 · 3 · 4 | Também nesta página |
|---|---|---|
| **SEQ** (1º toque) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (1 a 64) · SWING | Teclas brancas: os steps. SEQ e ARP mostram um chip TRACK grande com a faixa selecionada (a página de patterns, SEQ 2º toque, não tem); ao gravar, um ponto vermelho e REC ficam dentro. ALGORITHM: as páginas de steps (16 de cada vez; só com AUTOSCROLL desligado, com AUTOSCROLL ligado não faz nada aqui): a página (1-16, 17-32 ...) aparece grande no terceiro knob por um instante e depois o knob volta a ser FREE LEN. A página nunca fica em steps que não existem: se o loop ficar mais curto que a página em que você estava, ela volta para a última página que o comprimento tem. SELECT: a faixa (1 a 8, depois AC = o accent global). Mantenha um step + ACCENT / FILL: flags (accent = azul escuro, fill = amarelo, os dois = verde). {r:FUNC + SEQ}: modo song ligado / desligado (confirme com OCT+). {o:FILL + SEQ}: a tela SONG. **Segurar SEQ** (cerca de 0,6 s): todo som que ainda soa se apaga, o sequenciador para, a página não muda. |
| **PATTERN** (SEQ, 2º toque) | SONG ON / OFF | Teclas pretas de 1 a 8 dão mute, teclas brancas de 1 a 16 escolhem o próximo pattern (não no modo song). Uma tecla apagada = pattern vazio, luz fraca = tem notas, piscar lento = o atual, piscar rápido = o próximo (em fila). {r:FUNC toque} e {o:FILL toque} como no PERFORM. SEQ de novo: volta. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (-3 a +3; também OCT- / OCT+) | A tela SEQ, mas todas as teclas (brancas e pretas) tocam a voz selecionada como um teclado. As teclas C (fracas) tocam o tom próprio da voz na oitava 0. SELECT: a voz (1 a 8). ALGORITHM: as páginas de steps (AUTOSCROLL desligado), mostradas no terceiro knob. AUTOSCROLL é o mesmo ajuste que em SEQ. Com REC + PLAY cada tecla grava o golpe e a sua nota (patterns 1 a 16); o comprimento da nota não é gravado, uma nota gravada toca com o comprimento próprio do som. SEQ: volta. {r:FUNC + ARP}: apaga a song (DELETE SONG?). |

Aumentar um pattern copia o que já existe para a parte nova (de 8 para 16 copia os steps de 1 a 8 para 9 a 16); diminuir só encurta.

### PLAY, REC, SAVE

| Botão | O que faz |
|---|---|
| **PLAY** | Toca e para. PLAY só inicia e para. {r:FUNC + PLAY}: limpa o pattern (pergunta); mantido por 1 segundo, CLEAR PATTERN? vira CLEAR ALL PATTERNS? (depois de YES o sequenciador vai para o pattern 1). |
| **REC** | REC e depois PLAY: gravação ao vivo. Cada tecla preta de 1 a 8 escreve um trig da sua faixa no step mais próximo; cada knob de som que você gira é gravado como automação. Não no PERFORM e na página de patterns. {r:FUNC + REC}: QUANTIZED REC (padrão) / UNQUANTIZED REC (o toque mantém o timing exato, dentro do step); durante a reprodução também liga a gravação. |
| **SAVE** | Veja o capítulo 5. {r:FUNC + SAVE}: salvamento rápido. {r:FUNC + HOME}: renomear. |

### Combinações de botões

Todas as combinações de botões e teclas, agrupadas pelo botão que você mantém primeiro. A tecla preta 9 é ACCENT, a 10 é FILL, a 11 é FUNC. {r:Vermelho} = FUNC mantido, {o:laranja} = FILL mantido. A última coluna diz onde funciona. **"Todas as páginas" significa todas as páginas exceto ARP e PERFORM**: no ARP, FUNC, ACCENT e FILL são teclas de teclado, e no PERFORM FUNC e FILL são as teclas dos modos MUTE e SOLO, então as suas combinações não funcionam ali. A única exceção é FUNC + PLAY (limpar o pattern), que também funciona no ARP com a tecla preta 11 mantida. GLO + ACCENT / FILL e as combinações feitas só de botões e knobs (HOME + SELECT, ENV + um knob ...) funcionam.

**FUNC mantido (tecla preta 11)**

| Teclas | O que faz | Onde |
|---|---|---|
| {r:FUNC + tecla preta de 1 a 8} | Dá mute na faixa (de novo = tira o mute). Age quando você solta a tecla. | Todas as páginas |
| {r:FUNC + tecla branca de 1 a 16} | Troca para esse pattern (durante a reprodução: no fim do compasso). | Todas as páginas; não na tela SONG nem no modo song (a song decide) |
| {r:FUNC + ACCENT} | Copia o pattern. A tela diz PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, todas as teclas de pattern piscam (um pattern vazio mais fraco) e SEQ pisca: aperte uma tecla de pattern e a cópia vai parar ali, e esse pattern passa a ser o atual. Toque FUNC sozinho antes de escolher para ficar no modo para vários pastes. SEQ sai do modo e abre a página do sequencer; {r:FUNC + ACCENT} de novo ou qualquer outro botão também sai. | Todas as páginas |
| {r:FUNC + FILL} | Cola o pattern copiado quando você solta FILL. Pergunta PASTE PATTERN? (OCT+ = sim, OCT- = não). | Todas as páginas |
| {r:FUNC + FILL mantido + tecla branca} | Cola o pattern copiado nesse lugar na hora (sem pergunta). | Todas as páginas |
| {r:FUNC + PLAY} | Limpa o pattern (pergunta CLEAR PATTERN?). Não inicia a música. Mantido por 1 segundo, vira CLEAR ALL PATTERNS? (OCT+ = sim; depois de YES o sequenciador vai para o pattern 1). | Todas as páginas, ARP também (ali mantenha a tecla preta 11, uma tecla de piano no ARP: PLAY não inicia / para enquanto ela estiver mantida) |
| {r:FUNC + tecla preta de 1 a 8 mantida, depois ACCENT} | Copia o som dessa faixa (não os seus steps). | Todas as páginas |
| {r:FUNC + ACCENT} mantido, uma tecla preta de 1 a 8 mantida, depois uma tecla branca | Copia só essa faixa desse pattern (a tela diz, por exemplo, T3 P5 COPIED) e inicia o modo copiar-colar: as teclas brancas piscam e a tela diz PRESS PATTERN TO PASTE. Uma tecla branca então cola só essa faixa (steps, accents, fills, toques atrasados, notas, movimento e chance) nesse pattern; as outras faixas do pattern ficam. | Todas as páginas |
| {r:FUNC + tecla preta de 1 a 8 mantida, depois FILL} | Cola o som copiado nessa faixa (mute, volume e pan também; a faixa não fica em mute por isso). Sem pergunta. | Todas as páginas |
| {r:FUNC + tecla preta de 1 a 8 mantida, depois PLAY} | Limpa o pattern dessa faixa (pergunta CLEAR TRACK PATTERN?). | Todas as páginas |
| {r:FUNC + EDIT ou LFO mantido, depois ACCENT} | Copia esta página da faixa selecionada (só os seus parâmetros). | Páginas que têm parâmetros de faixa (não GLO, HOME, SEQ) |
| {r:FUNC + EDIT ou LFO mantido, depois FILL} | Cola na faixa selecionada, na mesma página. | Páginas que têm parâmetros de faixa (não GLO, HOME, SEQ) |
| {r:FUNC + EDIT ou LFO mantido, depois PLAY} | Volta esta página da faixa aos valores de quando liga. Sem pergunta; o undo desfaz. | Páginas que têm parâmetros de faixa (não GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, tocado sozinho | DELETE AUTOMATION?: remove os p-locks e o movimento gravado da faixa selecionada no pattern que está tocando (pergunta). | Todas as páginas |
| {r:FUNC + SEQ} | Modo song ligado / desligado (pergunta: OCT+ = sim). | Todas as páginas |
| {r:FUNC + SELECT (girar para a direita / esquerda)} | Muda os patterns que as teclas brancas alcançam: direita = banco 2 (patterns 17-32), esquerda = banco 1 (patterns 1-16). A barra superior diz PATTERN BANK 1 / 2, em vermelho no banco 2. Beta: um projeto salvo ainda guarda só os patterns 1-16, então os patterns 17-32 se perdem ao salvar e carregar. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG?: apaga a song inteira e sai do modo song (pergunta). | Todas as páginas |
| {r:FUNC + HOME} | Renomeia o projeto e o salva no mesmo lugar. | Todas as páginas |
| {r:FUNC + SAVE} | Salvamento rápido no lugar carregado. Sem pergunta. | Todas as páginas |
| {r:FUNC + REC} | Alterna QUANTIZED REC / UNQUANTIZED REC. Durante a reprodução também liga a gravação. | Todas as páginas |
| {r:FUNC + OCT- / OCT+} | Nada. | |
| {r:FUNC + knob 2 (gire para a direita / esquerda)} | A faixa selecionada entra / sai do grupo choke. | Só EDIT, página NOISE ENVELOPE |
| {r:FUNC + knob 4} | Um som aleatório novo para a faixa selecionada. | Só SEL (PITCH MOD) |

**FILL mantido (tecla preta 10)**

| Teclas | O que faz | Onde |
|---|---|---|
| {o:FILL + tecla preta de 1 a 8} | Coloca essa faixa em solo (outra tecla move o solo, a mesma tecla o termina). | Todas as páginas |
| {o:FILL + SEQ} | Volta à tela SONG de qualquer página (no modo song; senão NOT IN SONG MODE). | Todas as páginas |
| {o:FILL}, apertado e solto sozinho | Apaga o compasso sob o cursor (sem pergunta). | Só a tela SONG |
| {o:FILL} + uma tecla branca mantida (ou FILL primeiro, depois teclas brancas) | Esse step recebe um fill (a faixa toca 2x, 4x ou 8x sobre ele); de novo = desligado. | Páginas onde as teclas brancas são steps |
| {o:FILL} mantido | Os trigs da faixa selecionada que levam um fill piscam nas teclas brancas (os outros trigs ficam acesos). | Páginas onde as teclas brancas são steps |
| {o:FILL + knob 4} | Um som aleatório novo para TODAS as faixas. | Só GLO > VELOCITY |
| {r:FUNC + FILL} | Colar. Veja a lista de FUNC acima. | |

**ACCENT mantido (tecla preta 9)**

| Teclas | O que faz | Onde |
|---|---|---|
| Tecla branca mantida + ACCENT (ou ACCENT primeiro, depois teclas brancas) | Esse step recebe um accent (forte); de novo = desligado. | Páginas onde as teclas brancas são steps |
| ACCENT mantido | Os trigs da faixa selecionada que levam um accent piscam nas teclas brancas (os outros trigs ficam acesos). | Páginas onde as teclas brancas são steps |
| {r:FUNC + ACCENT} | Copiar. Veja a lista de FUNC acima. | |

**GLO mantido**

| Teclas | O que faz | Onde |
|---|---|---|
| GLO + ACCENT | Undo. | Todas as páginas, ARP também |
| GLO + FILL | Redo. | Todas as páginas, ARP também |

**HOME mantido**

| Teclas | O que faz | Onde |
|---|---|---|
| HOME + SELECT | O tempo. | Todas as páginas |
| HOME mantido sozinho (meio segundo) | A página DELAY. | Todas as páginas |
| HOME + tecla branca | Nada. | |

**FX mantido**

| Teclas | O que faz | Onde |
|---|---|---|
| FX mantido sozinho (meio segundo) | A página REVERB. | Todas as páginas |

**ENV mantido**

| Teclas | O que faz | Onde |
|---|---|---|
| ENV + um knob | Esse knob volta ao valor de quando liga. | Páginas com knobs |
| ENV + tecla branca | O accent desse step liga / desliga. | Páginas onde as teclas brancas são steps |
| ENV + tecla preta de 1 a 8 | Toca essa faixa forte. Gravando: o step recebe um accent. | Todas as páginas |

**SAVE mantido**

| Teclas | O que faz | Onde |
|---|---|---|
| SAVE + um knob | O movimento gravado desse knob é esquecido. | Páginas com knobs |
| Tecla branca mantida + SAVE + o mesmo knob | Remove o p-lock desse knob nesse step. | Páginas de som |

**Uma tecla branca mantida (um step)**

| Teclas | O que faz | Onde |
|---|---|---|
| Tecla branca mantida + knob de 1 a 4 | **P-lock**: esse step recebe o seu próprio valor do knob (3 knobs com lock por faixa e pattern). | Páginas de som: MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| Tecla branca mantida + SELECT | A chance desse step: de 5 a 100 %, depois 1:2, 2:2, 1:3 ... 8:8. | Todas as páginas, menos PERFORM, o mixer GLO, HOME, SONG, COMP e as listas |
| Tecla branca mantida + ACCENT / FILL | Flag de accent / fill. | Veja ACCENT e FILL acima |

**Uma tecla preta mantida (tecla de faixa de 1 a 8)**

| Teclas | O que faz | Onde |
|---|---|---|
| Tecla preta de 1 a 8 mantida + knob 4 | **ALTER**: uma pequena mudança no som dessa faixa (o botão diz ALTR em vez de RNDM; com o sequenciador parado você a ouve). | Só SEL (PITCH MOD) |
| Tecla preta 8 mantida + knob 4 | **ALTER ALL**: uma pequena mudança nos 8 sons (silenciosa). | Só GLO > VELOCITY |

**Transporte e outros**

| Teclas | O que faz | Onde |
|---|---|---|
| REC + PLAY, depois teclas e knobs | Gravação ao vivo: as teclas pretas de 1 a 8 escrevem trigs, os knobs escrevem automação. | Não no PERFORM e na página de patterns |
| SEQ, segurado (0,6 s) | Todo som que ainda soa se apaga aos poucos, o sequenciador para (SOUNDS STOPPED). A página não muda. | Todas as páginas |
| ACCENT + ALGORITHM (girar) | O slider do morph de som A / B, em passos finos (1 valor por clique, mais rápido quando você gira depressa). No PERFORM o ALGORITHM sozinho o move em passos grandes (4 valores por clique, até 12 quando você gira depressa), e o som desliza entre eles; na página de patterns é o SELECT sozinho. | Todas as páginas |
| OCT- / OCT+ | O tom da faixa selecionada uma oitava abaixo / acima. Em uma pergunta: NO / YES. No ARP: a oitava do teclado. Na tela SONG: OCT- apaga a linha, OCT+ adiciona uma linha. | Todas as páginas |
| Um botão mantido sozinho (cerca de um segundo) | Um cartão diz o que o botão faz nesta página, combinações incluídas. | Todos os botões exceto FX e HOME |

## 4. Tocar

- **Steps.** Selecione uma faixa, aperte uma tecla branca para colocar um step, aperte de novo para tirar. **Accent** (forte) e **fill** (a faixa toca quatro vezes sobre esse step): mantenha a tecla branca e aperte ACCENT e / ou FILL (de novo = flag desligada), ou mantenha ACCENT / FILL primeiro e aperte as teclas brancas.
- **Patterns.** {r:FUNC + tecla branca} troca de pattern. {r:FUNC + ACCENT} copia, {r:FUNC + FILL} cola (mantenha FILL e aperte uma tecla branca para colar nesse lugar), {r:FUNC + PLAY} limpa. Colar o pattern pergunta **PASTE PATTERN?** (OCT+ = sim, OCT- = não) e limpar pergunta CLEAR PATTERN?. Com uma tecla preta de 1 a 8 também mantida, copiam, colam e limpam só essa faixa; colar o som de uma faixa ou uma página, colar com FILL e uma tecla branca, e o modo copiar-colar colam na hora, sem pergunta.
- **Copiar-colar na hora.** Depois de {r:FUNC + ACCENT} a tela inteira diz **PRESS PATTERN TO PASTE** e **PRESS SEQ TO EXIT** em letras azuis grandes. Todas as teclas de pattern piscam (um pattern com notas pisca forte, um pattern EMPTY pisca mais fraco, o copiado fica aceso) e o botão **SEQ** também pisca. Aperte uma tecla de pattern e a cópia vai parar ali, esse pattern passa a ser o atual, e o modo termina. Para colar em vários lugares, **toque FUNC sozinho** antes de escolher: o modo continua e o pattern atual não muda. Para sair do modo aperte **SEQ**: ele abre a **página do sequencer**, não a página de patterns (o próximo toque em SEQ volta ao normal). Qualquer outro botão também sai, e {r:FUNC + ACCENT} de novo também (a tela diz COPY MODE OFF). Mantenha {r:FUNC + ACCENT} e aperte uma tecla branca = esse pattern é a cópia. Não disponível no PERFORM e na página de patterns, onde FUNC é o modo MUTE.
- **Morph de som A / B.** Um slider mistura todas as faixas entre o seu som A e o seu som B (ALGORITHM no PERFORM, SELECT na página de patterns, ACCENT + ALGORITHM nas outras); cada faixa pode ser travada em A ou em B na página NOISE FILTER, knob 4. Veja *Morph de som A / B e lock*.
- **Parar os sons.** Segure SEQ por cerca de meio segundo (toque longo) e todo som que ainda soa se apaga de uma vez e o sequenciador para (SOUNDS STOPPED). A página não muda, e um toque curto em SEQ muda a página como antes. Isso poupa você de um som longo e alto. Por isso SEQ não tem mais cartão de ajuda.
- **Alter.** Uma pequena mudança num som: em SEL mantenha uma tecla de faixa (teclas pretas de 1 a 8) e gire o knob 4, ou em GLO > VELOCITY mantenha a tecla preta 8 e gire o knob 4 para alterar as oito faixas.
- **Mute e solo.** {r:FUNC + tecla preta de 1 a 8} dá mute (de novo = tira o mute). {o:FILL + tecla preta de 1 a 8} coloca essa faixa em solo (outra tecla move o solo, a mesma tecla o termina). Os solos não são salvos e acabam quando um preset é carregado. Não no ARP.
- **P-locks e chance.** Mantenha uma tecla branca e gire um knob em uma página de voz: esse step recebe o seu próprio valor, todos os outros steps mantêm o som. Durante a reprodução, você o ouve na próxima vez que o step passar. Para remover um: mantenha o step, mantenha SAVE, gire o mesmo knob. Uma faixa guarda 3 knobs com lock por pattern (a tela diz 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL quando não sobra espaço). Mantenha um step e gire SELECT: a sua chance, descendo de 100 % em passos de 5 %, depois 1:2, 2:2, 1:3 ... 8:8. Enquanto você gira, a chance ocupa a tela inteira (TRIG % e o step), grande, para ler de relance.
- **Chains.** Um pattern pode ter uma flag para passar ao seguinte quando termina (depois do pattern 8 vem o 1). Uma flag só vale em um pattern com notas. Um preset com chains carrega tocando por elas (SONG ON); o knob 1 da página de patterns do SEQ desliga isso e o pattern fica em loop.
- **Modo song.** {r:FUNC + SEQ}, confirme com OCT+ (OCT- = volta). Sem song ainda, abre a tela PATTERNS: as teclas brancas de 1 a 16 adicionam patterns, OCT- (ou FUNC + uma tecla branca) tira o último, OCT+ é OK. PLAY toca um compasso por pattern, em loop. O mesmo gesto sai do modo song. Na **tela SONG** (uma linha por compasso) o knob 1 = o compasso, o knob 2 = o seu pattern, o knob 3 = repetições (x1 a x16, depois LOOP = até você parar); girar ALGORITHM move o compasso como o knob 1; as teclas brancas escrevem um pattern no compasso sob o cursor e avançam (acesa = o pattern tem notas, apagada = vazio, a do compasso sob o cursor pisca); OCT+ adiciona uma linha depois do cursor; OCT- ou FILL (apertado e solto) apaga a linha na hora (o último compasso apagado = a song é apagada e o modo song termina). {r:FUNC + ARP} apaga a song inteira.

### Os patterns

Um **pattern** é um loop do sequenciador: até 64 steps para cada uma das 8 faixas, com seus accents, fills, p-locks e movimentos de knobs gravados. O banco 1 guarda os patterns 1 a 16; o banco 2 guarda os patterns 17 a 32 (beta: um projeto salvo ainda guarda só os patterns 1 a 16).

**As teclas de pattern.** Segure FUNC e as teclas brancas 1 a 16 viram os patterns 1 a 16 (17 a 32 no banco 2). {r:FUNC + SELECT} girado para a direita ou para a esquerda troca o banco; a barra superior diz PATTERN BANK 1 / 2, em vermelho no banco 2. Na página de patterns (SEQ, 2º aperto) as teclas mostram os patterns: uma tecla apagada está vazia, uma luz fraca tem notas, uma piscada lenta é o pattern que toca agora, uma piscada rápida é o próximo, esperando o fim do compasso.

**Trocar de pattern.** Enquanto a música toca, o novo pattern começa no fim do compasso, então a música nunca corta. Em PERFORM e na página de patterns as teclas brancas escolhem o próximo pattern sem FUNC. No modo song quem decide é a song e essas teclas não fazem nada.

**Copiar, colar, apagar.** {r:FUNC + ACCENT} copia o pattern em que você está, {r:FUNC + FILL} cola a cópia nele (pergunta antes), {r:FUNC + PLAY} apaga (pergunta antes); mantenha {r:FUNC + PLAY} por 1 segundo e ele pergunta CLEAR ALL PATTERNS? (depois de YES o sequenciador vai para o pattern 1). Com uma tecla preta de 1 a 8 segurada junto, os mesmos três gestos valem só para essa faixa.

**Copiar uma faixa de um pattern.** Mantenha {r:FUNC + ACCENT}, mantenha uma tecla de faixa (teclas pretas de 1 a 8) e aperte uma tecla branca (um pattern): essa faixa desse pattern é copiada (a tela diz, por exemplo, T3 P5 COPIED) e o modo copiar-colar começa como para um pattern inteiro. Uma tecla branca então cola só essa faixa (steps, accents, fills, toques atrasados, notas, movimento e chance) nesse pattern; as outras faixas do pattern ficam.

**Copiar e colar na hora.** {r:FUNC + ACCENT} também inicia o modo copiar-colar: todas as teclas de pattern piscam e a tela diz PRESS PATTERN TO PASTE. Aperte uma tecla de pattern e a cópia fica ali na hora, sem pergunta. Para colar em vários patterns, toque em FUNC sozinho antes de escolher; SEQ sai do modo. Funciona enquanto a song toca.

**Nem em todas as páginas.** Em ARP, FUNC, ACCENT e FILL são teclas de teclado, e no PERFORM FUNC e FILL são as teclas MUTE e SOLO, então essas combinações não funcionam lá.

#### Folha rápida dos patterns

| BOTÕES | O QUE FAZ |
|---|---|
| {r:FUNC + tecla branca} | troca de pattern |
| {r:FUNC + SELECT} (girar) | banco 1 / 2 |
| {r:FUNC + ACCENT} | copiar |
| {r:FUNC + FILL} | colar (OCT+ = sim) |
| {r:FUNC + FILL} + tecla branca | cola ali na hora |
| {r:FUNC + ACCENT}, tocar FUNC, teclas de pattern | colar em vários (SEQ = sair) |
| {r:FUNC + ACCENT} segurado + tecla branca | esse pattern é a cópia |
| {r:FUNC + PLAY} | apagar (OCT+ = sim) |
| {r:FUNC + PLAY} segurado 1 s | apagar TODOS os patterns (OCT+ = sim) |
| {r:FUNC + ACCENT} segurado + tecla preta 1-8 segurada + tecla branca | copia essa faixa desse pattern (depois as teclas brancas a colam) |
| {r:FUNC + tecla preta 1-8} segurada + ACCENT / FILL / PLAY | essa faixa: copia o som / cola / apaga o pattern |
| Tecla branca (PERFORM, página de patterns) | próximo pattern |

### Copiar e colar tudo

Um só gesto faz tudo: {r:FUNC + ACCENT} copia, {r:FUNC + FILL} cola, {r:FUNC + PLAY} apaga. O que o gesto atinge depende do que você segura além disso: nada = o pattern inteiro; uma tecla de faixa (teclas pretas 1 a 8) = essa faixa; EDIT ou LFO = uma página do som de uma faixa.

**O pattern inteiro.** {r:FUNC + ACCENT} copia o pattern em que você está. {r:FUNC + FILL} cola no pattern em que você está (pergunta PASTE PATTERN?, OCT+ = sim). Para colar em outro na hora, segure {r:FUNC + FILL} e aperte uma tecla branca (sem pergunta). {r:FUNC + PLAY} apaga o pattern (pergunta); segurado por 1 segundo, pergunta CLEAR ALL PATTERNS?.

**Um pattern como cópia, e várias colagens.** Segure {r:FUNC + ACCENT} e aperte uma tecla branca: esse pattern é a cópia. Depois de copiar, a tela diz PRESS PATTERN TO PASTE: todas as teclas de pattern piscam, aperte uma e a cópia cai ali. Toque FUNC sozinho para ficar no modo e colar várias vezes; SEQ (abre a página do sequenciador) ou qualquer outro botão sai dele. Funciona enquanto a música toca e enquanto a song toca.

**Os steps de uma faixa num pattern.** Segure {r:FUNC + ACCENT}, segure uma tecla de faixa e aperte uma tecla branca: essa faixa desse pattern é copiada (a tela diz, por exemplo, T3 P5 COPIED) com steps, acentos, fills, deslocamentos, notas, motion e chance. No modo copiar-colar, uma tecla branca cola só essa faixa nesse pattern; as outras faixas ficam. {r:FUNC + tecla de faixa segurada, depois PLAY} apaga os steps dessa faixa no pattern atual (pergunta CLEAR TRACK PATTERN?).

**O som de uma faixa.** {r:FUNC + tecla de faixa segurada, depois ACCENT} copia o som (todas as páginas, não os steps). Escolha a outra faixa e {r:FUNC + a tecla dela segurada, depois FILL} cola o som, com mute, volume e pan, sem pergunta (a faixa não fica muda por isso).

**Uma página de um som.** Numa página de som, segure EDIT ou LFO e aperte {r:FUNC + ACCENT} (copiar), {r:FUNC + FILL} (colar na faixa selecionada, mesma página) ou {r:FUNC + PLAY} (volta aos valores de ligar, sem pergunta). Só em páginas com valores de faixa (não GLO, HOME, SEQ).

**Nem em todo lugar, e desfazer.** No ARP, FUNC, ACCENT e FILL são teclas do teclado, e no PERFORM e na página de patterns FUNC e FILL são as teclas MUTE e SOLO: ali essas combinações não funcionam. GLO + ACCENT desfaz e GLO + FILL refaz, em qualquer página: uma colagem ou um apagar sem querer pode ser desfeito.

#### Folha rápida de copiar e colar

| BOTÕES | O QUE FAZ |
|---|---|
| {r:FUNC + ACCENT} | copiar o pattern |
| {r:FUNC + FILL} | colar (PASTE PATTERN?, OCT+ = sim) |
| {r:FUNC + FILL} segurado + tecla branca | colar nesse pattern na hora |
| {r:FUNC + ACCENT}, tocar FUNC, teclas de pattern | colar em vários lugares (SEQ = sair) |
| {r:FUNC + ACCENT} segurado + tecla branca | esse pattern é a cópia |
| {r:FUNC + PLAY} | apagar o pattern (OCT+ = sim) |
| {r:FUNC + PLAY} segurado 1 s | apagar TODOS os patterns (OCT+ = sim) |
| {r:FUNC + ACCENT} segurado + tecla de faixa segurada + tecla branca | copiar essa faixa desse pattern (depois as teclas brancas a colam) |
| {r:FUNC + tecla de faixa} segurada, depois PLAY | apagar os steps dessa faixa |
| {r:FUNC + tecla de faixa} segurada, depois ACCENT | copiar o som dessa faixa |
| {r:FUNC + outra tecla de faixa} segurada, depois FILL | colar o som nessa faixa |
| {r:FUNC + EDIT ou LFO} segurado, depois ACCENT / FILL / PLAY | copiar / colar / zerar esta página do som da faixa |
| {r:FUNC + EDIT} tocado | DELETE AUTOMATION? (o motion da faixa) |
| GLO + ACCENT / GLO + FILL | desfazer / refazer |

### Aleatório e alter

Duas maneiras de achar sons novos. O aleatório (RANDOM) dá a uma faixa um som inteiramente novo; o ALTER só move um som um pouco (cerca de 6 % de cada faixa de valores).

**Aleatório, uma faixa.** No SEL (a página PITCH MOD) aperte {r:FUNC + knob 4} (o botão roxo, RNDM): a faixa selecionada recebe um novo som aleatório. Só mudam os 21 ajustes do som: nível, pan e sends ficam, e o aleatório nunca chega à distorção máxima (quanto mais o nível da faixa está acima do padrão, mais baixo fica esse teto). Com o sequenciador parado você ouve o som novo. O knob 4 sozinho só mostra um lembrete.

**Aleatório, as 8 faixas.** No GLO > VELOCITY aperte {o:FILL + knob 4} (o botão RANDOM ALL, um losango; o RANDOM simples do SEL é redondo): as 8 faixas recebem um som novo, com a mesma segurança (nível e pan ficam, distorção nunca no máximo). O knob 4 sozinho só mostra um lembrete.

**Alter, uma faixa.** No SEL segure uma tecla de faixa (teclas pretas 1 a 8) e gire o knob 4: uma pequena mudança no som dessa faixa (cerca de 6 % de cada faixa de valores; nível, pan, sends e escolhas ficam). Enquanto você segura a tecla, o botão roxo diz ALTR em vez de RNDM. Com o sequenciador parado você ouve o som alterado; enquanto o pattern toca, você o ouve no pattern.

**Alter, as 8 faixas.** No GLO > VELOCITY segure a tecla preta 8 (faixa 8) e gire o knob 4: uma pequena mudança nos 8 sons (o botão diz ALTR, e nada toca).

**Qual usar.** Use o aleatório para achar algo novo e o alter para lapidar um som de que você já gosta.

#### Folha rápida do aleatório e do alter

| BOTÕES | O QUE FAZ |
|---|---|
| {r:SEL}, depois {r:FUNC + knob 4} | som aleatório, esta faixa |
| {r:GLO}, depois {o:FILL + knob 4} | som aleatório, as 8 faixas |
| SEL, tecla de faixa mantida (preta 1-8) + knob 4 | ALTER: uma pequena mudança, essa faixa |
| GLO, tecla preta 8 mantida + knob 4 | ALTER: uma pequena mudança, as 8 faixas |
| knob 4 sozinho | só um lembrete |
### Morph de som A / B e lock

Cada faixa guarda **dois sons, A e B**, e um slider faz o morph das oito faixas entre eles: na ponta esquerda você ouve A, na ponta direita você ouve B, e no meio uma mistura suave.

**O slider.** Na página PERFORM gire o knob ALGORITHM; na página de patterns (SEQ, 2º aperto) gire o knob SELECT. Em todas as outras páginas mantenha ACCENT e gire ALGORITHM. A página PERFORM também o mostra como o slider SOUND MORPH sob o número do pattern. Nas outras páginas a linha de cima mostra o slider e a bateria; mantenha FUNC para ver o pattern, o banco e a faixa.

**A barra A / B.** No cabeçalho o slider é uma barra grossa que sempre parte do meio: o preenchimento azul vai do meio para a esquerda (mais A) ou para a direita (mais B), um marcador mostra onde ela termina, e um A e um B grandes ficam nos dois lados (o lado que soa é a letra clara). Enquanto o sequenciador toca, a barra pulsa com o tempo. Ela segue a rapidez com que você gira: girado devagar ele anda 1 valor por clique (controle fino), girado depressa ele acelera, e você cruza a barra inteira em poucos cliques.

**Faça o seu som B.** Ponha o slider na ponta direita e edite. Se o slider está num dos dois sons, você muda esse som. Em qualquer outro lugar, o mais antigo dos dois sons vai para onde está o slider, e os outros knobs da faixa mantêm o que você ouve, então nada salta. LEVEL, PAN e os SENDS não fazem morph, e um ajuste que você escolhe (uma forma de onda, por exemplo) muda na metade.

**A / B IDENTICAL, ALTER B?** Se você mover o slider enquanto o som B ainda é igual ao som A em todas as faixas, o FM-1 pergunta **ALTER B?** (a tela diz A / B IDENTICAL), para que B não seja uma cópia de A por engano. OCT+ = sim: o som B das oito faixas recebe uma pequena variação (do mesmo tamanho que ALTER: cerca de 6 % de cada faixa de valores; level, pan, sends e as escolhas ficam como estão), o som A e o slider ficam onde estão, então você pode fazer o morph na hora. OCT- (ou HOME) = não: o slider se move mesmo assim. A pergunta vem toda vez que você move o slider enquanto A e B são iguais, mas depois que ela veio, espera 15 segundos antes de poder vir de novo, qualquer que seja a sua resposta. Se mesmo um único ajuste de uma única faixa em B for diferente de A, a pergunta não vem. O MIDI CC 115 nunca pergunta.

**Trave uma faixa.** Na página NOISE FILTER (botão LFO) o knob 4 é o lock da faixa selecionada: gire para a direita para OPEN, depois A, depois B (gire para a esquerda para voltar; ENV mantido + girar = OPEN). Uma faixa travada ignora o slider e toca o seu próprio A ou o seu próprio B, e o que você edita vai só para esse som. As outras faixas continuam seguindo o slider. O lock é salvo com cada pattern, então trocar de pattern traz de uma vez os locks do novo pattern. Apagar um pattern apaga os seus locks.

**Salvar.** Os dois sons são salvos com o projeto, o autosave, os backups e todo preset SAVE AS. Os locks não fazem parte de um preset SAVE AS. Projetos e presets antigos carregam como eram.

### Gravação e modo sequenciador

Há duas maneiras de pôr notas num pattern: a **entrada por steps** (você coloca os steps um a um, com a música parada ou tocando) e a **gravação ao vivo** (você toca as teclas e gira os knobs enquanto o pattern roda). Esta parte é o sequenciador de steps. A gravação ao vivo vem logo abaixo.

#### O sequenciador de steps

O sequenciador tem 16 patterns por projeto, mais um segundo banco de 16 (patterns 17 a 32, um beta: {r:FUNC + SELECT} troca o banco, a barra superior diz PATTERN BANK 1 / 2; um projeto salvo ainda guarda só os patterns 1-16). Cada pattern tem 8 faixas, e cada faixa tem até 64 steps. As teclas brancas de 1 a 16 são os 16 steps da página que você vê; as teclas pretas de 1 a 8 são as faixas.

| Você quer | Você faz |
|---|---|
| Escolher uma faixa | Tecla preta de 1 a 8 (ela também toca a faixa). Na página SEQ o SELECT também escolhe a faixa (1 a 8, depois AC = o accent global). Na página ARP o SELECT escolhe a voz. |
| Pôr um step ou tirá-lo | Tecla branca. |
| Deixar um step forte (**accent**) | Mantenha a tecla branca e aperte ACCENT (de novo = desligado). Ou mantenha ACCENT primeiro, depois aperte teclas brancas. Accent = azul escuro. |
| Fazer de um step um **fill** | Mantenha a tecla branca e aperte FILL (de novo = desligado). Ou mantenha FILL primeiro, depois aperte teclas brancas. Fill = amarelo, accent e fill juntos = verde (vermelho no Grigiotonic). Um step com fill toca várias vezes dentro do seu step; GLO > FILL RATE define quantas (2x, 4x ou 8x; quatro vezes se você não mudar). |
| Dar a um step uma **chance** | Mantenha a tecla branca e gire SELECT: de 100 % para baixo em passos de 5 %, depois 1:2, 2:2, 1:3 ... 8:8. |
| Dar a um step o seu próprio valor de som (**p-lock**) | Mantenha a tecla branca e gire um knob numa página de som. Veja Gravação ao vivo abaixo para a explicação completa. |
| Mudar o comprimento do pattern | Página SEQ, knob 1 = FIXED LEN (8, 16, 32 ou 64 steps), knob 3 = FREE LEN (qualquer comprimento de 1 a 64). |
| Ver os outros steps | ALGORITHM vira as páginas de steps (1-16, 17-32 ...). A página aparece grande no terceiro knob por um instante. Com AUTOSCROLL ligado, a página segue o step que toca (ALGORITHM não faz nada então). Uma página que o pattern não tem nunca é mostrada. |
| Fazer o groove balançar | Página SEQ, knob 4 = SWING (0 = reto, 100 = um shuffle pesado). O swing é global por padrão: um valor para todos os patterns (ponha o ajuste GLO SWING em PER PATTERN para dar a cada pattern o seu próprio). GLOBAL > SWING é o mesmo controle. |
| Mudar o comprimento do step | GLO > QUANTIZATION: a grade do pattern, de 1/8 a 1/32. Uma grade mais fina significa steps mais curtos. |
| Trocar de pattern | {r:FUNC + tecla branca de 1 a 16}: ele troca no fim do compasso durante a reprodução. |
| Copiar, colar, apagar | {r:FUNC + ACCENT} copia, {r:FUNC + FILL} cola, {r:FUNC + PLAY} apaga. Com uma tecla preta também mantida, só essa faixa. Veja o capítulo 4, Os patterns. |
| Tocar uma faixa como um teclado | A página ARP: todas as teclas tocam a voz selecionada. Com REC + PLAY as teclas gravam o golpe e a sua nota (veja Gravação ao vivo). |

Sobre as teclas acesas: as teclas brancas mostram os steps da faixa selecionada e o step que toca pisca; as luzes são explicadas no fim do capítulo 4.

#### Gravação ao vivo

A gravação ao vivo escreve o que você toca enquanto o pattern roda: os trigs das teclas pretas e os movimentos dos knobs.

1. Aperte **REC**. A tela diz RECORD ON: KEYS + KNOBS (REC de novo: RECORD OFF).
2. Aperte **PLAY**. Nada é escrito enquanto o sequenciador está parado. {r:FUNC + REC} durante a reprodução liga a gravação na hora.
3. Toque. Cada tecla preta de 1 a 8 escreve um trig da sua faixa, e cada knob de som que você gira é gravado como automação, no pattern que está tocando. Funciona em todas as páginas, exceto PERFORM e a página de patterns, onde as teclas pretas são botões de mute.

A gravação só acrescenta: um trig que você toca é colocado, mas nenhum trig existente é tirado. Para remover steps, aperte as suas teclas brancas; {r:FUNC + PLAY} apaga o pattern.

**Quantizada e não quantizada.** {r:FUNC + REC} alterna entre as duas (a tela diz QUANTIZED REC ou UNQUANTIZED REC).

| | QUANTIZED REC (padrão) | UNQUANTIZED REC |
|---|---|---|
| Onde vai o trig | No step mais próximo: se você toca a menos de meio step antes do seguinte, ele vai para o step seguinte. O comprimento do step é GLO > QUANTIZATION. | No step que está tocando quando você toca. |
| Timing | Exatamente no step. | O step fica na grade, mas lembra quanto dentro do step você tocou atrasado, e o toca com esse atraso. Um toque com menos de cerca de 1,5 % de um step de atraso fica na grade. Até 96 desses toques são lembrados. |
| Luz REC | Fixa com o sequenciador parado, piscando com a batida durante a reprodução. | Duas piscadas rápidas e uma lenta, sem parar. |

**Accents.** Mantenha ENV e toque uma tecla preta: esse step é gravado com um accent. (A tecla também toca forte.)

**A página ARP.** Todas as teclas tocam a voz selecionada num tom (as teclas C são o tom próprio da voz), e o som toca com o seu próprio comprimento. Com REC + PLAY a tecla grava o trig e a sua nota (NOTE +3 aparece na tela), mas não o comprimento: o step toca com o comprimento próprio do som. As notas são guardadas para os patterns 1 a 16, uma nota por faixa por step.

**Automação: gravar um knob.** Gire um knob de som de uma página de voz enquanto grava e toca:

- Os steps em que você o gira recebem o seu valor. Uma pausa de até 4 steps entre dois steps escritos é preenchida com uma linha reta, então um sweep lento não tem buracos. Os steps que você não tocou mantêm o que tinham.
- Enquanto você gira, você ouve o knob. Na volta seguinte você ouve os valores gravados; o knob se move entre os steps de forma suave.
- Se você gira o knob durante a reprodução mas sem gravar, o seu valor vence por uma passada e a gravação continua.
- **Limite: 3 knobs por faixa em cada pattern.** A tela diz 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK quando você gira um quarto. MOTION FULL significa que o projeto inteiro não tem mais espaço. A chance de um step não conta nos 3.

**Automação ou p-lock?** São a mesma coisa guardada no mesmo lugar e dividem os mesmos 3 knobs por faixa e por pattern. Um **p-lock** é um step: mantenha uma tecla branca e gire um knob (tocando ou parado), e só esse step recebe o valor. A **automação** é um movimento gravado ao longo de muitos steps.

| Você quer | Você faz |
|---|---|
| Gravação ligada, depois tocar | REC, depois PLAY |
| Gravação ligada durante a reprodução | {r:FUNC + REC} |
| Quantizada / não quantizada | {r:FUNC + REC} de novo |
| Gravar um trig | Tecla preta de 1 a 8 (ARP: qualquer tecla, com a sua nota) |
| Gravar um accent | Mantenha ENV, tecla preta |
| Gravar um knob | Gire um knob de som |
| P-lock de um step | Mantenha a tecla branca, gire um knob |
| Esquecer os movimentos gravados e os locks de um knob neste pattern | SAVE mantido, gire esse knob |
| Remover o lock de um knob de um step | Mantenha o step, mantenha SAVE, gire o mesmo knob |
| Apagar os p-locks e os movimentos gravados da faixa selecionada no pattern que toca | {r:FUNC + EDIT}, tocado sozinho (pergunta) |
| Pôr a chance de um step | Mantenha a tecla branca, gire SELECT |

### Modo song

O modo song toca os seus patterns numa ordem escolhida, um compasso depois do outro. Uma song é uma lista de **compassos**: cada compasso diz qual pattern toca e quantas vezes (x1 a x16, ou LOOP). Uma song tem até 192 compassos e é salva com o projeto (usa a memória do projeto, veja GLO > MEMORY).

#### Entrar e sair do modo song

| Você quer | Você faz |
|---|---|
| Entrar no modo song | **Pare** a música primeiro (senão a tela diz STOP FIRST). {r:FUNC + SEQ}, depois **OCT+** para confirmar (OCT- ou HOME cancela). |
| ... quando a song já tem compassos | A tela SONG abre e a song começa a tocar do compasso 1. |
| ... quando ainda não há song | A **tela PATTERNS** abre: as teclas brancas de 1 a 16 adicionam patterns à song, um depois do outro (o mesmo pattern quantas vezes você quiser). OCT- tira o último (sem nenhum: cancela). **OCT+** cria a song: um compasso por pattern, e você está na tela SONG. Depois PLAY. |
| Sair do modo song | {r:FUNC + SEQ} de novo, **OCT+** para confirmar (EXIT SONG MODE?). A música para e você volta aos patterns. |
| Apagar a song inteira | {r:FUNC + ARP}, OCT+ = sim (DELETE SONG?). O modo song termina. Sem song a tela diz NO SONG YET. |

#### A tela SONG: edite a song

A tela SONG mostra cinco compassos por vez, uma linha por compasso: o número do compasso, o pattern (P1, P2 ...) e a repetição (x2 ... ou LOOP). A linha depois do último compasso diz END. Ela tem uma página de knobs:

| Knob | O que faz |
|---|---|
| **1 BAR** | Move o cursor para um compasso. |
| **2 PATTERN** | O pattern do compasso sob o cursor (um compasso em END vira um compasso novo). |
| **3 REPEAT** | Quantas vezes o compasso toca: x1 a x16, depois **LOOP**: o compasso toca de novo e de novo até você parar, e a song nunca passa ao compasso seguinte. |
| **ALGORITHM** (girar) | Move o cursor para um compasso, como o knob 1 (ele para no compasso 1 e em END, não dá a volta). |

| Você quer | Você faz |
|---|---|
| Escrever um pattern no compasso | Tecla branca de 1 a 16 = pattern 1 a 16 em todas as faixas do compasso sob o cursor, e o cursor passa ao compasso seguinte. Na linha END ela adiciona um compasso. Assim você pode escrever uma song inteira apertando teclas brancas. |
| Apagar um compasso | Aperte **OCT-**, ou aperte **FILL** e solte: o compasso sob o cursor é apagado na hora (sem pergunta). O último compasso apagado = a song é apagada e o modo song termina. |
| Adicionar um compasso | **OCT+**: uma linha nova logo depois do cursor, com os mesmos patterns da linha anterior (uma linha LOOP é copiada como uma linha normal), e o cursor vai para ela. Na linha END ela adiciona uma linha no fim. Uma song cheia (192 compassos) diz SONG FULL. Nesta tela OCT- / OCT+ não mudam a oitava. |
| Ver quais patterns estão preenchidos | As 16 teclas brancas mostram os patterns: **acesa** = o pattern tem notas, **apagada** = vazio, e o pattern do compasso sob o cursor **pisca**. |
| Ouvir um pattern | As teclas pretas de 1 a 8 tocam a sua faixa (e gravam com REC + PLAY, como no HOME). Elas não editam a song. |
| Voltar à tela SONG a partir de outra página | {o:FILL + SEQ}. (Fora do modo song: NOT IN SONG MODE.) |
| Trocar de pattern enquanto a song toca | Não dá: no modo song quem decide é a song ({r:FUNC + tecla branca} não faz nada, e as teclas brancas no PERFORM, na página de patterns e no mixer GLO também não). Edite o compasso. |

#### Tocar a song

- **PLAY** começa pelo compasso sob o cursor (pelo compasso 1 se o cursor está em END). Um compasso com repetição toca essas vezes. Depois do último compasso a song recomeça do compasso 1. Durante a reprodução a barra superior mostra o número do compasso.
- **SONG ON / OFF.** Na página de patterns (SEQ, 2º aperto) o knob 1 é SONG ON / OFF. OFF pausa o avanço: o compasso que toca fica em loop. ON: a song avança.
- **PERFORM no modo song** (HOME, 2º aperto): o número grande é o pattern que toca agora, e uma caixa roxa que pisca diz **PATTERN n**: o pattern que a song toca no fim deste compasso (o compasso seguinte; o mesmo compasso de novo com uma repetição, LOOP ou SONG OFF; o compasso 1 depois do último compasso). A caixa só aparece quando esse pattern é diferente do que toca, e não com a música parada nem gravando. As teclas brancas não fazem nada ali.
- Os patterns dentro dos compassos tocam como são: páginas de steps, comprimentos, p-locks e automação de cada pattern são ouvidos. Copiar e colar patterns funciona enquanto a song toca (veja Copiar e colar na hora).
- A tela SONG não mostra caixa de valor: a célula que você gira só fica destacada.

#### Folha rápida do modo song

| O QUÊ | BOTÕES |
|---|---|
| **MODO SONG: ENTRAR** | {r:FUNC + SEQ} (depois OCT+ = sim) |
| **MODO SONG: SAIR** | {r:FUNC + SEQ} de novo (depois OCT+ = sim) |
| **MODO SONG: EDITAR** | {o:FILL + SEQ} |
| **NA EDIÇÃO SONG: ADICIONAR UMA LINHA** | **OCT+** |
| **NA EDIÇÃO SONG: APAGAR UMA LINHA** | **OCT-** |
| **MODO SONG: APAGAR A SONG** | {r:FUNC + ARP} (depois OCT+ = sim) |

## 5. Presets e salvamento

**Os presets funcionam nos dois sentidos.** O FM-1 carrega presets `.mtpreset` do **Patternarium** e do **Microtonic**, e os presets que você faz no FM1 TONIC podem ser exportados de volta para `.mtpreset` e usados no **Microtonic VST**. Foi testado: os presets exportados abrem e tocam no Microtonic. O som é muito, muito parecido com o original, não idêntico. Importar e exportar é feito na página web (a página de backup: "Restore my presets" e "Export my presets as .mtpreset"). Os slots 1 a 8 não podem ser exportados. O que o FM1 TONIC acrescentou (notas ARP, batidas atrasadas, cuts e sends de faixa, compressor, reverb, delay, mute) não tem lugar num `.mtpreset` e fica de fora.

Gire **PRESETS** pelos 30 lugares: 01 e 02 são presets de demonstração, de 03 a 30 são seus (um lugar vazio carrega com sons e sem pattern: de 03 a 08 têm sons próprios, 09 soa como 01, 10 como 02, e assim em rotação). Uma pergunta vem antes: OCT+ carrega, OCT- mantém o seu som. Carregar é recusado durante a reprodução.

### Salvar

- **SAVE** mostra UMA só tela, SAVE HERE?: o número do lugar e o nome do projeto. **SELECT** escolhe outro lugar (1 a 30; o âmbar mostra quem seria substituído, ou EMPTY PLACE). **ALGORITHM** faz outro nome inventado (com NAME PROJECTS em MANUAL abre o editor de letras). **OCT+** salva, **OCT-** cancela, HOME sai. Se nada foi carregado desde que ligou, SAVE começa no primeiro lugar vazio com um nome inventado.
- {r:FUNC + SAVE} faz o salvamento rápido no lugar carregado sem perguntar o slot, também durante a reprodução. Um lugar vazio salva na hora como UNTITLED 01, 02 ...; um lugar ocupado pergunta OVERWRITE SLOT? (OCT+ sim).
- {r:FUNC + HOME} renomeia o projeto carregado (ALGORITHM = outro nome, OCT+ salva, OCT- ou HOME cancela). Com NAME PROJECTS em MANUAL (ajustes GLO) a tela do nome vira um editor de letras: o knob 4 percorre os caracteres, OCT+ (a tela diz OK) aceita a letra, OCT- apaga a última, depois aperte SAVE (8 letras no máximo; a tela mostra PRESS SAVE e TURN KNOB 4 em letras grandes).
- **O que é salvo.** Com AUTOSAVE ON, o seu projeto de trabalho é salvo 4 segundos depois que você para de mexer, exceto o compressor, o reverb e o delay: esses só são guardados por SAVE, dentro do preset. O PERFORM sempre começa limpo ao ligar (D/W 0 %, low cut master 20 Hz, ALL FX ligado). O AUTOSAVE vem OFF de fábrica: aperte SAVE (ou FUNC + SAVE) para guardar os seus patterns. Os ajustes continuam sendo guardados sozinhos, e também o som, os dois sons A / B e o slider (um instante depois de você mudá-los), então uma queda de energia não os perde: só os patterns esperam o SAVE. Coloque AUTOSAVE em ON em GLO > SETTINGS se quiser que o projeto seja guardado sozinho. Ajustes de fábrica: clock out e notes out desligados, canal MIDI do Tonic 10, canal MIDI remoto desligado, CC mode desligado (CC CH BASE 1-8), output LOUD, USB audio segue o knob, LED 4/4 ligado, tema GRIGIOTONIC (cinza; TONIC é o azul escuro), zoom knob sim, nome dos projetos GENERATE, Tonic Engine ENHANCED, 2nd core ON. Uma unidade nova ou um FACTORY RESET os recebe; uma unidade que já guarda um projeto salvo mantém os seus próprios ajustes.

**Backup, restauração e limpeza (página web).** *Back up my presets* baixa um zip com um arquivo por lugar, de `01_nome.tnp` a `30_nome.tnp`; a música, os movimentos de knobs gravados e as notas ARP de um lugar ficam no mesmo arquivo, então um lugar é sempre um arquivo. *Restore my presets* usa esse zip, arquivos `.tnp` soltos ou arquivos `.mtpreset` e grava cada um no lugar do nome do arquivo (ou no primeiro lugar vazio); um arquivo sem parte de música também apaga a música e as notas antigas desse lugar. Os números 31 a 40 de backups antigos são ignorados com uma mensagem. *Clear all places* esvazia os lugares 1 a 30 e só funciona depois de baixar um backup. Aperte STOP no FM-1 antes: ele recusa durante a reprodução.

#### Folha rápida de salvamento

| O QUÊ | BOTÕES |
|---|---|
| **SALVAR (pergunta SAVE HERE?)** | **SAVE** |
| **EM SAVE HERE?: OUTRO LUGAR** | **SELECT** |
| **EM SAVE HERE?: OUTRO NOME** | **ALGORITHM** |
| **EM SAVE HERE?: SALVAR** | **OCT+** |
| **EM SAVE HERE?: CANCELAR** | **OCT-** (ou **HOME**) |
| **SALVAMENTO RÁPIDO (lugar carregado)** | {r:FUNC + SAVE} |
| **RENOMEAR O PROJETO** | {r:FUNC + HOME} |
| **CARREGAR UM LUGAR** | botão **PRESETS**, depois **OCT+** |

## 6. Luzes, MIDI e USB

- **Luzes.** PLAY acende a cada 4º step (vermelho enquanto grava). REC: apagado quando não grava; fixo com a reprodução parada (quantized) e piscando com o tempo durante a reprodução; dois piscares rápidos e um lento para unquantized. O botão da página atual fica aceso. As teclas brancas mostram os steps da faixa selecionada (o step que toca se inverte); 1, 5, 9 e 13 podem brilhar de leve (GLO > LED 4/4). Teclas pretas de 1 a 8: a faixa selecionada forte (piscando quando em mute), as faixas com notas fracas, e durante a reprodução a tecla de uma faixa pisca a cada toque dela (não no ARP, no PERFORM, na página de patterns nem no mixer do GLO, onde as teclas pretas mostram mute e solo e ficam fixas). Com FUNC mantido, as teclas mostram quais patterns e faixas têm notas; a tecla do pattern que toca pisca devagar, a de uma faixa em mute mais rápido e a de uma faixa em solo o mais rápido (pelo relógio, então ficam regulares seja o que for que a tela faça). Na tela SONG as teclas brancas mostram os patterns (acesa = tem notas, apagada = vazio).
- **Bateria.** O canto superior direito da tela mostra a bateria em três níveis: 3 segmentos verdes = cheia, 2 âmbar, 1 = um segmento vermelho que pisca (quase vazia); 3 segmentos azuis = alimentada por USB. O nível desce na hora e só sobe depois de ficar mais alto por 3 segundos. Quando cai para o nível 1 aparece uma mensagem em tela cheia **LOW BATTERY (PLUG YOUR DEVICE)**: ligue na tomada, ou aperte **HOME** para fechá-la. A música continua tocando por baixo, e até você apertar HOME as teclas, os botões e os knobs não são ouvidos. Ela só volta depois que a bateria esteve mais alta de novo (ou em USB) e cai outra vez para o nível 1.
- **MIDI.** Por USB ou pela entrada TRS MIDI IN, o canal 10 por padrão toca as vozes com notas de bateria General MIDI na ordem das vozes: 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (velocity = volume). Um clock recebido é seguido; Start, Stop e Continue controlam o pattern. Ajustes GLO: TONIC MIDI CH (ou OFF), REMOTE MIDI CH (ou OFF, veja abaixo), CC MODE e CC CH BASE (control changes, veja abaixo), CLOCK OUT (clock e start / stop), NOTES OUT (o pattern como notas).
- **Painel remoto.** GLO > REMOTE MIDI CH (OFF por padrão) faz um segundo canal MIDI tocar as teclas do próprio FM-1. As 27 teclas do painel são as 27 notas de F3 a G5 (notas MIDI 53 a 79, dó central = 60), dispostas como um teclado de piano: a primeira tecla, F3, é a nota 53, a última, G5, é a nota 79. Uma nota on aperta a tecla, uma nota off a solta, então uma nota longa mantém a tecla apertada. Tudo o que uma tecla faz no painel funciona igual: as teclas pretas de 1 a 8 selecionam ou dão mute nas faixas, as teclas brancas de 1 a 16 são os steps ou os patterns, e as teclas pretas 9, 10 e 11 são ACCENT (nota 73), FILL (nota 75) e FUNC (nota 78; elas também respondem às notas 96, 95 e 94, veja Painel remoto: botões e knobs). Um acorde vale em qualquer ordem de notas: ACCENT, FILL e FUNC são sempre aplicados primeiro, então FUNC + ACCENT + uma tecla branca funciona quando as três notas chegam juntas. All Notes Off (controller 123) solta todas as teclas. As notas do canal remoto não tocam as vozes; dê a ele um canal diferente de TONIC MIDI CH. As notas fora de 53 a 79 são ignoradas.

| Tecla | Notas |
| --- | --- |
| Teclas brancas de 1 a 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Teclas pretas de 1 a 8 (faixas) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Tecla preta 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control changes (CC)

Um control change gira um knob de fora: o número do CC é o **parâmetro** (os mesmos números para todas as faixas) e a **faixa** é escolhida de duas maneiras. GLO > **CC MODE** decide (OFF por padrão: nada reage a CC até você ligar):

| CC MODE | O que faz |
| --- | --- |
| OFF | Todo control change é ignorado. |
| SELECTED | Um CC no canal do Tonic (TONIC MIDI CH) move o parâmetro da faixa **selecionada**. |
| CHANNELS | Um bloco de 8 canais, um por faixa: o primeiro canal de GLO > **CC CH BASE** é a faixa 1, o seguinte a faixa 2, e assim por diante (base 1 = canais 1-8). Qualquer faixa pode ser movida a qualquer momento, sem precisar selecioná-la antes. |
| BOTH | Os dois juntos. Se o canal do Tonic estiver dentro do bloco, o bloco vale nesse canal. |

As notas continuam tocando as vozes em TONIC MIDI CH e o painel remoto mantém o seu próprio canal, então dê ao bloco canais que esses dois não usam (o bloco padrão 1-8 deixa livres o 10 e o 11). Um CC move o valor como o knob faz, então a tela, o SAVE e o autosave acompanham; ele não abre o dial grande, não faz lock em um step e não é gravado. Um CC 0-127 é o 0-127 do knob; uma chave de três posições (forma de onda, modo do filtro, modo do envelope) divide a faixa em três. No engine CLASSIC os extras (low cut, high cut, reverb send, delay send, chorus send) ignoram o CC como os seus knobs acinzentados.

**CC por parâmetro** (os mesmos números para todas as faixas):

| CC | Parâmetro | CC | Parâmetro |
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
| 114 | CHORUS SEND | 115 | A / B SLIDER (todo o kit) |

CC 115 é o slider do morph de som A / B (0 = A, 127 = B). É um só slider para as oito faixas, por isso funciona em qualquer faixa ou canal que o modo CC aceite, e o som desliza para o novo ponto, de modo que um controlador em degraus não faz ruído de escada.

### Painel remoto: botões e knobs (CC e notas por botão e por knob)

O painel remoto (GLO > REMOTE MIDI CH) também tem os **14 botões** e os **7 knobs** do FM-1, então um controlador com pads e knobs pode apertar e girar tudo. Estas mensagens só são ouvidas **no canal remoto**, e só quando REMOTE MIDI CH não está em OFF. Elas não precisam de CC MODE. Apertar um pad é exatamente apertar o botão: um toque, um botão mantido e toda combinação de botões funcionam como no painel (mantenha um pad e aperte uma tecla, FUNC + um botão, e assim por diante), e um botão apertado de um pad muda a página como o de verdade. As luzes também voltam: enquanto o canal remoto está ligado, o FM-1 envia um note on (aceso) ou note off (apagado) para cada luz de botão que muda, na mesma nota do pad, assim um controlador que acende seus pads pelo MIDI mostra qual botão está aceso e qual está piscando.

**Notas e CC por botão** (note on ou CC 64-127 = apertado, note off ou CC 0-63 = solto):

| Botão | Nota | CC | Botão | Nota | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT e FILL** são as teclas pretas 11, 9 e 10 do painel, então podem ser apertadas de três maneiras:

| Tecla | Nota (uma tecla do painel) | Nota | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

As notas e os CC 94 a 96 estão na ordem ACCENT, FILL, FUNC de cima para baixo. As luzes de ACCENT, FILL e FUNC se apagam nas notas 96, 95 e 94.

**CC por knob** (os knobs não têm valor próprio: um controlador os gira):

| Knob | CC absoluto (0-127) | CC relativo |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Absoluto.** Envie o knob de um controlador como ele é (0-127). O primeiro valor só diz ao FM-1 onde o knob está, então nada pula ao ligar; depois disso, cada mudança do valor é uma girada do knob do FM-1. K1 a K4 andam um passo para cada passo do controlador, então uma volta completa de um knob do controlador percorre toda a faixa 0-127 de um knob do FM-1. SELECT, ALGORITHM e PRESET escolhem entre poucas coisas, então precisam de 4 passos do controlador para um clique.
- **Relativo.** O controlador envia 64 para nenhuma girada, 65 para um clique à direita, 63 para um clique à esquerda (o modo chamado Relative #1 nos controladores Arturia). Use se quiser que o knob não tenha fim.
- Os knobs funcionam em todas as páginas e em todas as perguntas, como os de verdade (o knob PRESET escolhe o preset numa pergunta, ACCENT + ALGORITHM move o slider A / B, e assim por diante). Os rótulos dos knobs (K1 a K4) de cada página são os mesmos do painel.
- All Notes Off (controlador 123) no canal remoto solta todas as teclas e todos os botões.

### Conectar um Digitakt ou Digitone

A tomada USB do FM-1 e a do Digitakt ou Digitone são ambas tomadas "device", então não conseguem conversar entre si. Use o MIDI OUT (5 pinos) do Digitakt ou Digitone no TRS MIDI IN do FM-1, com um adaptador MIDI de 5 pinos para TRS de 3,5 mm (tipo A ou B: se nada chegar, tente o outro tipo).

1. No FM-1: ajustes GLO, TONIC MIDI CH = 10 (as vozes) e REMOTE MIDI CH = 11 (o painel), ou dois canais diferentes quaisquer.
2. No Digitakt ou Digitone: use duas faixas MIDI e coloque os seus canais nesses dois números. A primeira toca as vozes com as notas de bateria (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). A segunda é o painel remoto: desenhe as notas da tabela acima na sua grade de steps ou no piano roll.
3. Uma faixa MIDI toca até 4 notas em um step, com um único comprimento para todas: o comprimento da nota é quanto tempo as teclas ficam mantidas, então uma nota longa para FUNC com outras notas em steps posteriores é FUNC + essas teclas, e um acorde de FUNC + ACCENT + uma tecla branca é um step.
4. Para mover o som pelas faixas de CC do Digitakt ou Digitone: ponha GLO > CC MODE = CHANNELS, faça uma faixa MIDI por faixa do Tonic nos canais 1 a 8 (ou a partir de CC CH BASE) e atribua as suas faixas de CC aos números da tabela acima; cada faixa MIDI tem um número limitado de faixas de CC (16 no Digitakt II, menos no primeiro Digitakt), então escolha os parâmetros que quer automatizar em cada faixa.
5. Para seguir o tempo e o start / stop do Digitakt ou Digitone, ligue o seu MIDI clock e transport out; o FM-1 segue um clock recebido.

### Conectar um Arturia BeatStep Pro

O BeatStep Pro tem 16 knobs e 16 pads, e no **modo Control** (o botão CONTROL) cada knob e cada pad pode ser ajustado para enviar a mensagem MIDI que você quiser. Eles se ajustam com o programa **MIDI Control Center** da Arturia (os nomes dos menus podem ser um pouco diferentes em outras versões). O FM-1 tem mais controles do que o Pro tem knobs, então a ideia é escolher: ponha os controles que você mais usa nos 16 knobs e nos 16 pads, e toque o resto no próprio FM-1.

Conecte o Pro ao FM-1 com MIDI: o MIDI OUT de 5 pinos do Pro ao TRS MIDI IN do FM-1, com um adaptador MIDI de 5 pinos para TRS de 3,5 mm (tipo A ou B: se nada chegar, tente o outro tipo). Para as luzes dos pads voltarem, o MIDI OUT do FM-1 também precisa ir ao MIDI IN do Pro (as luzes são opcionais). As portas USB dos dois são ambas portas "device" e não conseguem conversar entre si, a menos que você use um computador ou uma caixa host USB MIDI entre elas.

1. No FM-1: GLO settings, REMOTE MIDI CH = 11 (ou qualquer canal que não seja TONIC MIDI CH). Se você também quer knobs para parâmetros de som, ponha CC MODE = SELECTED (o canal do Tonic, TONIC MIDI CH = 10, move os parâmetros da faixa **selecionada**) ou CHANNELS (um canal por faixa).
2. No Pro, no MIDI Control Center, com o modo Control ajustado: para cada **pad** escolha o tipo NOTE (ou CC), o canal 11 e a nota (ou o número de CC) da tabela *Notas e CC por botão*; escolha MOMENTARY (o botão fica apertado enquanto você segura o pad). Para cada **knob** escolha o tipo CC e o canal 11, e o número de CC da tabela *CC por knob* (absoluto), ou os números 60 a 66 no modo relativo.
3. Para os knobs de parâmetros de som (a outra tabela de CC, *CC por parâmetro*), dê ao knob o canal do Tonic (10 no modo SELECTED) ou o canal da faixa (modo CHANNELS) e o CC do parâmetro.
4. Envie os ajustes ao Pro, passe-o ao modo Control e teste: um pad para ENV, depois o knob de K1.

**Uma disposição sugerida.** O pad ou o knob que está no painel é chamado pelo seu nome, então o Pro vira uma cópia do FM-1:

| O quê | No Pro | Mensagens (canal 11) |
| --- | --- | --- |
| 6 ou 7 knobs: K1, K2, K3, K4, ALGORITHM, SELECT (e PRESET) | 6 ou 7 dos 16 knobs | CC 73 a 76, 71, 70 (e 72) |
| Seus parâmetros mais importantes, por exemplo MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | os outros 9 ou 10 knobs | o CC de *CC por parâmetro*, no canal do Tonic (CC MODE SELECTED) |
| Os botões FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | pads | notas 80 a 93 |
| ACCENT, FILL, FUNC | pads | notas 96, 95, 94 |

São 17 pads para 16 lugares: deixe de fora o que você menos usa (os botões PLAY e STOP do próprio Pro enviam MIDI start e stop, que o FM-1 segue se você ligar o seu clock, veja o passo 5 do Digitakt, então PLAY e REC podem ficar no próprio FM-1), ou use as teclas FUNC, ACCENT e FILL de um segundo controlador ou do FM-1.

- Apertar um pad faz o que o painel faz: aperte o pad de ENV, depois gire o knob que é K1 e ele move o parâmetro que K1 move na página ENV. Aperte o pad de novo e você está na segunda página, como com o botão.
- Mantenha o pad de FUNC (ou de FILL) e aperte outro pad para usar uma combinação de botões. Os pads devem ser momentary, não toggle: o FM-1 lê "baixo" e "cima" do pad.
- O FM-1 não devolve os knobs. Se os knobs do Pro têm anéis ou luzes, eles não seguem o FM-1.

### Conectar um teclado MIDI

O FM-1 não pode ser o host de um teclado USB. Use um teclado com MIDI OUT de 5 pinos (com um adaptador de 5 pinos para TRS na TRS MIDI IN), ou envie um teclado USB através de um computador ou de uma caixa host USB MIDI para a tomada USB do FM-1.

1. No FM-1: ajustes GLO, REMOTE MIDI CH = o canal em que o teclado envia (1 é o habitual).
2. Toque as notas F3 a G5 (53 a 79). Mantenha uma tecla para FUNC (nota 78, F#5), ACCENT (nota 73, C#5) ou FILL (nota 75, D#5) e aperte as outras: copiar, colar, troca de pattern, mute e solo funcionam como no painel. Um teclado de 49 teclas cobre o painel inteiro; em um menor, desloque-o com os botões de oitava.

- **USB audio.** O mesmo cabo leva o que os fones ouvem, depois do MASTER, como uma entrada de 2 canais a 44,1 kHz, sem driver (GLO > USB AUDIO = FULL envia o level completo seja qual for o MASTER). O primeiro instante depois que um app a abre pode dar um estalo.

## 7. Instalar, backup, recuperação

- **Experimente:** o [emulator](https://luigirossi-music.github.io/fm1-tonic/emu/) roda o mesmo código no navegador.
- **Instalar ou atualizar:** abra o [instalador web](https://luigirossi-music.github.io/fm1-tonic/install/) no Chrome ou no Edge, conecte o FM-1 com um cabo USB de dados, aperte Install e não o desconecte enquanto escreve. Outro firmware não guarda o seu projeto: salve-o em um arquivo antes. "Back to the stock firmware" no fim da mesma página recoloca o firmware da M-VAVE. Instalar outro firmware é por sua conta e risco.
- **Backup:** a [página de backup](https://luigirossi-music.github.io/fm1-tonic/backup/) salva o projeto em um arquivo `.x0b` (Back up), o carrega de volta (Restore: pare o FM-1, depois responda RESTORE FROM USB? com SEL), exporta presets como arquivos `.mtpreset`, e faz backup / restauração dos lugares 1 a 30, um arquivo `.tnp` por lugar (com a música e as notas dentro). Linha de comando: `python3 tools/x0x_backup.py backup my-song.x0b` (também `restore`, `info`).
- **Se algo der errado:** mantenha OCT- e OCT+ por cinco segundos = modo de atualização; mantenha-os ao ligar = calibração do hardware. Depois de um crash uma tela vermelha CRASH reinicia o FM-1; se ele travar duas vezes ao iniciar, entra em SAFE MODE (sem som, o USB funciona: reinstale pelo instalador; PLAY tenta um início normal). Se nem isso funcionar, o script de resgate para Mac em `tools/fm1_rescue.sh` recoloca o firmware da M-VAVE (ele confere cada arquivo que escreve; rodá-lo de novo é seguro).
- **Se uma atualização for recusada.** Se o FM-1 não aceitar trocar de firmware (por exemplo com "Back to the stock firmware"), a sua tela de atualização mostra FAILED, um número de erro com um motivo curto (por exemplo ERROR -5 HEAD DIFFERS) e a etapa em que parou, por 8 segundos, e depois o FM-1 inicia o FM1 TONIC de novo. ERROR -5 significa que a área de início (o "head") do seu FM-1 não é a do firmware para o qual você vai. Nesse erro a tela também mostra o primeiro byte que difere, quantos bytes diferem e as duas somas de verificação (CRC), por 40 segundos. Anote esses números se pedir ajuda.
- **Um bootloader personalizado.** Se você colocou um bootloader personalizado no FM-1 (por exemplo m-bootloader, com o M-Flasher), voltar ao firmware oficial da M-VAVE pela página web pode ser recusado com ERROR -5 HEAD DIFFERS. Recoloque primeiro o bootloader original da M-VAVE (no M-Flasher: FLASH BOOTLOADER, depois STOCK (FROM .FWSC) com o pacote oficial), e então volte ao firmware original. No FM-1 do autor isso fez tudo funcionar de novo.
- **FM-1 mais novos.** Alguns FM-1 mais novos têm outro chip de flash (ID B36014 em vez de 856014). O FM1 TONIC aceita os dois, então salvar, presets, backup e restauração funcionam neles também (ainda não testado em uma unidade com o chip novo).
- **Texto completo** dos capítulos de instalação, backup, resgate e parâmetros: `docs/reference/MANUAL_full_wip381.md`.

## 8. O engine

Cada uma das 8 faixas é um sintetizador de bateria completo: o engine do FM1 TONIC, nada é sampleado. As 8 faixas são idênticas e cada uma tem os mesmos **27 ajustes**, guardados por faixa e salvos com o preset. Este capítulo é a referência de todos eles. Onde um ajuste mora está escrito como botão · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

Um toque soa até os seus envelopes se apagarem. Um toque novo na mesma faixa corta o que ainda soa (a bateria é monofônica), e uma faixa no grupo choke é cortada pelas outras (fade de 3 ms).

**Os knobs são curvas, não retas.** Frequências, tempos e Q são exponenciais: o meio do knob não é o meio do valor. Na tela as frequências aparecem em Hz ou kHz, o AMOUNT do pitch mod em semitons (sm) e o pan como L / C / R, o OSC/NOISE MIX como duas porcentagens (100.00/00.00 = só oscillator, 00.00/100.00 = só noise); todos os outros knobs mostram um número simples de 0 a 127. Use esta tabela para ver o que esses números significam.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequência** (oscillator, filtro de noise, EQ) | 20 Hz | 114 Hz | 650 Hz | 3,7 kHz | 20 kHz |
| **Decay** (oscillator, noise, queda do pitch mod) | 10 ms | 57 ms | 0,33 s | 1,8 s | 10 s |
| **Attack** (oscillator, noise) | 0 | 20 ms | 0,16 s | 1 s | 5 s |
| **Q do filtro** | 0,1 | 1,8 | 33 | 600 | 10000 |

Um decay é o tempo que o som leva para cair ao silêncio (60 dB abaixo).

### Oscillator: o tom

| Ajuste | Onde | Intervalo | O que faz |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE é pura e suave, TRI oca, SAW brilhante e zumbida. |
| **FREQUENCY** | ENV · knob 2 | 20 Hz a 20 kHz | O tom. Kick de uns 40 a 70 Hz, toms de 80 a 250 Hz, corpo da snare de 150 a 250 Hz. OCT- / OCT+ movem em uma oitava. |
| **ATTACK** | ENV · knob 3 | 0 a 5 s | 0 começa na hora. Aumente para um crescendo. O primeiro quarto do knob fica abaixo de 20 ms. |
| **DECAY** | ENV · knob 4 | 10 ms a 10 s | Quanto tempo soa: curto = clique ou tique, longo = estrondo. |

### Pitch mod: o tom se move enquanto o som toca

| Ajuste | Onde | Intervalo | O que faz |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | O tipo de movimento (abaixo). |
| **AMOUNT** | SEL · knob 2 | 64 = nenhum; até 8 oitavas para cada lado | Acima de 64 o tom sobe, abaixo de 64 desce. Com DECAY o som começa tão longe e desliza até o tom ajustado. |
| **RATE** | SEL · knob 3 | depende do SHAPE | DECAY: quanto tempo leva o deslize, de 10 ms a 10 s (queda do kick = curta, laser = longa). SINE: a velocidade da oscilação, de 0 a 2000 Hz; só os primeiros passos são um vibrato, mais alto é FM (sinos, zaps), e uma rate mais alta também o faz durar mais. RANDOM: com que rapidez o tom vagueia ao acaso, de 20 Hz a 20 kHz; lento = deriva, rápido = fica metálico. |

### Noise: o estalo e o chiado

O noise é ruído branco passando por um filtro e um envelope. O oscillator e o noise são separados: o MIX decide quanto de cada um você ouve.

| Ajuste | Onde | Intervalo | O que faz |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass guarda os graves (baque, escuro), high pass os agudos (hat, chiado), band pass uma banda em volta da frequência. |
| **FILTER FREQUENCY** | LFO · knob 2 | 20 Hz a 20 kHz | Onde o filtro trabalha. |
| **FILTER Q** | LFO · knob 3 | 0,1 a 10000 | Ressonância. Baixa = suave, por volta do knob 64 = um pico forte, alta = o filtro soa como um tom afinado: band pass com Q alto e envelope curto é um ping afinado (tom, cowbell, bloco). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP: uma subida rápida e uma queda natural, como o oscillator. LIN: subida e queda em linha reta. CLAP: algumas rajadas curtas, como palmas. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | 0 a 5 s | EXP e LIN: a subida. CLAP: quanto tempo o noise fica em level máximo antes de começarem as rajadas. |
| **ENVELOPE DECAY** | EDIT · knob 4 | 10 ms a 10 s | A queda. No CLAP também define o intervalo entre as rajadas: curto = um zumbido rápido, longo = palmas separadas. |

### Mix, EQ, distorção

| Ajuste | Onde | Intervalo | O que faz |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | 100.00/00.00 a 00.00/100.00 | A tela mostra a parte do oscillator e a parte do noise em porcentagem. 100.00/00.00 = só oscillator, 49.61/50.39 (o meio do knob) = os dois em level máximo, 00.00/100.00 = só noise. Uma faixa nova começa em 100.00/00.00: sem noise até você mexer. |
| **EQ FREQUENCY** | FX · knob 2 | 20 Hz a 20 kHz | O centro da única banda de EQ. |
| **DIST** | FX · knob 3 | 0 a 127 | Distorção, muito íngreme: o primeiro quarto é um calor suave, passando do meio é pesada, no topo um fuzz. É assimétrica, então acrescenta volume e aspereza. |
| **EQ GAIN** | FX · knob 4 | 64 = flat; 40 dB para cada lado | Reforço ou corte da banda (larga, um só sino). O EQ vem **antes** da distorção, então reforçar e depois distorcer dá um som mais pesado do que o contrário. |

### Velocity: accents que mudam o som

O sequencer toca um step normal com cerca de um terço da velocity máxima e um step com accent com a máxima. Os três knobs VELOCITY (GLO · VELOCITY, knobs 1 a 3) dizem quanto uma parte a segue.

| Ajuste | Onde | O que faz |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = o oscillator ignora a velocity. Mais alto = nos steps normais ele fica mais baixo, os accents ficam plenos. |
| **NOISE** | GLO · knob 2 | O mesmo para o noise. |
| **PITCH MOD** | GLO · knob 3 | O mesmo para o amount do pitch mod: nos steps normais o movimento encolhe. |

É íngreme: um valor pequeno já corta bastante um step normal, e a partir de uns 95 no knob um step normal perde essa parte por completo. Com os três em 0, um accent soa exatamente como um step normal: o accent só se ouve por meio desses knobs. Por exemplo, uma snare com VELOCITY OSC alto tem o seu tom só nos accents, e toca só noise nos steps normais.

### Output: level, pan, cuts, sends

| Ajuste | Onde | Intervalo | O que faz |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | silêncio até cerca de +10 dB (padrão 101 = cerca de -2,5 dB) | O volume da faixa. A voz faz clip no fundo de escala: se estalar, abaixe. |
| **PAN** | HOME · knob 2 | 0 esquerda, 64 centro, 127 direita | A posição no campo estéreo. |
| **LOW CUT** | HOME · knob 3 | 20 a 663 Hz | Tira os graves (12 dB por oitava). Em 20 Hz não faz nada audível. |
| **HIGH CUT** | HOME · knob 4 | 20 kHz descendo até 1 kHz | Tira os agudos (12 dB por oitava). Todo à direita = aberto. |
| **REVERB SEND** | FX, 2º toque · knob 1 | 0 a 127 | Quanto da faixa vai para o reverb. |
| **DELAY SEND** | FX, 2º toque · knob 2 | 0 a 127 | O mesmo para o delay. |
| **CHORUS SEND** | FX, 2º toque · knob 3 | 0 a 127 | O mesmo para o chorus (um chorus largo e cheio). |

Os sends saem depois dos cuts e do sidechain, antes do pan, e funcionam seja o que for que PERFORM D/W e ALL FX digam.

### Ao redor da voz

Compartilhado por todas as faixas:

- **Grupo choke** (EDIT, ALGORITHM à direita): um toque de uma faixa do grupo para as outras na hora (o hat fechado para o hat aberto).
- **Sidechain** (FX, 2º toque): uma faixa de entrada abaixa as faixas que você escolher na tela SIDECHAIN enquanto ela soa; é um compressor com entrada lateral; o knob de threshold (SENDS, knob 4, ou knob 1 na tela SIDECHAIN) vai de 0.0 dB (todo à direita = desligado) até -59 dB, depois -INF.
- **Low cut master** (PERFORM · knob 3, 20 a 663 Hz): um low cut na mix inteira, antes do compressor.
- **Compressor** (GLO · COMP): 4:1, soft knee, attack de 0,1 a 100 ms, release de 10 a 1500 ms, threshold de -48 a 0 dB, make-up de 0 a 24 dB. Um limiter depois dele mantém a saída abaixo do fundo de escala.
- **Reverb** (FX mantido): decay, tone, low cut, nível de retorno; uma sala digital antiga e granulada. **Delay** (HOME mantido): tempo sincronizado (1/32 a 1/2), feedback, tone, TAPE (de digital limpo a fita gasta), low cut, retorno, ping-pong.

### Enhanced e classic

22 dos 27 ajustes são o que um preset do Patternarium leva (os 21 ajustes de som, level incluído, mais o pan). Cinco são **extras do FM1 TONIC**: LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND e CHORUS SEND, como também o grupo choke, o sidechain, a seção master, os p-locks, a chance e o microtiming. Em **classic** (GLO > settings > TONIC ENGINE) os cinco extras ficam acinzentados e mudos, e o sidechain também, então o que você constrói usa só os ajustes que um arquivo `.mtpreset` leva; os valores voltam no enhanced. Um preset do Patternarium carregado mantém os seus valores exatos até você girar esse knob.

### Receitas de som

São pontos de partida: mude um valor de cada vez e ouça.

#### Kick

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

AMOUNT é a profundidade da queda e RATE a sua velocidade. Para um clique, ponha MIX 40 no FX (MIXER), depois LFO: MODE HIGH PASS, FREQUENCY 2.9 kHz, e EDIT: DECAY 15. Para um estrondo mais longo, aumente ENV DECAY.

#### Snare

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | deixe | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Mais estalo: aumente o MIX. Mais corpo: abaixe o MIX. Para ghost notes suaves, ponha GLO (VELOCITY) NOISE em 30: os steps normais tocam o noise mais baixo e os accents o tocam pleno.

#### Hi-hat fechado

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | não se ouve (OSC/NOISE MIX 00.00/100.00), deixe | | | |
| **ENV** (OSCILLATOR) | não se ouve (OSC/NOISE MIX 00.00/100.00), deixe | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | deixe | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

OSC/NOISE MIX 00.00/100.00 significa só noise. Abaixe a frequência do LFO para um hat mais escuro.

#### Hi-hat aberto

Igual ao hi-hat fechado, com **EDIT DECAY 68**. Ponha os dois hats em um **grupo choke** para que o fechado pare o aberto: em cada uma das duas faixas mantenha FUNC e gire o knob 2 do EDIT para a direita.

#### Clap

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | não se ouve (OSC/NOISE MIX 00.00/100.00), deixe | | | |
| **ENV** (OSCILLATOR) | não se ouve (OSC/NOISE MIX 00.00/100.00), deixe | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | deixe | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Com esses valores você obtém 3 a 4 rajadas rápidas em cerca de um décimo de segundo. EDIT DECAY mais baixo = um zumbido mais apertado, mais alto = palmas mais lentas e separadas e uma cauda mais longa (75 a 85). Um pouco de reverb send (FX, 2º toque: SENDS) o transforma em uma palma de sala.

#### Tom

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Use o mesmo som em outras faixas com uma FREQUENCY diferente (80 Hz para um surdo, 200 Hz para um tom agudo).

#### Zap

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

O tom cai 4 oitavas em cerca de 0,1 s e todo o zap termina em cerca de 0,15 s (com DECAY 75 dura cerca de 0,6 s). Mande-o para o delay (FX, 2º toque: SENDS) para um laser clássico.

#### Rimshot

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | deixe | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Um clique curto e seco (cerca de 45 ms). Aumente DIST para um rim mais duro; mova o MIX para a esquerda para mais tom.

#### Sub bass

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Uma nota grave de cerca de 0,9 s com uma pequena queda de tom no início e um pouco de DIST para que se ouça em caixas pequenas. Mude FREQUENCY (30 a 60 Hz) para outra nota, ou encurte o DECAY para um kick longo.

#### Conga

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | deixe | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Um tom redondo com um tapa de noise bem curto (cerca de 0,2 s no total). Aumente FREQUENCY (por exemplo 400 Hz) em outra faixa para uma conga aguda.

#### Clave

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | deixe |

Um tom seco e agudo de cerca de 0,15 s, com uma pequena oscilação aleatória do tom (AMOUNT +24.94 sm, RATE 901 Hz). Mude a FREQUENCY (por exemplo de 400 Hz a 1 kHz) para outra afinação.

#### Synth keys

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | deixe | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **EDIT** (NOISE ENVELOPE) | não se ouve (OSC/NOISE MIX 100.00/00.00), deixe | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | deixe |

Quase um piano elétrico, quase um synth: uma nota triangle distorcida de cerca de 0,7 s. O tom próprio da faixa é 725 Hz; toque-o na página ARP e use OCT- / OCT+ para outras oitavas. Com GLO (VELOCITY) OSC 60 e PITCH MOD 65, os steps normais soam mais baixos que os accents.

#### Japan suspense

| Botão | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | deixe | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | deixe |

Um som de suspense de cerca de 2,7 s: uma nota saw que desce de cima, misturada com noise pulsante filtrado com passa-alta (EDIT MODE CLAP). Com GLO (VELOCITY) OSC 82 os accents soam muito mais forte que os steps normais.

**Dicas.** Para ouvir uma parte sozinha, gire o MIX todo para a esquerda (100.00/00.00, só oscillator) ou todo para a direita (00.00/100.00, só noise). Para que os accents mudem o som e não só o volume, aumente os knobs GLO. Para testar um valor em um step só, mantenha o step e gire o knob (p-lock, capítulo 4). Um som de que você gosta é guardado pelo SAVE (capítulo 5).

## 9. Créditos

**O FM1 TONIC é feito por Luigi Rossi**, o desenvolvedor e a mente criativa por trás deste firmware: a drum machine FM1 Tonic, o seu sequencer, as telas, os presets e as ferramentas web (emulator, instalador, backup). É software livre sob a GNU General Public License, versão 3; se você compartilhar o firmware, deve compartilhar o seu código-fonte.

**Luigi Rossi online:** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md lista a origem e a licença de cada arquivo. Ele se apoia no trabalho de:

- **libpo32** de Eric Lewis (MIT): o ponto de partida do código de síntese de bateria do FM1 TONIC. Nada é sampleado.
- **X0X** de Charles Vestal, o firmware de que o FM1 TONIC cresceu, e as páginas web (emulator, instalador, backup); o X0X é um fork do **Felucca** de Leo Kuroshita (@kurogedelic), Hügelton Instruments: a plataforma (camada de hardware, USB, loader de atualização, instalador, armazenamento) e a placa de recuperação FM-1-transporter.
- O reverb e o delay são portados do **9W9** de athousanddetails, baseado no **ER-99** de Matthew Cieplak (GPL-3.0). O compressor master segue Giannoulis, Massberg e Reiss; o filtro master é o filtro de variável de estado TPT de Vadim Zavalishin.
- **Melodee** de keremimo e **Jangada** de zednaked: o que descobriram sobre o segundo core do FM-1.
- Fontes: **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), todas sob a SIL Open Font License.

M-VAVE e FM-1 são marcas de seus proprietários. O FM1 TONIC não tem ligação com a M-VAVE, a Sonic Charge nem Luigi Rossi, nem conta com o seu aval.
