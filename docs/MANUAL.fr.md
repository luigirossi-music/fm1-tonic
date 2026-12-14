# FM1 TONIC

Inspiré de Microtonic VST de Sonic Charge, FM1 TONIC est un synthétiseur de batterie à 8 voix où chaque son est synthétisé de zéro, sans aucun sample. Il associe un moteur de percussion profond à un séquenceur de 1 à 64 steps (avec accents, fills et 16 patterns par projet), une table de mixage intégrée avec level et pan, de la reverb, du delay et un compresseur master. Avec 30 project places (2 presets de démonstration + 28 emplacements à vous) et un workflow pensé pour le live, il passe sans effort de beats rythmiques percutants à des textures ambient évolutives.

## Caractéristiques

**Son**

- Synthétiseur de batterie à 8 voix : chaque track a son propre oscillator, pitch mod, noise, mix, EQ et sa propre distorsion.
- Level et pan par track, et reverb send et delay send par track (plus low cut et high cut dans l'engine Enhanced).
- Engine Enhanced ou Classic (Classic = uniquement les réglages de base du son, sans les extras du FM1 TONIC).
- Randomizer de track : un nouveau son aléatoire pour la track sélectionnée, ou pour les 8 tracks à la fois (RANDOM ALL VOICES).
- ALTER : une petite modification d'un son, pour une track ou pour les 8 à la fois (RANDOM change tout, ALTER seulement un peu).
- Morph de son A / B : chaque track garde deux sons, A et B, et un seul curseur fond les huit tracks entre les deux ; chaque track peut être verrouillée sur A ou sur B.
- Choke groups (par exemple charleston fermée et ouverte).
- Compresseur sidechain : une track (l'entrée, par exemple le kick) baisse les tracks que vous choisissez, avec un threshold de 0 dB jusqu'à -INF.

**Séquenceur**

- Séquenceur de 64 steps, 16 patterns par projet (plus une banque de patterns 2, patterns 17-32, en bêta : FUNC + SELECT ; un projet enregistré ne garde encore que les patterns 1-16). Longueur fixe de 8, 16, 32 ou 64 steps, ou longueur libre de 1 à 64.
- Song mode : des mesures avec répétitions (x1 à x16 ou LOOP), éditées sur l'écran SONG.
- Accent global (+1 à +10) et accent par track, fill avec retrig (2x, 4x, 8x) et trig % (chance) sur chaque step.
- Parameter lock (limité : 3 knobs par track dans chaque pattern).
- Record automation (limité : 3 knobs par track).
- Enregistrement en direct, quantized ou unquantized. Swing, quantization et tempo.
- Clavier (ARP) : jouez une track comme un clavier, et enregistrez les notes dans les steps (un piano roll).
- Copier-coller d'un pattern, du son d'une track, des steps d'une track dans un pattern, et d'un pattern à la volée pendant que le morceau joue.
- Mute et solo (sur PERFORM et sur le mixer GLO ; le mode reste actif quand on quitte la page).
- Maintenir SEQ (appui long) arrête tous les sons qui résonnent encore.
- Undo et redo.

**Mixage et performance**

- Mixer master : level et pan de chaque track (le point rouge marque le centre).
- Compresseur master.
- Page Performance : 2 effets master (reverb et delay), un low cut et ALL FX OFF, avec le pattern qui joue sur un pad surélevé et le pattern suivant sur un pad violet qui clignote (GLO > PERFORM LOOK).
- Page Memory : le taux de remplissage de la mémoire du projet.
- Indicateur de batterie (trois niveaux, en haut à droite) et un avertissement LOW BATTERY en plein écran.

**Projets et sauvegarde**

- 30 project places : 2 presets de démonstration (emplacements 1 et 2) et 28 à vous.
- Autosave et quick save.
- Nom du projet : GENERATE ou MANUAL. Renommer le projet.
- Sauvegarde et restauration depuis la page web. Export et import de presets `.mtpreset`.
- Les presets fonctionnent dans les deux sens : chargez des presets `.mtpreset` de Patternarium et de Microtonic, et exportez les vôtres pour le Microtonic VST (testé ; le son est très proche, pas identique).

**Écran, lumières et réglages**

- Indicateur LED 4/4 (touches blanches 1, 5, 9 et 13), lumière des touches allumée ou éteinte.
- Boîte de valeur (un knob que l'on tourne montre son nom et sa valeur dans une boîte), zoom knob (le knob tourné grandit de 35 %), thème de couleur.
- Volume de sortie NORMAL ou LOUD. USB audio.

**MIDI**

- Sélecteur de canal MIDI, notes out activé ou désactivé, clock out activé ou désactivé.
- Control changes (CC) : 27 paramètres de son, par track sélectionnée ou par canal MIDI.
- Panneau distant : jouez les touches mêmes du FM-1, appuyez sur ses boutons et tournez ses knobs depuis un clavier externe, un Digitakt ou un Arturia BeatStep Pro.

## 1. Le panneau

![Le panneau du FM1 TONIC : knobs MASTER, SELECT, PRESETS, ALGORITHM et KNOB 1 à 4 ; boutons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT- et OCT+ ; touches noires TRACK 1 à 8, ACCENT, FILL, FUNC ; touches blanches 1 à 16](img/fm1-tonic-panel.svg "")

- **Knobs.** MASTER est le volume. SELECT change de page (dans une liste : haut et bas ; sur SEQ et ARP : la track). PRESETS choisit l'un des 30 emplacements. KNOB 1 à 4 règlent les quatre valeurs de la page affichée à l'écran (celui que l'on tourne s'affiche plus grand). ALGORITHM passe à une seconde page, selon la page (sur SEQ et ARP il change la page de steps ; les tableaux de pages l'indiquent). Un petit triangle bleu dans un coin inférieur de l'écran signale qu'une seconde page se trouve derrière ALGORITHM : triangle à droite = tournez ALGORITHM vers la droite, triangle à gauche = tournez-le vers la gauche pour revenir.
- **Touches noires.** 1 à 8 sont TRACK 1 à 8, 9 est ACCENT, 10 est FILL, 11 est FUNC.
- **Touches blanches 1 à 16** sont les 16 steps de la track sélectionnée. Un pattern peut avoir jusqu'à 64 steps, affichés 16 par 16 (voir SEQ). Les touches sont blanches, et la ligne bleue à l'intérieur de chaque touche est sa lumière : c'est la seule partie qui s'allume ou clignote (un trig, le step en cours, la LED 4/4).
- **OCT- / OCT+** montent ou descendent d'une octave la hauteur de la track sélectionnée (sur ARP : l'octave du clavier). Dans une question, OCT+ = YES, OCT- = NO. Sur l'écran SONG : OCT- supprime la ligne, OCT+ ajoute une ligne.
- **La barre du haut (le header).** Sur la plupart des pages elle est calme : à gauche la **barre A / B** et à droite la **batterie**. La barre A / B est une barre épaisse qui part toujours du milieu : le remplissage bleu va vers la gauche (plus de son A) ou vers la droite (plus de son B), un repère montre où il s'arrête, et un grand A et un grand B se tiennent de chaque côté (le côté qui sonne est la lettre claire). Pendant que le séquenceur joue, la barre pulse avec le tempo. **Maintenez FUNC** pour voir les trois chips : [P1] le pattern qui joue (en song mode S et le numéro de la mesure ; un pattern qui attend de démarrer clignote dedans, par exemple P1>2), [PATTERN BANK 1 / 2] et [TRACK n] la track sélectionnée (dans la banque 2 les chips sont rouges), avec le tempo, le symbole play et un point rouge REC pendant l'enregistrement (il clignote comme le bouton REC). Les pages PERFORM et ARP gardent leur header complet en permanence. Un bouton que vous appuyez affiche son message sur le header un instant. Le nom de la page n'est pas écrit dans la barre.

### Sommaire

1. Le panneau {#s1}
  - Liste complète des fonctions
2. Chemin du signal {#s2}
3. Les pages, bouton par bouton {#s3}
  - Combinaisons de boutons
  - Aide-mémoire du thème
4. Jouer {#s4}
  - Les patterns
  - Aide-mémoire des patterns
  - Tout copier-coller
  - Aide-mémoire du copier-coller
  - Aléatoire et alter
  - Aide-mémoire de l'aléatoire et de l'alter
  - Mode d'enregistrement et séquenceur
  - Song mode
  - Aide-mémoire du mode song
5. Presets et sauvegarde {#s5}
  - Sauvegarder
  - Aide-mémoire de la sauvegarde
6. Lumières, MIDI et USB {#s6}
  - Control changes (CC)
7. Installer, sauvegarder, récupérer {#s7}
8. L'engine {#s8}
  - Recettes de sons
9. Crédits {#s9}

---

**Comment lire les tableaux de pages.** Chaque bouton a un tableau, avec une ligne par page. Le texte normal est ce que fait la commande seule. {r:Rouge} est ce qu'elle fait avec **FUNC** maintenue, {o:orange} est ce qu'elle fait avec **FILL** maintenue (à la manière du Digitakt).

**Ce qui marche sur toutes les pages** (les tableaux suivants ne le répètent pas) :

| Touches | Ce qu'elles font |
|---|---|
| Touche noire 1 à 8 | Sélectionne la track et la joue (aussi pendant la lecture). |
| Touche blanche 1 à 16 | Les steps : un appui = trig activé, un autre appui = désactivé. Un pattern a jusqu'à 64 steps, affichés 16 par 16. |
| Touche blanche maintenue + ACCENT / FILL | Ce step reçoit un accent / un fill (encore une fois = retiré). |
| ACCENT ou FILL maintenu | Les trigs de la track qui portent cet accent / fill clignotent sur les touches blanches (les autres trigs restent allumés). |
| {r:FUNC + touche noire 1 à 8} / {o:FILL + touche noire 1 à 8} | Coupe la track (mute) / la met seule (solo) (encore une fois = retour). |
| {r:FUNC + touche blanche} | Change de pattern (pendant la lecture : à la fin de la mesure). |
| {r:FUNC + ACCENT} / {r:FUNC + FILL} / {r:FUNC + PLAY} | Copie le pattern / le colle (demande PASTE PATTERN?) / l'efface (demande CLEAR PATTERN?). OCT+ = oui, OCT- = non. |
| {r:FUNC + touche noire 1 à 8 maintenue, puis ACCENT / FILL / PLAY} | Copie le son de cette track / le colle / efface le pattern de cette track (demande confirmation). |
| {r:FUNC + SEQ} | Song mode activé / désactivé (demande confirmation). |
| {r:FUNC + SELECT} | Banque de patterns 1 / 2 (patterns 1-16 / 17-32). Bêta. |
| {r:FUNC + ARP} | Efface le morceau (demande confirmation). |
| {r:FUNC + SAVE} / {r:FUNC + HOME} | Quick save dans l'emplacement chargé / renomme le projet. |
| {r:FUNC + REC} | QUANTIZED REC / UNQUANTIZED REC. |
| ENV + un knob | Ce knob revient à sa valeur par défaut. |
| GLO + ACCENT / GLO + FILL | Undo / redo (sur toutes les pages). |
| REC + PLAY, puis touches et knobs | Enregistrement en direct : les touches noires 1 à 8 écrivent des trigs, les knobs écrivent de l'automation (3 knobs par track). |
| PLAY | Lance et arrête le pattern. |
| OCT- / OCT+ | La hauteur de la track une octave plus bas / plus haut. Dans une question : NO / YES. Sur l'écran SONG : OCT- supprime la ligne, OCT+ ajoute une ligne. |

Exceptions : sur PERFORM, la page des patterns et le mixer GLO, les touches noires sont des boutons de mute ; sur ARP, toutes les touches sont des touches de clavier. Elles sont toutes dans la liste suivante.

**Où les touches font autre chose.** Les touches du panneau (touches noires 1 à 8 = tracks, ACCENT, FILL, FUNC, touches blanches 1 à 16 = steps) et les raccourcis ci-dessus valent sur toutes les pages de ce manuel, sauf sur les pages de cette liste, où les touches ont une autre fonction :

| Page | Ce que les touches y font |
|---|---|
| **ARP** | Toutes les touches, blanches et noires, sont des touches de clavier qui jouent la voix sélectionnée. |
| **PERFORM, PATTERN** (SEQ, 2e appui), **MIXER GLO** | Les touches noires 1 à 8 sont des boutons de mute (des boutons de solo en mode SOLO), elles ne sélectionnent pas la track. Les touches blanches 1 à 16 choisissent le pattern suivant. FUNC et FILL, d'une simple touche, passent du mode MUTE au mode SOLO. |
| **SIDECHAIN** (SENDS, ALGORITHM à droite) | Les touches noires 1 à 8 choisissent quelles tracks le compresseur sidechain baisse. |
| **CHOKE** (EDIT, ALGORITHM à droite) | Les touches noires 1 à 8 choisissent quelles tracks sont dans le choke group. |
| **Écrans SONG et PATTERNS** (song mode) | Les touches blanches 1 à 16 écrivent un pattern dans la mesure. FILL efface la mesure. |
| **Mode copier-coller** (après FUNC + ACCENT) | Les touches blanches 1 à 16 sont les endroits où coller. |
| **FUNC maintenue** | Les touches blanches 1 à 16 sont les patterns 1 à 16 (les patterns 17 à 32 dans la banque 2, voir FUNC + SELECT) ; les touches s'allument là où un pattern ou une track a des notes. |

**Ce qui n'existe que sur certaines pages.**

| Page | Touches | Ce que ça fait |
|---|---|---|
| Pages de son : MIXER, SEL, ENV, LFO, EDIT, VELOCITY | Touche blanche maintenue + knob 1 à 4 | **P-lock** : ce step reçoit sa propre valeur du knob. Touche blanche maintenue + SAVE + le même knob le retire. Une track garde 3 knobs avec p-lock par pattern. |
| Toutes les pages sauf PERFORM, le mixer GLO, HOME, SONG, COMP et les listes | Touche blanche maintenue + SELECT | La **chance** de ce step : de 5 à 100 %, puis 1:2, 2:2, 1:3 ... 8:8. |
| ENV | OCT- / OCT+ | La fréquence de l'oscillator une octave plus bas / plus haut. |
| EDIT | {r:FUNC + knob 2}, {r:FUNC, appui sur EDIT}, EDIT ou LFO maintenu + {r:FUNC + ACCENT / FILL / PLAY} | Entre dans / sort du choke group ; DELETE AUTOMATION? ; copie / colle / réinitialise cette page de la track. |
| SEQ | Knobs, SELECT, ALGORITHM, {o:FILL + SEQ} | Voir le tableau SEQ au chapitre 3. |
| GLO > VELOCITY | {o:FILL + knob 4} ; touche noire 8 maintenue + knob 4 | Un nouveau son aléatoire pour TOUTES les tracks ; ALTER de toutes les tracks (une petite modification). |
| SEL | {r:FUNC + knob 4} ; une touche de track (noire 1 à 8) maintenue + knob 4 | Un nouveau son aléatoire pour la track sélectionnée ; ALTER de cette track (une petite modification). |
| GLOBAL (GLO > GLOBAL) | Knob 1 (ou HOME maintenu + SELECT) | Le tempo. |

### Liste complète des fonctions

Tout ce que FM1 Tonic sait faire, au même endroit. Le chapitre 3 explique comment.

**L'engine de son (8 voix)**

- 8 voix de synthétiseur de batterie ; chaque son est créé de zéro, sans samples.
- Oscillateur : sinus, triangle ou dent de scie, de 20 Hz à 20 kHz, avec attack et decay.
- Pitch mod : forme decay, sinus ou aléatoire, avec quantité et vitesse.
- Bruit : un filtre (passe-bas, passe-bande ou passe-haut) avec fréquence et Q, et une enveloppe de bruit (exponentielle, linéaire ou clap) avec attack et decay.
- Mix oscillateur / bruit, EQ (fréquence et gain) et distorsion.
- Accents de velocity qui changent le son : de combien la velocity bouge l'oscillateur, le bruit et le pitch mod.
- Par track : niveau, pan, low cut et high cut.
- Engine Enhanced ou Classic (Classic = seulement les réglages de base du son).
- Un son aléatoire pour une track ou pour les 8 à la fois ; l'aléatoire n'atteint jamais la distorsion maximale.
- ALTER : une petite modification d'un son (environ 6 % de chaque plage ; level, pan, sends et choix ne sont pas touchés), pour une track ou pour les 8 à la fois.
- Morph de son A / B : deux sons pour chaque track et un seul curseur qui fond les huit tracks entre les deux (le curseur est la barre A / B du header) ; une track peut être verrouillée sur A ou sur B.
- Groupes de choke (une charleston fermée coupe une ouverte).
- 13 Recettes de sons comme points de départ : kick, snare, closed hat, open hat, clap, tom, zap, rimshot, sub bass, conga, clave, synth keys, japan suspense.

**Effets**

- Trois effets en send, avec un send sur chaque track : reverb, delay et chorus.
- Reverb : decay, tonalité, low cut et niveau de retour.
- Delay : temps (avec valeurs de triolet et pointées), feedback, tonalité, usure de bande, low cut, niveau de retour et ping-pong.
- Chorus : un chorus large et plein, avec son propre send sur chaque track, montré avec des losanges bleus.
- Compresseur sidechain : une track d'entrée (par exemple le kick) baisse les tracks que vous choisissez ; seuil de 0 dB jusqu'à -INF ; indicateur de niveau en direct de la track d'entrée.
- Compresseur master avec attack, release, seuil et make-up, et une aiguille qui montre la réduction de gain.
- Low cut master.

**Performance**

- Page PERFORM : dry / wet de reverb et delay, low cut master et ALL FX activé / désactivé, le curseur SOUND MORPH, et le pattern en cours affiché sur un pad surélevé (ou comme un grand numéro : GLO > PERFORM LOOK).
- Maintenir SEQ (appui long) éteint en fondu tous les sons qui résonnent encore.
- Choisissez le pattern suivant avec les touches blanches pendant que le morceau joue.
- Mute et solo (plusieurs solos à la fois) sur PERFORM et sur le mixer ; le mode reste actif quand vous quittez la page.
- Copier et coller un pattern à la volée pendant qu'il joue.
- Jouez les voix avec les touches noires pendant que la séquence tourne.

**Mixer**

- Mixer master avec niveau et pan des 8 tracks, animation de frappe et repère rouge du pan au centre.

**Séquenceur**

- Séquenceur de 64 pas, 16 patterns par projet ; longueur fixe de 8, 16, 32 ou 64 pas, ou libre de 1 à 64.
- Banque de patterns 2 (patterns 17 à 32), en bêta : un projet sauvegardé ne garde encore que les patterns 1 à 16, donc les patterns 17 à 32 sont perdus quand vous sauvegardez et chargez.
- Mode song : mesures avec répétitions (x1 à x16 ou LOOP), éditées sur l'écran SONG.
- Accent (global +1 à +10 et par track), fill avec retrig (2x, 4x, 8x) et trig % (probabilité) sur chaque pas.
- Parameter lock et automation enregistrée, limités à 3 knobs par track dans chaque pattern.
- Enregistrement en direct, quantifié ou non quantifié ; quantification, swing (global ou par pattern) et tempo.
- Keyboard piano roll : jouez une track comme un clavier et enregistrez les notes dans les pas, affichées comme un piano roll.
- Copier, coller et effacer un pattern, le son d'une track ou les steps d'une track dans un pattern ; effacer tous les patterns ; annuler et rétablir.

**Projets et presets**

- 30 emplacements de projet (2 presets de démo et 28 à vous), avec sauvegarde automatique et sauvegarde rapide.
- Noms de projet : générés ou tapés à la main.
- Sauvegarde et restauration depuis la page web.
- Presets `.mtpreset` dans les deux sens : chargez-les et exportez les vôtres.

**Écran et réglages**

- Thèmes de couleur, dont la skin Grigiotonic avec des knobs horizontaux et la skin sombre Nerotonic ; la couleur se choisit à part (SCREEN COLOUR : ROSSO, ARANCIO, GIALLO, VERDE, BLU, VIOLA) et vaut pour les deux.
- Boîte de valeur : un knob que vous tournez montre son nom et sa valeur dans une boîte (K1 et K2 dans la moitié basse de l'écran, K3 et K4 dans la moitié haute), la même boîte que celle des sliders. Avec GLO > ZOOM KNOB sur YES, le knob K3 ou K4 que vous tournez grandit aussi de 35 % là où il se trouve.
- PERFORM LOOK : le pattern sur des pads surélevés (par défaut) ou le grand numéro.
- Page Memory : à quel point la mémoire du projet est pleine.
- Indicateur de batterie et avertissement LOW BATTERY.
- LED 4/4, lumière des touches, volume de sortie NORMAL ou LOUD, audio USB.

**MIDI**

- Canal MIDI, notes out et clock out.
- Control changes : 27 paramètres de son (dont CC 114 = send du chorus), par track choisie ou par canal MIDI, et CC 115 = le curseur A / B.
- Panneau distant : jouez les touches du FM-1, appuyez sur ses 14 boutons et tournez ses knobs depuis un clavier MIDI externe, une groovebox ou un contrôleur à pads (Arturia BeatStep Pro).


## 2. Chemin du signal

![L'engine du FM1 TONIC : chacune des 8 tracks a un modulateur de pitch et un oscillator, un filtre de noise et un envelope de noise, un mix, une distorsion et un EQ, puis les cuts, le level et le pan ; les 8 tracks passent par le sidechain, le low cut master et le compresseur jusqu'au volume master ; reverb, delay et chorus sont des effets en send](img/fm1-engine.svg "Tout le chemin du signal. Le petit mot dans chaque case est le bouton qui ouvre cette page.")

Chaque track fabrique son son de zéro avec l'engine de batterie du FM1 TONIC : un modulateur de pitch et un oscillator, un filtre et un envelope de noise, un mix, une distorsion et un EQ, puis les cuts, le level et le pan de la track ; les 8 tracks passent par le sidechain, le low cut master et le compresseur jusqu'à MASTER, avec reverb, delay et chorus en effets de send. Le chapitre 8 explique chaque réglage.

**Enhanced et classic.** GLO > settings > Tonic Engine est sur **enhanced** par défaut. En **classic**, les extras du FM1 TONIC (les cuts de track, les sends, le sidechain) sont grisés et ne font rien, si bien que le son n'utilise que les réglages qu'un fichier `.mtpreset` peut porter. Leurs valeurs sont conservées et reviennent avec enhanced. Level et pan restent disponibles en classic. Le mode est global, il n'est pas enregistré dans un preset.

## 3. Les pages, bouton par bouton

Une page avec des valeurs de **track** (knobs 1 à 4 des pages de son) appartient à la track sélectionnée : changez de track avec une touche noire 1 à 8 et les valeurs changent. EDIT ou LFO maintenu + {r:FUNC + ACCENT / FILL / PLAY} copie, colle et remet à zéro **cette page** de la track (pages de track uniquement).

**On revient là où on était.** Chaque bouton qui a plusieurs pages (FX, HOME, GLO, SEQ, EDIT) se souvient de la page où vous étiez. Allez sur la page d'un autre bouton, puis appuyez de nouveau sur celui-ci, d'où que vous soyez : vous revenez à la page que vous aviez quittée, avec son écran SIDECHAIN ou CHOKE s'il était ouvert.

### FX

Appui = MIXER → SENDS → MIXER. Maintien (une demi-seconde) = REVERB. Depuis la page d'un autre bouton, FX revient à la dernière page FX que vous avez quittée.

| Page | Knob 1 · 2 · 3 · 4 | Aussi sur cette page |
|---|---|---|
| **MIXER** (1er appui) | mix OSC / NOISE · EQ FREQ (20 Hz-20 kHz) · DIST · EQ GAIN (64 = plat) | Touche blanche maintenue + knob : p-lock. SAVE + knob : oublie ce lock ou ce motion. |
| **SENDS** | REVERB SEND · DELAY SEND · CHORUS SEND · SIDECHAIN THRESHOLD (en dB, comme celui d'un compresseur : tout à droite = 0.0 dB = le sidechain ne fait rien, vers la gauche il descend jusqu'à -59 dB, et le dernier cran à gauche est -INF ; le tourner ouvre l'écran SIDECHAIN) | ALGORITHM à droite : aussi l'écran SIDECHAIN (ci-dessous), où vous choisissez l'input. Les sends fonctionnent quoi que disent le D/W de PERFORM et ALL FX. Le send du chorus montre des losanges bleus qui sortent de derrière celui du milieu quand vous le montez. |
| **SIDECHAIN** (SENDS, ALGORITHM à droite) | THRESHOLD · INPUT (track 1 à 8) | Touches noires 1 à 8 : bleu = baissée par le sidechain, gris = non, violet = l'input. L'input ne peut pas être baissé. Rien n'est baissé tant que vous ne choisissez pas. La barre bleue à côté du threshold est le niveau en direct de la track d'input (un petit repère garde le pic) ; la barre violette à droite montre de combien le sidechain baisse maintenant. ALGORITHM à gauche ou HOME : retour. |
| **REVERB** (maintenir FX) | DECAY · TONE | ALGORITHM à droite : REVERB 2. |
| **REVERB 2** | LOW CUT (de ce qui entre dans le reverb) · RETURN (niveau dans le mix) | ALGORITHM à gauche : retour. |
| **DELAY** (maintenir HOME aussi) | TIME (1/32 ... 1/2, avec triolets T et valeurs pointées) · FEEDBACK · TONE · TAPE (premier huitième = numérique propre, ensuite bande avec plus d'usure) | ALGORITHM à droite : DELAY 2. |
| **DELAY 2** | LOW CUT · RETURN · PING-PONG (off / on) | ALGORITHM à gauche : retour. |

Le sidechain est un compresseur avec une entrée latérale : il écoute la track d'input et baisse les tracks choisies tant que l'input est plus fort que le threshold (fixes : ratio 4:1, soft knee, attack 1 ms, release 30 ms). Un long kick les baisse longtemps ; un input en mute ne baisse rien ; les sends des tracks sont aussi baissés. Un kick normal commence à les baisser vers -10 dB et fortement à partir de -25 dB vers le bas, donc presque tout le travail se fait dans les trois quarts gauches du knob ; à -INF tout ce que joue l'input les baisse autant que le compresseur le peut. Un point rouge indique une track baissée par le sidechain, un point violet l'input ; le point suit la vraie réduction de gain (avec le knob tout à droite rien n'est baissé et le point reste sombre). Un seul sidechain pour toutes les tracks, enregistré avec le preset (un preset fait avec une version plus ancienne garde ses nombres mais sonne autrement : l'ancienne valeur était une profondeur, c'est maintenant un threshold).

### HOME

Appui = MIXER 2 → PERFORM → MIXER 2. Maintien = DELAY.

| Page | Knob 1 · 2 · 3 · 4 | Aussi sur cette page |
|---|---|---|
| **MIXER 2** | LEVEL · PAN · LOW CUT (20-663 Hz, jamais coupé) · HIGH CUT (de 20 kHz jusqu'à 1 kHz) | Les deux cuts sont grisés en classic. |
| **PERFORM** (2e appui) | REVERB D/W · DELAY D/W (0-100 %, 0 à l'allumage) · MASTER LOW CUT (20-663 Hz) · ALL FX (à droite activé, à gauche désactivé) | Le pattern en cours de lecture apparaît sur un pad bleu surélevé (P1). Quand un pattern est en attente, le pad glisse vers la gauche et un pad violet avec le pattern suivant clignote à droite (avec GLO > PERFORM LOOK = NUMBER on voit à la place le grand numéro, et une boîte violette qui dit PATTERN n). Le curseur SOUND MORPH est sous le pattern, au-dessus des knobs. ALGORITHM : déplace le curseur SOUND MORPH (la barre A / B) par grands pas ; ACCENT + ALGORITHM : par pas fins. SELECT : passe à REVERB et DELAY (il ne déplace pas le curseur). Touches noires 1 à 8 : mute. Touches blanches 1 à 16 : pattern suivant (en mode song elles ne font rien : c'est la song qui décide, et la boîte violette montre la mesure suivante de la song). {r:FUNC tap} : mode MUTE, ou unmute de tout. {o:FILL tap} : mode SOLO, ou efface tous les solos. Pas de p-locks. |

ALL FX désactivé coupe les deux sends D/W de PERFORM et le low cut master ; les sends propres des tracks continuent de fonctionner. Les mutes et les solos sont partagés par PERFORM, la page des patterns et le mixer GLO ; les solos ne sont pas enregistrés et se terminent au chargement d'un preset. Le mode choisi (MUTE ou SOLO) reste quand on quitte la page et qu'on revient. Sur les touches noires une track en mute clignote et une track en solo clignote plus vite ; la touche blanche du pattern en cours clignote lentement ; les touches ne clignotent pas à chaque coup sur PERFORM, sur la page des patterns et sur le mixer GLO. Les pages d'effets sont globales (toutes les tracks les partagent) : sur REVERB, DELAY, REVERB 2 et DELAY 2 SELECT parcourt les quatre ; sur PERFORM SELECT passe à REVERB et ALGORITHM déplace le curseur SOUND MORPH.

### SEL, ENV, LFO, EDIT (les pages de voix)

Ce sont quatre pages de track : les p-locks et la chance y fonctionnent.

| Bouton | Knob 1 · 2 · 3 · 4 | Aussi sur cette page |
|---|---|---|
| **SEL** PITCH MOD | SHAPE (DECAY, SINE, RANDOM) · AMOUNT (64 = aucun) · RATE · RANDOM | FUNC + knob 4 (le bouton violet) : la track sélectionnée reçoit un nouveau son aléatoire (les 21 réglages de son seulement ; l'aléatoire n'atteint jamais la distorsion maximale, et plus le niveau de la track est au-dessus de son défaut plus ce plafond baisse (1 pour 1) ; à la main on peut toujours tourner jusqu'au bout). Le knob 4 seul n'affiche qu'un rappel. **ALTER** : maintenez une touche de track (touches noires 1 à 8) et tournez le knob 4 : une petite modification du son de cette track (environ 6 % de chaque plage ; level, pan, sends et choix restent). Tant que vous tenez la touche, le bouton violet dit ALTR au lieu de RNDM. Séquenceur arrêté, vous entendez le son altéré, comme avec l'aléatoire simple ; pendant que le pattern joue, vous l'entendez dans le pattern. |
| **ENV** OSCILLATOR | WAVE (SINE, TRI, SAW) · FREQUENCY (20 Hz-20 kHz) · ATTACK · DECAY | OCT- / OCT+ déplacent la fréquence d'une octave. |
| **LFO** NOISE FILTER | MODE (low pass, band pass, high pass) · FREQUENCY · Q · - | |
| **EDIT** NOISE ENVELOPE | MODE (EXP, LIN, CLAP) · bouton CHOKE · ATTACK · DECAY | {r:FUNC + knob 2 à droite} : la track rejoint le choke group ; à gauche : elle le quitte. Le knob 2 seul n'affiche qu'un message. ALGORITHM à droite : l'écran CHOKE. {r:FUNC, tap sur EDIT} : DELETE AUTOMATION? (OCT+ oui, OCT- non). |
| **CHOKE** (EDIT, ALGORITHM à droite) | - | Touches noires 1 à 8 : bleu = dans le groupe. Un coup d'une track du groupe arrête aussitôt les autres, comme un hi-hat fermé arrête un hi-hat ouvert. ALGORITHM à gauche : retour. Enregistré avec le preset. |

DELETE AUTOMATION supprime les p-locks et le motion enregistré de la track sélectionnée dans le pattern en cours de lecture (les autres tracks, les autres patterns et les chances restent ; l'undo fonctionne). Maintenir FUNC + EDIT puis appuyer sur ACCENT, FILL ou PLAY, c'est la copie de page, pas une suppression.

### GLO

Appui = VELOCITY → MIXER → COMP → GLOBAL → SETTINGS → VELOCITY (MEMORY: ALGORITHM right on GLOBAL).

| Page | Knob 1 · 2 · 3 · 4 | Aussi sur cette page |
|---|---|---|
| **VELOCITY** | OSC · NOISE · PITCH MOD (de combien la velocity déplace chacun) · RANDOM ALL | {r:FILL + knob 4} : un nouveau son aléatoire pour les 8 tracks, aussi sûr que l'aléatoire d'une track (le niveau et le pan restent, la distorsion n'atteint jamais le maximum). Le knob 4 seul n'affiche qu'un rappel. Pas d'annulation. Page de track : les p-locks fonctionnent. Le bouton RANDOM ALL est un losange (le RANDOM simple de SEL est rond), pour ne pas les confondre. **ALTER ALL** : maintenez la touche noire 8 (track 8) et tournez le knob 4 : une petite modification des 8 sons (le bouton dit ALTR, et rien ne joue). |
| **MIXER** | LEVEL des quatre tracks affichées | Huit grands sliders ; SELECT passe des tracks 1 à 4 aux tracks 5 à 8 et, comme le dit l'indication bleue à l'écran, alterne level / pan (pan au centre = rouge). Un coup allume son slider. Les touches sont celles de PERFORM : {r:FUNC touche} : mode MUTE, ou tout démuter ; {o:FILL touche} : mode SOLO, ou effacer tous les solos ; les touches noires 1 à 8 mettent cette track en mute (mode MUTE) ou en solo (mode SOLO), et une track que le solo fait taire est grise ; touches blanches 1 à 16 : pattern suivant (pas en mode song). Un point rouge sous un slider = baissée par le sidechain, violet = input du sidechain. |
| **COMP** | ATTACK · RELEASE · THRESHOLD · MAKE-UP | Compresseur master, ratio 4:1, une aiguille montre la réduction de gain. Par défaut : rien n'est compressé (0.0 dB / 0.0 dB). Conservé uniquement par SAVE. |
| **GLOBAL** (GLO, after COMP) | TEMPO · QUANTIZATION (1/8 ... 1/32) · FILL RATE (2x, 4x, 8x) | ALGORITHM à droite : la page MEMORY. GLO encore : la liste SETTINGS. Le TEMPO est le grand nombre sur un pad surélevé au milieu de la page. Le knob 4 n'est pas utilisé. SWING n'est plus sur cette page : il est sur SEQ (knob 4), une seule valeur pour tous les patterns (sauf si le réglage SWING est PER PATTERN). |
| **MEMORY** (GLOBAL, ALGORITHM right) | - | Une batterie montre à quel point la mémoire du projet est pleine (patterns, song, motion, notes ARP). Violet à partir de 90 %, FULL à 100 % : une sauvegarde est alors refusée. ALGORITHM à gauche : retour à GLOBAL. GLO encore : la liste SETTINGS. |
| **SETTINGS** | liste (SELECT déplace) | Lignes : clock out, notes out, canal MIDI Tonic, niveau de sortie, USB audio, key light, 4/4 LED, thème de couleur (GRIGIOTONIC ou NEROTONIC), screen colour, perform look (squares / number), zoom knob, Tonic Engine, name projects, swing, save, autosave, clear pattern, factory reset, performance, cores, about, battery. Les moins évidentes sont expliquées juste en dessous. Les changements sont conservés tout seuls environ une seconde et demie après que vous avez cessé de toucher (le sequencer doit être arrêté). |

L'aléatoire et l'alter sont expliqués en entier, avec un aide-mémoire, au chapitre 4 (Aléatoire et alter).

#### Réglages GLO : les moins évidents

Les réglages sont dans la liste GLO (SELECT monte et descend, ALGORITHM change la valeur). Les valeurs par défaut sont en gras.

| Réglage | Choix | Ce qu'il fait |
|---|---|---|
| **OUTPUT** | NORMAL / **LOUD** | LOUD (le réglage d'usine) rend les sorties du FM-1 plus fortes de 6 dB (la pleine échelle du codec) et ajoute encore 6 dB de gain avant le limiter master, qui empêche les crêtes de saturer (avec LIMIT sur ON). NORMAL garde 6 dB de marge : utilisez-le si le son est trop fort, et surveillez le compresseur et le limiter. |
| **USB AUDIO** | **FOLLOWS KNOB** / FULL | FOLLOWS KNOB : l'ordinateur reçoit ce qu'entend le casque, après le knob MASTER. FULL : l'ordinateur reçoit toujours le niveau plein, et MASTER ne change que les sorties propres du FM-1 (haut-parleur, casque, line out). Utilisez FULL pour enregistrer à plein niveau tout en écoutant doucement. |
| **GLOBAL ACCENT** | **+3**, de +1 à +10 | La force de l'accent de la ligne d'accent TOTAL (la track AC sur SEQ) : +10 = complet (chaque track qui joue sur ce pas va à la velocity maximale), +3 = trois dixièmes du renfort par rapport à un pas normal, +1 = un dixième. L'accent propre d'une track reste complet. Enregistré avec le projet. |
| **4/4 LED** | OFF / **ON** | ON (le réglage d'usine) : les touches blanches 1, 5, 9 et 13 brillent faiblement pour marquer les quatre temps de la mesure (pas sur PERFORM). |
| **PERFORM LOOK** | **SQUARES** / NUMBER | SQUARES (par défaut, aussi pour les anciens projets) : sur la page PERFORM et sur la page des patterns (SEQ, 2e appui) le pattern est un pad bleu surélevé (P1) ; quand vous mettez un autre pattern en attente le pad glisse vers la gauche et un pad violet avec le pattern suivant clignote à droite. NUMBER : le grand numéro du pattern et une boîte violette qui dit PATTERN n. |
| **ZOOM KNOB** | **YES** / NO | YES (le réglage d'usine, aussi pour les anciens projets) : le knob que vous tournez sur K3 ou K4 grandit de 35 % là où il se trouve, et le knob pan tourné du GLOBAL MIXER grandit aussi de 90 %. NO : les knobs gardent leur taille. La boîte de valeur s'affiche dans les deux cas. Les knobs K1 et K2 sont sous la boîte de valeur (moitié basse), donc seuls K3 et K4 montrent la croissance. |
| **NAME PROJECTS** | **GENERATE** / MANUAL | GENERATE invente le nom d'un projet enregistré (ALGORITHM = un autre). MANUAL : l'écran de nom est un éditeur de lettres (voir chapitre 5). |
| **SWING** | **GLOBAL** / PER PATTERN | GLOBAL (le réglage d'usine) : un seul swing pour tous les patterns ; tourner SWING sur SEQ ou sur GLOBAL le règle pour tous les patterns. PER PATTERN : chaque pattern garde son propre swing et le knob ne change que le pattern qui joue. En passant à GLOBAL, le swing du pattern qui joue est copié sur tous ; un ancien projet aux swings différents se charge avec le swing du pattern 1 pour tous. |
| **TONIC ENGINE** | **ENHANCED** / CLASSIC | CLASSIC grise et rend silencieux les extras du FM1 TONIC (cuts de track, sends, sidechain) pour que le son n'utilise que les réglages qu'un fichier `.mtpreset` peut porter (chapitres 2 et 8). |
| **2ND CORE** | **ON** / OFF | La puce du FM-1 a deux cores et Tonic se partage entre eux le rendu du son. Effet au prochain allumage. Si le FM-1 plante un jour avec deux cores, il se met tout seul sur OFF ; remettez ON ici. |
| **THEME** | **GRIGIOTONIC** / NEROTONIC | La skin : GRIGIOTONIC est la gris clair, NEROTONIC la sombre (fond noir, mots blancs). |
| **SCREEN COLOUR** | ROSSO / ARANCIO / GIALLO / VERDE / **BLU** / VIOLA | La couleur de lumière de la skin, pour GRIGIOTONIC et NEROTONIC : rouge, orange, jaune, vert, bleu (par défaut) ou violet. Chaque skin accepte chaque couleur. |

#### Aide-mémoire du thème

| BOUTONS | CE QUE ÇA FAIT |
|---|---|
| {r:GLO} x5 | liste des réglages |
| {r:SELECT} | aller à THEME |
| {r:ALGORITHM} | choisir la skin |

### SEQ et ARP

| Page | Knob 1 · 2 · 3 · 4 | Aussi sur cette page |
|---|---|---|
| **SEQ** (1er appui) | FIXED LEN (8, 16, 32, 64) · AUTOSCROLL · FREE LEN (1 à 64) · SWING | Touches blanches : les steps. SEQ et ARP montrent un grand chip TRACK avec la track sélectionnée (la page des patterns, SEQ 2e appui, n'en a pas) ; pendant l'enregistrement, un point rouge et REC s'y trouvent. ALGORITHM : les pages de steps (16 à la fois ; seulement avec AUTOSCROLL off, avec AUTOSCROLL on il ne fait rien ici) : la page (1-16, 17-32 ...) s'affiche en grand sur le troisième knob un instant, puis le knob redevient FREE LEN. La page ne reste jamais sur des steps qui n'existent pas : si la boucle devient plus courte que la page où vous étiez, elle revient à la dernière page que la longueur a. SELECT : la track (1 à 8, puis AC = l'accent global). Maintenir un step + ACCENT / FILL : flags (accent = bleu foncé, fill = jaune, les deux = vert). {r:FUNC + SEQ} : mode song on / off (confirmer avec OCT+). {o:FILL + SEQ} : l'écran SONG. **Maintenir SEQ** (environ 0,6 s) : tous les sons qui résonnent encore s'éteignent, le séquenceur s'arrête, la page ne change pas. |
| **PATTERN** (SEQ, 2e appui) | SONG ON / OFF | Touches noires 1 à 8 : mute, touches blanches 1 à 16 : choisissent le pattern suivant (pas en mode song). Touche éteinte = pattern vide, faible lumière = a des notes, clignotement lent = l'actuel, clignotement rapide = le suivant (cued). {r:FUNC tap} et {o:FILL tap} comme sur PERFORM. SEQ encore : retour. |
| **ARP** | FIXED LEN · AUTOSCROLL · PAGE (1-16, 17-32 ...) · OCTAVE (-3 à +3 ; aussi OCT- / OCT+) | L'écran SEQ, mais chaque touche (blanche et noire) joue la voix sélectionnée comme un clavier. Les touches de do (faibles) jouent le pitch propre de la voix à l'octave 0. SELECT : la voix (1 à 8). ALGORITHM : les pages de steps (AUTOSCROLL off), affichées sur le troisième knob. AUTOSCROLL est le même réglage que sur SEQ. Avec REC + PLAY chaque touche enregistre le coup et sa note (patterns 1 à 16) ; la durée de la note n'est pas enregistrée, une note enregistrée joue avec la longueur propre du son. SEQ : retour. {r:FUNC + ARP} : supprime la song (DELETE SONG?). |

Allonger un pattern copie ce qui s'y trouve dans la nouvelle partie (de 8 à 16 copie les steps 1 à 8 dans 9 à 16) ; le raccourcir ne fait que le raccourcir.

### PLAY, REC, SAVE

| Bouton | Ce qu'il fait |
|---|---|
| **PLAY** | Lecture et arrêt. PLAY ne fait que démarrer et arrêter. {r:FUNC + PLAY} : efface le pattern (il demande) ; maintenu 1 seconde, CLEAR PATTERN? devient CLEAR ALL PATTERNS? (après YES le séquenceur va au pattern 1). |
| **REC** | REC puis PLAY : enregistrement en direct. Chaque touche noire 1 à 8 écrit un trig de sa track au step le plus proche ; chaque knob de son que vous tournez est enregistré comme automation. Pas sur PERFORM ni sur la page pattern. {r:FUNC + REC} : QUANTIZED REC (par défaut) / UNQUANTIZED REC (le coup garde son timing exact, à l'intérieur du step) ; pendant la lecture, il active aussi l'enregistrement. |
| **SAVE** | Voir chapitre 5. {r:FUNC + SAVE} : sauvegarde rapide. {r:FUNC + HOME} : renommer. |

### Combinaisons de boutons

Toutes les combinaisons de boutons et de touches, groupées par le bouton que vous maintenez en premier. Touche noire 9 = ACCENT, 10 = FILL, 11 = FUNC. {r:Rouge} = FUNC maintenu, {o:orange} = FILL maintenu. La dernière colonne dit où cela marche. **« Toutes les pages » veut dire toutes les pages sauf ARP et PERFORM** : sur ARP, FUNC, ACCENT et FILL sont des touches de clavier, et sur PERFORM FUNC et FILL sont les touches des modes MUTE et SOLO, donc leurs combinaisons n'y marchent pas. La seule exception est FUNC + PLAY (efface le pattern), qui marche aussi sur ARP avec la touche noire 11 maintenue. GLO + ACCENT / FILL et les combinaisons faites seulement de boutons et de knobs (HOME + SELECT, ENV + un knob ...) marchent.

**FUNC maintenu (touche noire 11)**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| {r:FUNC + touche noire 1 à 8} | Coupe la track (encore une fois = retour). Agit quand vous relâchez la touche. | Toutes les pages |
| {r:FUNC + touche blanche 1 à 16} | Change de pattern (pendant la lecture : à la fin de la mesure). | Toutes les pages ; pas sur l'écran SONG ni en song mode (le morceau décide) |
| {r:FUNC + ACCENT} | Copie le pattern. L'écran affiche PRESS PATTERN TO PASTE / PRESS SEQ TO EXIT, chaque touche de pattern clignote (un pattern vide plus faiblement) et SEQ clignote : appuyez sur une touche de pattern et la copie y est collée, ce pattern devient le pattern courant. Tapez FUNC seul avant de choisir pour rester dans le mode et coller plusieurs fois. SEQ quitte le mode et ouvre la page du sequencer ; {r:FUNC + ACCENT} encore une fois ou tout autre bouton le quitte aussi. | Toutes les pages |
| {r:FUNC + FILL} | Colle le pattern copié quand vous relâchez FILL. Demande PASTE PATTERN? (OCT+ = oui, OCT- = non). | Toutes les pages |
| {r:FUNC + FILL maintenu + touche blanche} | Colle aussitôt le pattern copié dans cet emplacement (sans question). | Toutes les pages |
| {r:FUNC + PLAY} | Efface le pattern (demande CLEAR PATTERN?). Ne lance pas la musique. Maintenu 1 seconde, il devient CLEAR ALL PATTERNS? (OCT+ = oui ; après YES le séquenceur va au pattern 1). | Toutes les pages, ARP aussi (là, maintenez la touche noire 11, une touche de piano sur ARP : PLAY ne lance / n'arrête rien tant qu'elle est maintenue) |
| {r:FUNC + touche noire 1 à 8 maintenue, puis ACCENT} | Copie le son de cette track (pas ses steps). | Toutes les pages |
| {r:FUNC + ACCENT} maintenu, une touche noire 1 à 8 maintenue, puis une touche blanche | Copie seulement cette track de ce pattern (l'écran dit, par exemple, T3 P5 COPIED) et lance le mode copier-coller : les touches blanches clignotent et l'écran dit PRESS PATTERN TO PASTE. Une touche blanche colle ensuite seulement cette track (steps, accents, fills, décalages en retard, notes, mouvement et chance) dans ce pattern ; les autres tracks du pattern restent. | Toutes les pages |
| {r:FUNC + touche noire 1 à 8 maintenue, puis FILL} | Colle le son copié dans cette track (mute, volume et pan aussi ; la track n'est pas coupée pour autant). Pas de question. | Toutes les pages |
| {r:FUNC + touche noire 1 à 8 maintenue, puis PLAY} | Efface le pattern de cette track (demande CLEAR TRACK PATTERN?). | Toutes les pages |
| {r:FUNC + EDIT ou LFO maintenu, puis ACCENT} | Copie cette page de la track sélectionnée (seulement ses paramètres). | Pages qui ont des paramètres de track (pas GLO, HOME, SEQ) |
| {r:FUNC + EDIT ou LFO maintenu, puis FILL} | La colle dans la track sélectionnée, sur la même page. | Pages qui ont des paramètres de track (pas GLO, HOME, SEQ) |
| {r:FUNC + EDIT ou LFO maintenu, puis PLAY} | Remet cette page de la track à ses valeurs d'allumage. Pas de question ; l'undo l'annule. | Pages qui ont des paramètres de track (pas GLO, HOME, SEQ) |
| {r:FUNC + EDIT}, tapé seul | DELETE AUTOMATION? : supprime les p-locks et le motion enregistré de la track sélectionnée dans le pattern en cours de lecture (demande confirmation). | Toutes les pages |
| {r:FUNC + SEQ} | Song mode activé / désactivé (demande confirmation : OCT+ = oui). | Toutes les pages |
| {r:FUNC + SELECT (tourner à droite / à gauche)} | Change les patterns que les touches blanches atteignent : droite = banque 2 (patterns 17-32), gauche = banque 1 (patterns 1-16). La barre du haut dit PATTERN BANK 1 / 2, en rouge dans la banque 2. Bêta : un projet enregistré ne garde encore que les patterns 1-16, donc les patterns 17-32 sont perdus à l'enregistrement et au chargement. | SEQ, ARP, SONG, HOME |
| {r:FUNC + ARP} | DELETE SONG? : supprime tout le morceau et quitte le song mode (demande confirmation). | Toutes les pages |
| {r:FUNC + HOME} | Renomme le projet et le sauvegarde au même endroit. | Toutes les pages |
| {r:FUNC + SAVE} | Quick save dans l'emplacement chargé. Pas de question. | Toutes les pages |
| {r:FUNC + REC} | Alterne QUANTIZED REC / UNQUANTIZED REC. Pendant la lecture, il active aussi l'enregistrement. | Toutes les pages |
| {r:FUNC + OCT- / OCT+} | Rien. | |
| {r:FUNC + knob 2 (tourné à droite / à gauche)} | La track sélectionnée rejoint / quitte le choke group. | Seulement EDIT, page NOISE ENVELOPE |
| {r:FUNC + knob 4} | Un nouveau son aléatoire pour la track sélectionnée. | Seulement SEL (PITCH MOD) |

**FILL maintenu (touche noire 10)**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| {o:FILL + touche noire 1 à 8} | Met cette track seule (solo) (une autre touche déplace le solo, la même touche le termine). | Toutes les pages |
| {o:FILL + SEQ} | Retour à l'écran SONG depuis n'importe quelle page (en song mode ; sinon NOT IN SONG MODE). | Toutes les pages |
| {o:FILL}, appuyé puis relâché seul | Efface la mesure sous le curseur (sans question). | Seulement l'écran SONG |
| {o:FILL} + une touche blanche maintenue (ou FILL d'abord, puis les touches blanches) | Ce step reçoit un fill (la track joue 2x, 4x ou 8x dessus) ; encore une fois = désactivé. | Pages où les touches blanches sont des steps |
| {o:FILL} maintenu | Les trigs de la track sélectionnée qui portent un fill clignotent sur les touches blanches (les autres trigs restent allumés). | Pages où les touches blanches sont des steps |
| {o:FILL + knob 4} | Un nouveau son aléatoire pour TOUTES les tracks. | Seulement GLO > VELOCITY |
| {r:FUNC + FILL} | Coller. Voir la liste FUNC ci-dessus. | |

**ACCENT maintenu (touche noire 9)**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| Touche blanche maintenue + ACCENT (ou ACCENT d'abord, puis les touches blanches) | Ce step reçoit un accent (fort) ; encore une fois = désactivé. | Pages où les touches blanches sont des steps |
| ACCENT maintenu | Les trigs de la track sélectionnée qui portent un accent clignotent sur les touches blanches (les autres trigs restent allumés). | Pages où les touches blanches sont des steps |
| {r:FUNC + ACCENT} | Copier. Voir la liste FUNC ci-dessus. | |

**GLO maintenu**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| GLO + ACCENT | Undo. | Toutes les pages, ARP aussi |
| GLO + FILL | Redo. | Toutes les pages, ARP aussi |

**HOME maintenu**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| HOME + SELECT | Le tempo. | Toutes les pages |
| HOME maintenu seul (une demi-seconde) | La page DELAY. | Toutes les pages |
| HOME + touche blanche | Rien. | |

**FX maintenu**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| FX maintenu seul (une demi-seconde) | La page REVERB. | Toutes les pages |

**ENV maintenu**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| ENV + un knob | Ce knob revient à sa valeur d'allumage. | Pages avec des knobs |
| ENV + touche blanche | L'accent de ce step activé / désactivé. | Pages où les touches blanches sont des steps |
| ENV + touche noire 1 à 8 | Joue cette track fort. En enregistrement : le step reçoit un accent. | Toutes les pages |

**SAVE maintenu**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| SAVE + un knob | Le motion enregistré de ce knob est oublié. | Pages avec des knobs |
| Touche blanche maintenue + SAVE + le même knob | Retire le p-lock de ce knob pour ce step. | Pages de son |

**Une touche blanche maintenue (un step)**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| Touche blanche maintenue + knob 1 à 4 | **P-lock** : ce step reçoit sa propre valeur du knob (3 knobs verrouillés par track et par pattern). | Pages de son : MIXER, SEL, ENV, LFO, EDIT, VELOCITY |
| Touche blanche maintenue + SELECT | La chance de ce step : de 5 à 100 %, puis 1:2, 2:2, 1:3 ... 8:8. | Toutes les pages sauf PERFORM, le mixer GLO, HOME, SONG, COMP et les listes |
| Touche blanche maintenue + ACCENT / FILL | Flag d'accent / de fill. | Voir ACCENT et FILL ci-dessus |

**Une touche noire maintenue (touche de track 1 à 8)**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| Touche noire 1 à 8 maintenue + knob 4 | **ALTER** : une petite modification du son de cette track (le bouton dit ALTR au lieu de RNDM ; séquenceur arrêté, vous l'entendez). | Seulement SEL (PITCH MOD) |
| Touche noire 8 maintenue + knob 4 | **ALTER ALL** : une petite modification des 8 sons (silencieuse). | Seulement GLO > VELOCITY |

**Transport et divers**

| Touches | Ce qu'elles font | Où |
|---|---|---|
| REC + PLAY, puis touches et knobs | Enregistrement en direct : les touches noires 1 à 8 écrivent des trigs, les knobs écrivent de l'automation. | Pas sur PERFORM ni sur la page pattern |
| SEQ, maintenu (0,6 s) | Tous les sons qui résonnent encore s'éteignent, le séquenceur s'arrête (SOUNDS STOPPED). La page ne change pas. | Toutes les pages |
| ACCENT + ALGORITHM (tourner) | Le curseur du morph de son A / B, par pas fins (1 valeur par cran, plus vite si tu tournes vite). Sur PERFORM ALGORITHM seul le déplace par grands pas (4 valeurs par cran, jusqu'à 12 si tu tournes vite) et le son glisse entre eux ; sur la page pattern c'est SELECT seul. | Toutes les pages |
| OCT- / OCT+ | La hauteur de la track sélectionnée une octave plus bas / plus haut. Dans une question : NO / YES. Sur ARP : l'octave du clavier. Sur l'écran SONG : OCT- supprime la ligne, OCT+ ajoute une ligne. | Toutes les pages |
| Un bouton maintenu seul (environ une seconde) | Une carte dit ce que fait le bouton sur cette page, combinaisons comprises. | Tous les boutons sauf FX et HOME |

## 4. Jouer

- **Steps.** Choisissez une track, appuyez sur une touche blanche pour poser un step, appuyez encore pour l'enlever. **Accent** (fort) et **fill** (la track joue quatre fois pendant ce step) : maintenez la touche blanche et appuyez sur ACCENT et / ou FILL (encore une fois = flag retiré), ou maintenez d'abord ACCENT / FILL et appuyez sur des touches blanches.
- **Patterns.** {r:FUNC + touche blanche} change de pattern. {r:FUNC + ACCENT} copie, {r:FUNC + FILL} colle (maintenez FILL et appuyez sur une touche blanche pour coller à cet emplacement), {r:FUNC + PLAY} efface. Coller le pattern demande **PASTE PATTERN?** (OCT+ = oui, OCT- = non) et effacer demande CLEAR PATTERN?. Avec en plus une touche noire 1 à 8 maintenue, ils copient, collent et effacent cette track seulement ; coller le son d'une track ou une page, coller avec FILL et une touche blanche, et le mode copier-coller à la volée collent aussitôt, sans question.
- **Copier-coller à la volée.** Après {r:FUNC + ACCENT}, tout l'écran dit **PRESS PATTERN TO PASTE** et **PRESS SEQ TO EXIT** en grandes lettres bleues. Toutes les touches de pattern clignotent (un pattern avec des notes clignote fort, un pattern VIDE clignote plus doucement, celui qui est copié reste allumé) et le bouton **SEQ** clignote aussi. Appuyez sur une touche de pattern et la copie s'y colle, ce pattern devient l'actuel et le mode se termine. Pour coller à plusieurs endroits, **touchez FUNC seul** avant de choisir : le mode reste et le pattern actuel ne change pas. Pour quitter le mode, appuyez sur **SEQ** : cela ouvre la **page du séquenceur**, pas la page pattern (l'appui suivant sur SEQ redevient normal). N'importe quel autre bouton quitte aussi, tout comme {r:FUNC + ACCENT} de nouveau (l'écran dit COPY MODE OFF). Maintenir {r:FUNC + ACCENT} et appuyer sur une touche blanche = ce pattern est la copie. Pas disponible sur PERFORM ni sur la page pattern, où FUNC est le mode MUTE.
- **Morph de son A / B.** Un curseur fait passer toutes les tracks de leur son A à leur son B (ALGORITHM sur PERFORM, SELECT sur la page des patterns, ACCENT + ALGORITHM ailleurs) ; chaque track peut être verrouillée sur A ou sur B sur la page NOISE FILTER, knob 4. Voir *Morph de son A / B et verrouillage*.
- **Arrêter les sons.** Maintenez SEQ pendant environ une demi-seconde (appui long) et tous les sons qui résonnent encore s'éteignent d'un coup et le séquenceur s'arrête (SOUNDS STOPPED). La page ne change pas, et un appui court sur SEQ change de page comme avant. Cela vous évite un son long et fort. SEQ n'a donc plus de carte d'aide.
- **Alter.** Une petite modification d'un son : sur SEL maintenez une touche de track (touches noires 1 à 8) et tournez le knob 4, ou sur GLO > VELOCITY maintenez la touche noire 8 et tournez le knob 4 pour altérer les huit tracks.
- **Mute et solo.** {r:FUNC + touche noire 1 à 8} met en mute (encore = unmute). {o:FILL + touche noire 1 à 8} met cette track en solo (une autre touche déplace le solo, la même touche le termine). Les solos ne sont pas enregistrés et se terminent au chargement d'un preset. Pas sur ARP.
- **P-locks et chance.** Maintenez une touche blanche et tournez un knob sur une page de voix : ce step reçoit sa propre valeur, tous les autres steps gardent le son. Pendant la lecture, vous l'entendez la prochaine fois que le step revient. Pour en retirer un : maintenez le step, maintenez SAVE, tournez le même knob. Une track garde 3 knobs verrouillés par pattern (l'écran dit 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK, MOTION FULL quand il n'y a plus de place). Maintenez un step et tournez SELECT : sa chance, en descendant de 100 % par pas de 5 %, puis 1:2, 2:2, 1:3 ... 8:8. Pendant que vous tournez, la chance occupe tout l'écran (TRIG % et le step), en grand, pour la lire d'un coup d'œil.
- **Chaînes.** Un pattern peut avoir le flag de passer au suivant quand il se termine (après le pattern 8 vient le 1). Un flag ne compte que sur un pattern qui a des notes. Un preset avec des chaînes se charge en jouant à travers elles (SONG ON) ; le knob 1 de la page pattern de SEQ l'éteint et le pattern boucle.
- **Mode song.** {r:FUNC + SEQ}, confirmez avec OCT+ (OCT- = retour). S'il n'y a pas encore de song, l'écran PATTERNS s'ouvre : les touches blanches 1 à 16 ajoutent des patterns, OCT- (ou FUNC + une touche blanche) enlève le dernier, OCT+ est OK. PLAY joue une mesure par pattern, en boucle. Le même geste quitte le mode song. Sur l'**écran SONG** (une ligne par mesure) knob 1 = la mesure, knob 2 = son pattern, knob 3 = répétitions (x1 à x16, puis LOOP = jusqu'à l'arrêt) ; tourner ALGORITHM déplace la mesure comme le knob 1 ; les touches blanches écrivent un pattern dans la mesure sous le curseur et avancent (allumée = le pattern a des notes, éteinte = vide, celle de la mesure sous le curseur clignote) ; sur PERFORM une boîte violette qui clignote dit PATTERN n = le pattern que la song joue à la fin de cette mesure (les touches blanches ne font rien en mode song) ; OCT+ ajoute une ligne après le curseur ; OCT- ou FILL (pressé et relâché) supprime aussitôt la ligne (la dernière mesure supprimée = la song est supprimée et le mode song se termine). {r:FUNC + ARP} supprime toute la song.

### Les patterns

Un **pattern** est une boucle du séquenceur : jusqu'à 64 steps pour chacune des 8 tracks, avec leurs accents, fills, p-locks et mouvements de knobs enregistrés. La banque 1 contient les patterns 1 à 16 ; la banque 2 contient les patterns 17 à 32 (bêta : un projet enregistré ne garde encore que les patterns 1 à 16).

**Les touches de pattern.** Maintenez FUNC et les touches blanches 1 à 16 deviennent les patterns 1 à 16 (17 à 32 dans la banque 2). {r:FUNC + SELECT} tourné à droite ou à gauche change de banque ; la barre du haut dit PATTERN BANK 1 / 2, en rouge dans la banque 2. Sur la page des patterns (SEQ, 2e appui) les touches montrent les patterns : une touche éteinte est vide, une lumière faible a des notes, un clignotement lent est le pattern qui joue maintenant, un clignotement rapide est le suivant, qui attend la fin de la mesure.

**Changer de pattern.** Pendant que la musique joue, le nouveau pattern démarre à la fin de la mesure, donc la musique ne se coupe jamais. Sur PERFORM et sur la page des patterns, les touches blanches choisissent le pattern suivant sans FUNC. En song mode c'est la song qui décide et ces touches ne font rien.

**Copier, coller, effacer.** {r:FUNC + ACCENT} copie le pattern où vous êtes, {r:FUNC + FILL} colle la copie dedans (il demande d'abord), {r:FUNC + PLAY} l'efface (il demande d'abord) ; maintenez {r:FUNC + PLAY} 1 seconde et il demande CLEAR ALL PATTERNS? (après YES le séquenceur va au pattern 1). Avec une touche noire 1 à 8 maintenue en plus, les mêmes trois gestes valent pour cette track seulement.

**Copier une track d'un pattern.** Maintenez {r:FUNC + ACCENT}, maintenez une touche de track (touches noires 1 à 8) et appuyez sur une touche blanche (un pattern) : cette track de ce pattern est copiée (l'écran dit, par exemple, T3 P5 COPIED) et le mode copier-coller démarre comme pour un pattern entier. Une touche blanche colle ensuite seulement cette track (steps, accents, fills, décalages en retard, notes, mouvement et chance) dans ce pattern ; les autres tracks du pattern restent.

**Copier-coller à la volée.** {r:FUNC + ACCENT} lance aussi le mode copier-coller : toutes les touches de pattern clignotent et l'écran dit PRESS PATTERN TO PASTE. Appuyez sur une touche de pattern et la copie y arrive tout de suite, sans question. Pour coller dans plusieurs patterns, touchez FUNC seul avant de choisir ; SEQ quitte le mode. Cela marche pendant que la song joue.

**Pas sur toutes les pages.** Sur ARP, FUNC, ACCENT et FILL sont des touches de clavier, et sur PERFORM FUNC et FILL sont les touches MUTE et SOLO, donc ces combinaisons n'y marchent pas.

#### Aide-mémoire des patterns

| BOUTONS | CE QUE ÇA FAIT |
|---|---|
| {r:FUNC + touche blanche} | change de pattern |
| {r:FUNC + SELECT} (tourner) | banque 1 / 2 |
| {r:FUNC + ACCENT} | copier |
| {r:FUNC + FILL} | coller (OCT+ = oui) |
| {r:FUNC + FILL} + touche blanche | colle là tout de suite |
| {r:FUNC + ACCENT}, toucher FUNC, touches de pattern | coller à plusieurs endroits (SEQ = quitter) |
| {r:FUNC + ACCENT} maintenu + touche blanche | ce pattern est la copie |
| {r:FUNC + PLAY} | effacer (OCT+ = oui) |
| {r:FUNC + PLAY} maintenu 1 s | effacer TOUS les patterns (OCT+ = oui) |
| {r:FUNC + ACCENT} maintenu + touche noire 1-8 maintenue + touche blanche | copie cette track de ce pattern (puis les touches blanches la collent) |
| {r:FUNC + touche noire 1-8} maintenue + ACCENT / FILL / PLAY | cette track : copie le son / colle / efface le pattern |
| Touche blanche (PERFORM, page des patterns) | pattern suivant |

### Tout copier-coller

Un seul geste fait tout : {r:FUNC + ACCENT} copie, {r:FUNC + FILL} colle, {r:FUNC + PLAY} efface. Ce que le geste touche dépend de ce que vous maintenez en plus : rien = le pattern entier ; une touche de track (touches noires 1 à 8) = cette track ; EDIT ou LFO = une page du son d'une track.

**Le pattern entier.** {r:FUNC + ACCENT} copie le pattern où vous êtes. {r:FUNC + FILL} le colle dans le pattern où vous êtes (il demande PASTE PATTERN?, OCT+ = oui). Pour coller aussitôt dans un autre, maintenez {r:FUNC + FILL} et appuyez sur une touche blanche (sans question). {r:FUNC + PLAY} efface le pattern (il demande) ; maintenu 1 seconde, il demande CLEAR ALL PATTERNS?.

**Un pattern comme copie, et de nombreux collages.** Maintenez {r:FUNC + ACCENT} et appuyez sur une touche blanche : ce pattern est la copie. Après une copie, l'écran dit PRESS PATTERN TO PASTE : toutes les touches de pattern clignotent, appuyez sur l'une d'elles et la copie s'y pose. Touchez FUNC seul pour rester dans le mode et coller plusieurs fois ; SEQ (il ouvre la page du séquenceur) ou tout autre bouton le quitte. Cela marche pendant que la musique joue et pendant que la song joue.

**Les steps d'une track dans un pattern.** Maintenez {r:FUNC + ACCENT}, maintenez une touche de track et appuyez sur une touche blanche : cette track de ce pattern est copiée (l'écran dit par exemple T3 P5 COPIED) avec ses steps, accents, fills, décalages, notes, motion et chance. Dans le mode copier-coller, une touche blanche colle seulement cette track dans ce pattern ; les autres tracks restent. {r:FUNC + touche de track maintenue, puis PLAY} efface les steps de cette track dans le pattern actuel (il demande CLEAR TRACK PATTERN?).

**Le son d'une track.** {r:FUNC + touche de track maintenue, puis ACCENT} copie le son (toutes ses pages, pas les steps). Choisissez l'autre track et {r:FUNC + sa touche maintenue, puis FILL} colle le son, avec mute, volume et pan, sans question (la track n'est pas coupée pour autant).

**Une page d'un son.** Sur une page de son, maintenez EDIT ou LFO et appuyez sur {r:FUNC + ACCENT} (copier), {r:FUNC + FILL} (coller dans la track sélectionnée, même page) ou {r:FUNC + PLAY} (retour aux valeurs de mise sous tension, sans question). Seulement sur les pages à valeurs de track (pas GLO, HOME, SEQ).

**Pas partout, et annuler.** Sur ARP, FUNC, ACCENT et FILL sont des touches du clavier, et sur PERFORM et sur la page des patterns FUNC et FILL sont les touches MUTE et SOLO : ces combinaisons n'y marchent pas. GLO + ACCENT annule et GLO + FILL rétablit, sur chaque page : un collage ou un effacement non voulu peut être annulé.

#### Aide-mémoire du copier-coller

| BOUTONS | CE QUE ÇA FAIT |
|---|---|
| {r:FUNC + ACCENT} | copier le pattern |
| {r:FUNC + FILL} | coller (PASTE PATTERN?, OCT+ = oui) |
| {r:FUNC + FILL} maintenu + touche blanche | coller dans ce pattern aussitôt |
| {r:FUNC + ACCENT}, toucher FUNC, touches de pattern | coller à plusieurs endroits (SEQ = sortir) |
| {r:FUNC + ACCENT} maintenu + touche blanche | ce pattern est la copie |
| {r:FUNC + PLAY} | effacer le pattern (OCT+ = oui) |
| {r:FUNC + PLAY} maintenu 1 s | effacer TOUS les patterns (OCT+ = oui) |
| {r:FUNC + ACCENT} maintenu + touche de track maintenue + touche blanche | copier cette track de ce pattern (puis les touches blanches la collent) |
| {r:FUNC + touche de track} maintenue, puis PLAY | effacer les steps de cette track |
| {r:FUNC + touche de track} maintenue, puis ACCENT | copier le son de cette track |
| {r:FUNC + autre touche de track} maintenue, puis FILL | coller le son dans cette track |
| {r:FUNC + EDIT ou LFO} maintenu, puis ACCENT / FILL / PLAY | copier / coller / remettre à zéro cette page du son de la track |
| {r:FUNC + EDIT} touché | DELETE AUTOMATION? (le motion de la track) |
| GLO + ACCENT / GLO + FILL | annuler / rétablir |

### Aléatoire et alter

Deux façons de trouver de nouveaux sons. L'aléatoire (RANDOM) donne à une track un son tout neuf ; l'ALTER ne déplace un son que d'un peu (environ 6 % de chaque plage).

**Aléatoire, une track.** Sur SEL (la page PITCH MOD), appuyez sur {r:FUNC + knob 4} (le bouton violet, RNDM) : la track sélectionnée reçoit un nouveau son aléatoire. Seuls les 21 réglages du son changent : niveau, pan et sends restent, et l'aléatoire n'atteint jamais la distorsion maximale (plus le niveau de la track est au-dessus de celui d'origine, plus ce plafond baisse). Séquenceur à l'arrêt, vous entendez le nouveau son. Le knob 4 seul n'affiche qu'un rappel.

**Aléatoire, les 8 tracks.** Sur GLO > VELOCITY, appuyez sur {o:FILL + knob 4} (le bouton RANDOM ALL, un losange ; le RANDOM simple de SEL est rond) : les 8 tracks reçoivent un nouveau son, avec la même sécurité (niveau et pan restent, distorsion jamais au maximum). Le knob 4 seul n'affiche qu'un rappel.

**Alter, une track.** Sur SEL, maintenez une touche de track (touches noires 1 à 8) et tournez le knob 4 : une petite modification du son de cette track (environ 6 % de chaque plage ; niveau, pan, sends et choix restent). Tant que vous tenez la touche, le bouton violet dit ALTR au lieu de RNDM. Séquenceur à l'arrêt, vous entendez le son modifié ; pendant que le pattern joue, vous l'entendez dans le pattern.

**Alter, les 8 tracks.** Sur GLO > VELOCITY, maintenez la touche noire 8 (track 8) et tournez le knob 4 : une petite modification des 8 sons (le bouton dit ALTR, et rien ne sonne).

**Lequel choisir.** Utilisez l'aléatoire pour trouver du neuf, l'alter pour peaufiner un son que vous aimez déjà.

#### Aide-mémoire de l'aléatoire et de l'alter

| BOUTONS | CE QUE ÇA FAIT |
|---|---|
| {r:SEL}, puis {r:FUNC + knob 4} | son aléatoire, cette track |
| {r:GLO}, puis {o:FILL + knob 4} | son aléatoire, les 8 tracks |
| SEL, touche de track (noire 1-8) maintenue + knob 4 | ALTER : une petite modification, cette track |
| GLO, touche noire 8 maintenue + knob 4 | ALTER : une petite modification, les 8 tracks |
| knob 4 seul | un simple rappel |
### Morph de son A / B et verrouillage

Chaque track garde **deux sons, A et B**, et un seul curseur fait passer les huit tracks de l'un à l'autre : à l'extrémité gauche vous entendez A, à l'extrémité droite vous entendez B, et entre les deux un fondu doux.

**Le curseur.** Sur la page PERFORM tournez le knob ALGORITHM ; sur la page des patterns (SEQ, 2e appui) tournez le knob SELECT. Sur toutes les autres pages maintenez ACCENT et tournez ALGORITHM. La page PERFORM l'affiche aussi comme le curseur SOUND MORPH sous le numéro du pattern. Sur les autres pages la ligne du haut montre le curseur et la batterie ; maintenez FUNC pour voir le pattern, la banque et la track.

**La barre A / B.** Dans le header le curseur est une barre épaisse qui part toujours du milieu : le remplissage bleu va du milieu vers la gauche (plus de A) ou vers la droite (plus de B), un repère montre où il s'arrête, et un grand A et un grand B se tiennent de chaque côté (le côté qui sonne est la lettre claire). Pendant que le séquenceur joue la barre pulse avec le tempo. Elle suit la vitesse à laquelle vous tournez : tourné lentement elle avance de 1 valeur par cran (réglage fin), tourné vite elle accélère, et vous traversez toute la barre en quelques crans.

**Faites votre son B.** Mettez le curseur à l'extrémité droite et éditez. Si le curseur est sur l'un des deux sons, vous changez ce son. Ailleurs, le plus ancien des deux sons se déplace là où est le curseur, et les autres knobs de la track gardent ce que vous entendez, donc rien ne saute. LEVEL, PAN et les SENDS ne sont pas fondus, et un réglage à choix (une forme d'onde, par exemple) bascule à la moitié.

**A / B IDENTICAL, ALTER B?** Si vous bougez le curseur alors que le son B est encore identique au son A sur toutes les tracks, le FM-1 demande **ALTER B?** (l'écran dit A / B IDENTICAL), pour que B ne soit pas une copie de A par erreur. OCT+ = oui : le son B des huit tracks reçoit une petite variation (de la même taille que ALTER : environ 6 % de chaque plage ; level, pan, sends et les choix restent comme ils sont), le son A et le curseur restent où ils sont, vous pouvez donc faire le morph tout de suite. OCT- (ou HOME) = non : le curseur bouge quand même. La question arrive à chaque fois que vous bougez le curseur tant que A et B sont identiques, mais une fois arrivée elle attend 15 secondes avant de pouvoir revenir, quelle que soit votre réponse. Si ne serait-ce qu'un seul réglage d'une seule track de B est différent de A, la question n'arrive pas. Le MIDI CC 115 ne demande jamais.

**Verrouiller une track.** Sur la page NOISE FILTER (bouton LFO) le knob 4 est le verrou de la track sélectionnée : tournez à droite pour OPEN, puis A, puis B (tournez à gauche pour revenir ; ENV maintenu + tourner = OPEN). Une track verrouillée ignore le curseur et joue son propre A ou son propre B, et ce que vous éditez va à ce son seulement. Les autres tracks continuent de suivre le curseur. Le verrou est enregistré avec chaque pattern, donc changer de pattern amène aussitôt les verrous du nouveau pattern. Effacer un pattern efface ses verrous.

**Sauvegarde.** Les deux sons sont enregistrés avec le projet, l'autosave, les backups et chaque preset SAVE AS. Les verrous ne font pas partie d'un preset SAVE AS. Les anciens projets et presets se chargent comme ils étaient.

### Mode d'enregistrement et séquenceur

Il y a deux façons de mettre des notes dans un pattern : la **saisie par steps** (vous posez les steps un par un, la musique peut être arrêtée ou en lecture) et l'**enregistrement en direct** (vous jouez les touches et tournez les knobs pendant que le pattern tourne). Cette partie est le step sequencer. L'enregistrement en direct suit plus bas.

#### Le step sequencer

Le séquenceur a 16 patterns par projet, plus une seconde banque de 16 (patterns 17 à 32, en bêta : {r:FUNC + SELECT} change de banque, la barre du haut dit PATTERN BANK 1 / 2 ; un projet enregistré ne garde encore que les patterns 1-16). Chaque pattern a 8 tracks, et chaque track a jusqu'à 64 steps. Les touches blanches 1 à 16 sont les 16 steps de la page que vous voyez ; les touches noires 1 à 8 sont les tracks.

| Vous voulez | Vous faites |
|---|---|
| Choisir une track | Touche noire 1 à 8 (elle joue aussi la track). Sur la page SEQ SELECT choisit aussi la track (1 à 8, puis AC = l'accent global). Sur la page ARP SELECT choisit la voix. |
| Poser ou enlever un step | Touche blanche. |
| Rendre un step fort (**accent**) | Maintenez la touche blanche et appuyez sur ACCENT (encore = désactivé). Ou maintenez d'abord ACCENT, puis appuyez sur des touches blanches. Accent = bleu foncé. |
| Faire d'un step un **fill** | Maintenez la touche blanche et appuyez sur FILL (encore = désactivé). Ou maintenez d'abord FILL, puis appuyez sur des touches blanches. Fill = jaune, accent et fill ensemble = vert (rouge en Grigiotonic). Un step avec fill joue plusieurs fois dans son step ; GLO > FILL RATE dit combien (2x, 4x ou 8x ; quatre fois si vous ne changez pas). |
| Donner une **chance** à un step | Maintenez la touche blanche et tournez SELECT : de 100 % en descendant par pas de 5 %, puis 1:2, 2:2, 1:3 ... 8:8. |
| Donner à un step sa propre valeur de son (**p-lock**) | Maintenez la touche blanche et tournez un knob sur une page de son. Voir Enregistrement en direct plus bas pour l'explication complète. |
| Changer la longueur du pattern | Page SEQ, knob 1 = FIXED LEN (8, 16, 32 ou 64 steps), knob 3 = FREE LEN (toute longueur de 1 à 64). |
| Voir les autres steps | ALGORITHM tourne les pages de steps (1-16, 17-32 ...). La page s'affiche en grand sur le troisième knob un instant. Avec AUTOSCROLL activé la page suit le step qui joue (ALGORITHM ne fait alors rien). Une page que le pattern n'a pas n'est jamais montrée. |
| Faire swinguer le groove | Page SEQ, knob 4 = SWING (0 = droit, 100 = un gros shuffle). Le swing est global par défaut : une seule valeur pour tous les patterns (mettez le réglage GLO SWING sur PER PATTERN pour donner à chaque pattern le sien). GLOBAL > SWING est le même contrôle. |
| Changer la longueur du step | GLO > QUANTIZATION : la grille du pattern, de 1/8 à 1/32. Une grille plus fine veut dire des steps plus courts. |
| Changer de pattern | {r:FUNC + touche blanche 1 à 16} : pendant la lecture il change à la fin de la mesure. |
| Copier, coller, effacer | {r:FUNC + ACCENT} copie, {r:FUNC + FILL} colle, {r:FUNC + PLAY} efface. Avec en plus une touche noire maintenue, cette track seulement. Voir le chapitre 4, Les patterns. |
| Jouer une track comme un clavier | La page ARP : chaque touche joue la voix sélectionnée. Avec REC + PLAY les touches enregistrent le coup et sa note (voir Enregistrement en direct). |

Sur les touches allumées : les touches blanches montrent les steps de la track sélectionnée et le step qui joue s'inverse ; les lumières sont expliquées à la fin du chapitre 4.

#### Enregistrement en direct

L'enregistrement en direct écrit ce que vous jouez pendant que le pattern tourne : les trigs des touches noires et les mouvements des knobs.

1. Appuyez sur **REC**. L'écran dit RECORD ON: KEYS + KNOBS (REC encore : RECORD OFF).
2. Appuyez sur **PLAY**. Rien n'est écrit tant que le séquenceur est arrêté. {r:FUNC + REC} pendant la lecture active l'enregistrement tout de suite.
3. Jouez. Chaque touche noire 1 à 8 écrit un trig de sa track, et chaque knob de son que vous tournez est enregistré comme automation, dans le pattern qui joue. Cela marche sur toutes les pages sauf PERFORM et la page des patterns, où les touches noires sont des boutons de mute.

L'enregistrement ne fait qu'ajouter : un trig que vous jouez est posé, mais aucun trig existant n'est enlevé. Pour enlever des steps, appuyez sur leurs touches blanches ; {r:FUNC + PLAY} efface le pattern.

**Quantized et unquantized.** {r:FUNC + REC} passe de l'un à l'autre (l'écran dit QUANTIZED REC ou UNQUANTIZED REC).

| | QUANTIZED REC (défaut) | UNQUANTIZED REC |
|---|---|---|
| Où va le trig | Sur le step le plus proche : si vous frappez à moins d'un demi-step avant le suivant, il va sur le step suivant. La longueur du step est GLO > QUANTIZATION. | Sur le step qui joue quand vous frappez. |
| Timing | Exactement sur le step. | Le step reste sur la grille, mais il se souvient de combien de retard vous aviez dans le step, et le joue avec ce retard. Un coup en retard de moins d'environ 1,5 % d'un step reste sur la grille. Jusqu'à 96 coups de ce genre sont retenus. |
| Lumière REC | Fixe à l'arrêt, clignotante au tempo pendant la lecture. | Deux clignotements rapides puis un lent, en boucle. |

**Accents.** Maintenez ENV et frappez une touche noire : ce step est enregistré avec un accent. (La touche joue aussi fort.)

**La page ARP.** Chaque touche joue la voix sélectionnée à une hauteur (les touches de do sont le pitch propre de la voix), et le son joue sa propre durée. Avec REC + PLAY la touche enregistre le trig et sa note (NOTE +3 s'affiche à l'écran), mais pas la durée : le step joue avec la longueur propre du son. Les notes sont gardées pour les patterns 1 à 16, une note par track par step.

**Automation : enregistrer un knob.** Tournez un knob de son d'une page de voix pendant que vous enregistrez et jouez :

- Les steps sur lesquels vous le tournez reçoivent sa valeur. Une pause de jusqu'à 4 steps entre deux steps écrits est remplie par une ligne droite, donc un balayage lent n'a pas de trous. Les steps que vous n'avez pas touchés gardent ce qu'ils avaient.
- Pendant que vous tournez, vous entendez le knob. Au tour suivant vous entendez les valeurs enregistrées ; le knob bouge entre les steps en douceur.
- Si vous tournez le knob pendant la lecture mais sans enregistrer, votre valeur gagne pour un passage et l'enregistrement reste.
- **Limite : 3 knobs par track dans chaque pattern.** L'écran dit 3 OF 3 USED: MAX 3 AUTOMATIONS OR PARAMETER LOCKS PER TRACK quand vous en tournez un quatrième. MOTION FULL veut dire que tout le projet n'a plus de place pour davantage. La chance d'un step ne compte pas dans les 3.

**Automation ou p-lock ?** C'est la même chose, gardée au même endroit, et ils partagent les mêmes 3 knobs par track et par pattern. Un **p-lock** est un seul step : maintenez une touche blanche et tournez un knob (en lecture ou à l'arrêt), et seul ce step reçoit la valeur. L'**automation** est un mouvement enregistré sur plusieurs steps.

| Vous voulez | Vous faites |
|---|---|
| Enregistrement activé, puis jouer | REC, puis PLAY |
| Enregistrement activé pendant la lecture | {r:FUNC + REC} |
| Quantized / unquantized | {r:FUNC + REC} encore |
| Enregistrer un trig | Touche noire 1 à 8 (ARP : n'importe quelle touche, avec sa note) |
| Enregistrer un accent | Maintenez ENV, touche noire |
| Enregistrer un knob | Tournez un knob de son |
| P-lock d'un step | Maintenez la touche blanche, tournez un knob |
| Oublier les mouvements enregistrés et les verrous d'un knob dans ce pattern | SAVE maintenu, tournez ce knob |
| Retirer le verrou d'un knob sur un step | Maintenez le step, maintenez SAVE, tournez le même knob |
| Supprimer les p-locks et les mouvements enregistrés de la track sélectionnée dans le pattern qui joue | {r:FUNC + EDIT}, touché seul (il demande) |
| Mettre la chance d'un step | Maintenez la touche blanche, tournez SELECT |

### Song mode

Le song mode joue vos patterns dans un ordre choisi, une mesure après l'autre. Une song est une liste de **mesures** : chaque mesure dit quel pattern joue et combien de fois (x1 à x16, ou LOOP). Une song a jusqu'à 192 mesures et est enregistrée avec le projet (elle utilise la mémoire du projet, voir GLO > MEMORY).

#### Entrer et quitter le song mode

| Vous voulez | Vous faites |
|---|---|
| Entrer en song mode | **Arrêtez** d'abord la musique (sinon l'écran dit STOP FIRST). {r:FUNC + SEQ}, puis **OCT+** pour confirmer (OCT- ou HOME annule). |
| ... quand la song a déjà des mesures | L'écran SONG s'ouvre et la song démarre à la mesure 1. |
| ... quand il n'y a pas encore de song | L'**écran PATTERNS** s'ouvre : les touches blanches 1 à 16 ajoutent des patterns à la song, l'un après l'autre (le même pattern autant de fois que vous voulez). OCT- enlève le dernier (s'il n'en reste aucun : annule). **OCT+** fait la song : une mesure par pattern, et vous êtes sur l'écran SONG. Puis PLAY. |
| Quitter le song mode | {r:FUNC + SEQ} encore, **OCT+** pour confirmer (EXIT SONG MODE?). La musique s'arrête et vous revenez sur les patterns. |
| Supprimer toute la song | {r:FUNC + ARP}, OCT+ = oui (DELETE SONG?). Le song mode se termine. Sans song l'écran dit NO SONG YET. |

#### L'écran SONG : éditer la song

L'écran SONG montre cinq mesures à la fois, une ligne par mesure : le numéro de la mesure, le pattern (P1, P2 ...) et la répétition (x2 ... ou LOOP). La ligne après la dernière mesure dit END. Il a une seule page de knobs :

| Knob | Ce qu'il fait |
|---|---|
| **1 BAR** | Déplace le curseur sur une mesure. |
| **2 PATTERN** | Le pattern de la mesure sous le curseur (une mesure sur END devient une nouvelle mesure). |
| **3 REPEAT** | Combien de fois la mesure joue : x1 à x16, puis **LOOP** : la mesure joue encore et encore jusqu'à l'arrêt, et la song ne passe jamais à la mesure suivante. |
| **ALGORITHM** (tourner) | Déplace le curseur sur une mesure, comme le knob 1 (il s'arrête à la mesure 1 et à END, il ne fait pas le tour). |

| Vous voulez | Vous faites |
|---|---|
| Écrire un pattern dans la mesure | Touche blanche 1 à 16 = pattern 1 à 16 dans chaque track de la mesure sous le curseur, et le curseur passe à la mesure suivante. Sur la ligne END elle ajoute une mesure. Vous pouvez donc écrire toute une song en appuyant sur des touches blanches. |
| Supprimer une mesure | Appuyez sur **OCT-**, ou appuyez sur **FILL** et relâchez : la mesure sous le curseur est supprimée aussitôt (sans question). La dernière mesure supprimée = la song est supprimée et le song mode se termine. |
| Ajouter une mesure | **OCT+** : une nouvelle ligne juste après le curseur, avec les mêmes patterns que la ligne qui la précède (une ligne LOOP est copiée comme une ligne simple), et le curseur se place dessus. Sur la ligne END elle ajoute une ligne à la fin. Une song pleine (192 mesures) dit SONG FULL. Sur cet écran OCT- / OCT+ ne changent pas l'octave. |
| Voir quels patterns sont remplis | Les 16 touches blanches montrent les patterns : **allumée** = le pattern a des notes, **éteinte** = vide, et le pattern de la mesure sous le curseur **clignote**. |
| Écouter un pattern | Les touches noires 1 à 8 jouent leur track (et enregistrent avec REC + PLAY, comme sur HOME). Elles n'éditent pas la song. |
| Revenir à l'écran SONG depuis une autre page | {o:FILL + SEQ}. (Hors du song mode : NOT IN SONG MODE.) |
| Changer de pattern pendant que la song joue | Impossible : en song mode c'est la song qui décide ({r:FUNC + touche blanche} ne fait rien, ni les touches blanches sur PERFORM, la page des patterns et le mixer GLO). Éditez plutôt la mesure. |

#### Jouer la song

- **PLAY** démarre à la mesure sous le curseur (à la mesure 1 si le curseur est sur END). Une mesure avec répétition joue autant de fois. Après la dernière mesure la song reprend à la mesure 1. Pendant la lecture, la barre du haut montre le numéro de la mesure.
- **SONG ON / OFF.** Sur la page des patterns (SEQ, 2e appui) le knob 1 est SONG ON / OFF. OFF suspend l'avance : la mesure qui joue boucle. ON : la song avance.
- **PERFORM en song mode** (HOME, 2e appui) : le grand numéro est le pattern qui joue maintenant, et une boîte violette qui clignote dit **PATTERN n** : le pattern que la song joue à la fin de cette mesure (la mesure suivante ; la même mesure encore avec une répétition, LOOP ou SONG OFF ; la mesure 1 après la dernière mesure). La boîte ne s'affiche que lorsque ce pattern est différent de celui qui joue, et pas à l'arrêt ni pendant l'enregistrement. Les touches blanches n'y font rien.
- Les patterns dans les mesures jouent tels quels : pages de steps, longueurs, p-locks et automation de chaque pattern s'entendent. Copier et coller des patterns marche pendant que la song joue (voir Copier-coller à la volée).
- L'écran SONG ne montre pas de boîte de valeur : la cellule que vous tournez est seulement mise en évidence.

#### Aide-mémoire du mode song

| QUOI | BOUTONS |
|---|---|
| **MODE SONG : ENTRER** | {r:FUNC + SEQ} (puis OCT+ = oui) |
| **MODE SONG : QUITTER** | {r:FUNC + SEQ} encore (puis OCT+ = oui) |
| **MODE SONG : ÉDITER** | {o:FILL + SEQ} |
| **EN ÉDITION SONG : AJOUTER UNE LIGNE** | **OCT+** |
| **EN ÉDITION SONG : SUPPRIMER UNE LIGNE** | **OCT-** |
| **MODE SONG : SUPPRIMER LA SONG** | {r:FUNC + ARP} (puis OCT+ = oui) |

## 5. Presets et sauvegarde

**Les presets fonctionnent dans les deux sens.** Le FM-1 charge des presets `.mtpreset` de **Patternarium** et de **Microtonic**, et les presets que vous faites sur le FM1 TONIC peuvent être exportés en `.mtpreset` et utilisés dans le **Microtonic VST**. C'est testé : les presets exportés s'ouvrent et jouent dans Microtonic. Le son est très, très proche de l'original, pas identique. L'import et l'export se font sur la page web (la page de sauvegarde : « Restore my presets » et « Export my presets as .mtpreset »). La song et les notes d'une place ne font pas partie d'un `.mtpreset`. Ce que FM1 TONIC a ajouté (notes ARP, coups en retard, cuts et sends de track, compresseur, reverb, delay, mute) n'a pas de place dans un `.mtpreset` et est laissé de côté.

Tournez **PRESETS** parmi les 30 emplacements : 01 et 02 sont des presets de démonstration, 03 à 30 sont les vôtres (un emplacement vide se charge avec des sons et sans pattern : 03 à 08 ont leurs propres sons, 09 sonne comme 01, 10 comme 02, et ainsi de suite en rotation). Une question est posée d'abord : OCT+ le charge, OCT- garde votre son. Le chargement est refusé pendant la lecture.

### Sauvegarder

- **SAVE** montre UN seul écran, SAVE HERE? : le numéro de l'emplacement et le nom du projet. **SELECT** choisit un autre emplacement (1 à 30 ; l'ambre montre qui serait remplacé, ou EMPTY PLACE). **ALGORITHM** fait un autre nom inventé (avec NAME PROJECTS sur MANUAL il ouvre l'éditeur de lettres). **OCT+** sauvegarde, **OCT-** annule, HOME quitte. Si rien n'a été chargé depuis l'allumage, SAVE commence au premier emplacement vide avec un nom inventé.
- {r:FUNC + SAVE} sauvegarde rapidement dans l'emplacement chargé sans demander de slot, aussi pendant la lecture. Un emplacement vide se sauvegarde aussitôt comme UNTITLED 01, 02 ... ; un emplacement plein demande OVERWRITE SLOT? (OCT+ oui).
- {r:FUNC + HOME} renomme le projet chargé (ALGORITHM = un autre nom, OCT+ sauvegarde, OCT- ou HOME annule). Avec NAME PROJECTS sur MANUAL (réglages GLO), l'écran de nom devient un éditeur de lettres : le knob 4 fait défiler les caractères, OCT+ (l'écran dit OK) prend la lettre, OCT- efface la dernière, puis appuyez sur SAVE (8 lettres au maximum ; l'écran montre PRESS SAVE et TURN KNOB 4 en grosses lettres).
- **Ce qui est enregistré.** Avec AUTOSAVE sur ON, votre projet de travail est sauvegardé automatiquement 4 secondes après que vous avez cessé de toucher, sauf le compresseur, le reverb et le delay : ceux-là ne sont conservés que par SAVE, dans le preset. PERFORM repart toujours propre à l'allumage (D/W 0 %, low cut master 20 Hz, ALL FX activé). AUTOSAVE est sur OFF d'usine : appuyez sur SAVE (ou FUNC + SAVE) pour conserver vos patterns. Les settings sont tout de même conservés d'eux-mêmes, et le son, les deux sons A / B et le curseur aussi (un instant après que vous les changez), donc une coupure de courant ne les perd pas : seuls les patterns attendent SAVE. Mettez AUTOSAVE sur ON dans GLO > SETTINGS si vous voulez que le projet se sauvegarde tout seul. Settings d'usine : clock out et notes out off, canal MIDI Tonic 10, canal MIDI remote off, CC mode off (CC CH BASE 1-8), output LOUD, USB audio follows knob, 4/4 LED on, thème GRIGIOTONIC (gris ; TONIC est le bleu foncé), zoom knob yes, name projects GENERATE, Tonic Engine ENHANCED, 2nd core ON. Une unité neuve ou un FACTORY RESET les reçoit ; une unité qui contient déjà un projet sauvegardé garde ses propres settings.

**Sauvegarde, restauration et effacement (page web).** *Back up my presets* télécharge un zip avec un fichier par emplacement, de `01_nom.tnp` à `30_nom.tnp` ; le morceau, les mouvements de knobs enregistrés et les notes ARP d'un emplacement sont dans le même fichier : un emplacement est toujours un fichier. *Restore my presets* prend ce zip, des fichiers `.tnp` seuls ou des fichiers `.mtpreset` et écrit chacun dans l'emplacement de son nom de fichier (ou dans le premier emplacement vide) ; un fichier sans partie morceau efface aussi l'ancien morceau et les anciennes notes de cet emplacement. Les numéros 31 à 40 des anciennes sauvegardes sont ignorés avec un message. *Clear all places* vide les emplacements 1 à 30 et ne marche qu'après le téléchargement d'une sauvegarde. Appuyez d'abord sur STOP sur le FM-1 : il refuse pendant la lecture.

#### Aide-mémoire de la sauvegarde

| QUOI | BOUTONS |
|---|---|
| **SAUVEGARDER (demande SAVE HERE?)** | **SAVE** |
| **DANS SAVE HERE? : AUTRE EMPLACEMENT** | **SELECT** |
| **DANS SAVE HERE? : AUTRE NOM** | **ALGORITHM** |
| **DANS SAVE HERE? : SAUVEGARDER** | **OCT+** |
| **DANS SAVE HERE? : ANNULER** | **OCT-** (ou **HOME**) |
| **SAUVEGARDE RAPIDE (emplacement chargé)** | {r:FUNC + SAVE} |
| **RENOMMER LE PROJET** | {r:FUNC + HOME} |
| **CHARGER UN EMPLACEMENT** | bouton **PRESETS**, puis **OCT+** |

## 6. Lumières, MIDI et USB

- **Lumières.** PLAY s'allume tous les 4 steps (rouge pendant l'enregistrement). REC : éteint quand on n'enregistre pas ; fixe à l'arrêt (quantized) et clignotant au rythme du tempo pendant la lecture ; deux clignotements rapides et un lent pour unquantized. Le bouton de la page en cours est allumé. Les touches blanches montrent les steps de la track sélectionnée (le step en cours s'inverse) ; 1, 5, 9 et 13 peuvent briller faiblement (GLO > 4/4 LED). Touches noires 1 à 8 : la track sélectionnée est vive (elle clignote si elle est en mute), les tracks qui ont des notes sont faibles, et pendant la lecture la touche d'une track clignote à chacun de ses coups (pas sur ARP, PERFORM, la page des patterns ni le mixer GLO, où les touches noires montrent mute et solo et restent fixes). Avec FUNC maintenu, les touches montrent quels patterns et quelles tracks ont des notes ; la touche du pattern en cours clignote lentement, celle d'une track en mute plus vite et celle d'une track en solo le plus vite (à l'horloge, donc régulier quoi que fasse l'écran). Sur l'écran SONG les touches blanches montrent les patterns (voir Song mode).
- **Batterie.** Le coin en haut à droite de l'écran montre la batterie en trois niveaux : 3 segments verts = pleine, 2 ambre, 1 = un segment rouge qui clignote (presque vide) ; 3 segments bleus = alimentée par USB. Le niveau baisse tout de suite et ne remonte qu'après être resté plus haut 3 secondes. Quand il tombe au niveau 1, un message plein écran **LOW BATTERY (PLUG YOUR DEVICE)** apparaît : branchez l'alimentation, ou appuyez sur **HOME** pour le fermer. La musique continue dessous, et tant que vous n'appuyez pas sur HOME, les touches, boutons et knobs ne sont pas entendus. Il ne revient qu'après que la batterie a été de nouveau plus haute (ou sur USB) puis retombe au niveau 1.
- **MIDI.** Par USB ou par le TRS MIDI IN, le canal 10 par défaut joue les voix avec les notes de batterie General MIDI dans l'ordre des voix : 36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51 (velocity = volume). Une clock entrante est suivie ; Start, Stop et Continue commandent le pattern. Réglages GLO : TONIC MIDI CH (ou OFF), REMOTE MIDI CH (ou OFF, voir plus bas), CC MODE et CC CH BASE (control changes, voir plus bas), CLOCK OUT (clock et start / stop), NOTES OUT (le pattern en notes).
- **Remote panel.** GLO > REMOTE MIDI CH (OFF par défaut) fait jouer à un second canal MIDI les touches propres du FM-1. Les 27 touches du panneau sont les 27 notes de fa 3 à sol 5 (notes MIDI 53 à 79, do central = 60), disposées comme un clavier de piano : la première touche, F3, est la note 53, la dernière, G5, la note 79. Une note on appuie sur la touche, une note off la relâche, donc une note longue maintient la touche enfoncée. Tout ce que fait une touche sur le panneau fonctionne de la même façon : les touches noires 1 à 8 sélectionnent ou mettent en mute les tracks, les touches blanches 1 à 16 sont les steps ou les patterns, et les touches noires 9, 10 et 11 sont ACCENT (note 73), FILL (note 75) et FUNC (note 78 ; elles répondent aussi aux notes 96, 95 et 94, voir Panneau distant : boutons et knobs). Un accord peut arriver dans n'importe quel ordre de notes : ACCENT, FILL et FUNC sont toujours appliqués en premier, donc FUNC + ACCENT + une touche blanche fonctionne quand les trois notes arrivent ensemble. All Notes Off (controller 123) relâche toutes les touches. Les notes du canal remote ne jouent pas les voix ; donnez-lui un canal différent de TONIC MIDI CH. Les notes hors de 53 à 79 sont ignorées.

| Touche | Notes |
| --- | --- |
| Touches blanches 1 à 16 | 53, 55, 57, 59, 60, 62, 64, 65, 67, 69, 71, 72, 74, 76, 77, 79 |
| Touches noires 1 à 8 (tracks) | 54, 56, 58, 61, 63, 66, 68, 70 |
| Touche noire 9 = ACCENT, 10 = FILL, 11 = FUNC | 73, 75, 78 |

### Control changes (CC)

Un control change tourne un knob depuis l'extérieur : le numéro de CC est le **paramètre** (les mêmes numéros pour toutes les tracks) et la **track** se choisit de deux façons. GLO > **CC MODE** décide (OFF par défaut : rien ne réagit aux CC tant que vous ne l'activez pas) :

| CC MODE | Ce qu'il fait |
| --- | --- |
| OFF | Tous les control changes sont ignorés. |
| SELECTED | Un CC sur le canal du Tonic (TONIC MIDI CH) déplace le paramètre de la track **sélectionnée**. |
| CHANNELS | Un bloc de 8 canaux, un par track : le premier canal de GLO > **CC CH BASE** est la track 1, le suivant la track 2, et ainsi de suite (base 1 = canaux 1-8). N'importe quelle track peut être déplacée à tout moment, sans avoir à la sélectionner d'abord. |
| BOTH | Les deux ensemble. Si le canal du Tonic est dans le bloc, le bloc l'emporte sur ce canal. |

Les notes jouent toujours les voix sur TONIC MIDI CH et le remote panel garde son propre canal : donnez donc au bloc des canaux que ces deux-là n'utilisent pas (le bloc par défaut 1-8 laisse libres le 10 et le 11). Un CC déplace la valeur comme le fait le knob, donc l'écran, SAVE et l'autosave suivent ; il n'ouvre pas le grand cadran, il ne verrouille pas de step et il n'est pas enregistré. Un CC 0-127 correspond au 0-127 du knob ; un sélecteur à trois positions (forme d'onde, mode du filtre, mode de l'envelope) divise la plage en trois. Dans l'engine CLASSIC, les extras (low cut, high cut, reverb send, delay send, chorus send) ignorent les CC comme leurs knobs grisés.

**CC par paramètre** (les mêmes numéros pour toutes les tracks) :

| CC | Paramètre | CC | Paramètre |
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
| 114 | CHORUS SEND | 115 | A / B SLIDER (tout le kit) |

CC 115 est le curseur du morph de son A / B (0 = A, 127 = B). C'est un seul curseur pour les huit tracks, donc il marche sur n'importe quelle track ou n'importe quel canal que le mode CC accepte, et le son glisse vers le nouveau point : un contrôleur à pas ne fait pas de bruit d'escalier.

### Panneau distant : boutons et knobs (CC et notes par bouton et par knob)

Le panneau distant (GLO > REMOTE MIDI CH) a aussi les **14 boutons** et les **7 knobs** du FM-1, donc un contrôleur avec des pads et des knobs peut tout presser et tout tourner. Ces messages ne s'entendent **que sur le canal distant**, et seulement quand REMOTE MIDI CH n'est pas sur OFF. Ils n'ont pas besoin de CC MODE. Appuyer sur un pad, c'est exactement appuyer sur le bouton : un tap, un bouton maintenu et chaque combinaison de boutons fonctionnent comme sur le panneau (maintenez un pad et appuyez sur une touche, FUNC + un bouton, etc.), et un bouton pressé depuis un pad change la page comme le vrai. Les lumières reviennent aussi : tant que le canal distant est actif, le FM-1 envoie un note on (allumé) ou un note off (éteint) pour chaque lumière de bouton qui change, sur la même note que le pad, de sorte qu'un contrôleur qui allume ses pads par le MIDI montre quel bouton est allumé et lequel clignote.

**Notes et CC par bouton** (note on ou CC 64-127 = pressé, note off ou CC 0-63 = relâché) :

| Bouton | Note | CC | Bouton | Note | CC |
| --- | --- | --- | --- | --- | --- |
| FX | 80 | 80 | SAVE | 87 | 87 |
| SEL | 81 | 81 | ARP | 88 | 88 |
| ENV | 82 | 82 | SEQ | 89 | 89 |
| LFO | 83 | 83 | PLAY | 90 | 90 |
| EDIT | 84 | 84 | REC | 91 | 91 |
| GLO | 85 | 85 | OCT- | 92 | 92 |
| HOME | 86 | 86 | OCT+ | 93 | 93 |

**FUNC, ACCENT et FILL** sont les touches noires 11, 9 et 10 du panneau, donc on peut les presser de trois façons :

| Touche | Note (une touche du panneau) | Note | CC |
| --- | --- | --- | --- |
| ACCENT | 73 | 96 | 96 |
| FILL | 75 | 95 | 95 |
| FUNC | 78 | 94 | 94 |

Les notes et les CC 94 à 96 sont dans l'ordre ACCENT, FILL, FUNC de haut en bas. Les lumières d'ACCENT, FILL et FUNC s'éteignent sur les notes 96, 95 et 94.

**CC par knob** (les knobs n'ont pas de valeur propre : un contrôleur les tourne) :

| Knob | CC absolu (0-127) | CC relatif |
| --- | --- | --- |
| SELECT | 70 | 60 |
| ALGORITHM | 71 | 61 |
| PRESET | 72 | 62 |
| K1 | 73 | 63 |
| K2 | 74 | 64 |
| K3 | 75 | 65 |
| K4 | 76 | 66 |

- **Absolu.** Envoyez le knob d'un contrôleur tel quel (0-127). La première valeur dit seulement au FM-1 où est le knob, donc rien ne saute à l'allumage ; ensuite chaque changement de la valeur est un tour du knob du FM-1. K1 à K4 avancent d'un pas pour chaque pas du contrôleur, donc un tour complet d'un knob du contrôleur parcourt toute la plage 0-127 d'un knob du FM-1. SELECT, ALGORITHM et PRESET choisissent parmi quelques choses, donc il leur faut 4 pas du contrôleur pour un clic.
- **Relatif.** Le contrôleur envoie 64 pour aucun tour, 65 pour un clic à droite, 63 pour un clic à gauche (le mode appelé Relative #1 sur les contrôleurs Arturia). Utilisez-le si vous voulez que le knob n'ait pas de butée.
- Les knobs fonctionnent sur toutes les pages et dans toutes les questions, comme les vrais (le knob PRESET choisit le preset dans une question, ACCENT + ALGORITHM bouge le curseur A / B, etc.). Les étiquettes des knobs (K1 à K4) de chaque page sont les mêmes que sur le panneau.
- All Notes Off (contrôleur 123) sur le canal distant relâche toutes les touches et tous les boutons.

### Connecter un Digitakt ou un Digitone

La prise USB du FM-1 et celle du Digitakt ou du Digitone sont toutes deux des prises « device » : elles ne peuvent pas se parler. Utilisez le MIDI OUT (5 broches) du Digitakt ou du Digitone vers le TRS MIDI IN du FM-1, avec un adaptateur MIDI 5 broches vers TRS 3,5 mm (type A ou B : si rien n'arrive, essayez l'autre type).

1. Sur le FM-1 : réglages GLO, TONIC MIDI CH = 10 (les voix) et REMOTE MIDI CH = 11 (le panneau), ou deux autres canaux différents.
2. Sur le Digitakt ou le Digitone : utilisez deux tracks MIDI et réglez leurs canaux sur ces deux numéros. La première joue les voix avec les notes de batterie (36, 38, 41, 45, 50, 37, 39, 42, 46, 49, 51). La seconde est le remote panel : dessinez les notes du tableau ci-dessus dans sa grille de steps ou son piano roll.
3. Une track MIDI joue jusqu'à 4 notes dans un step, avec une seule longueur pour toutes : la longueur de la note est le temps pendant lequel les touches sont maintenues, donc une note longue pour FUNC avec d'autres notes sur des steps suivants donne FUNC + ces touches, et un accord FUNC + ACCENT + une touche blanche tient dans un seul step.
4. Pour piloter le son depuis les lanes de CC du Digitakt ou du Digitone : réglez GLO > CC MODE = CHANNELS, faites une track MIDI par track Tonic sur les canaux 1 à 8 (ou à partir de CC CH BASE) et assignez ses lanes de CC aux numéros du tableau ci-dessus ; chaque track MIDI n'a qu'un certain nombre de lanes de CC (16 sur le Digitakt II, moins sur le premier Digitakt), choisissez donc les paramètres que vous voulez automatiser sur chaque track.
5. Pour suivre le tempo et le start / stop du Digitakt ou du Digitone, activez sa MIDI clock et sa sortie transport ; le FM-1 suit une clock entrante.

### Connecter un Arturia BeatStep Pro

Le BeatStep Pro a 16 knobs et 16 pads, et en **mode Control** (le bouton CONTROL) chaque knob et chaque pad peut être réglé pour envoyer le message MIDI que vous voulez. On les règle avec le programme **MIDI Control Center** d'Arturia (les noms des menus peuvent être un peu différents dans d'autres versions). Le FM-1 a plus de contrôles que le Pro n'a de knobs, donc l'idée est de choisir : mettez les contrôles que vous utilisez le plus sur les 16 knobs et les 16 pads, et jouez le reste sur le FM-1 lui-même.

Connectez le Pro au FM-1 en MIDI : le MIDI OUT à 5 broches du Pro vers le TRS MIDI IN du FM-1, avec un adaptateur MIDI 5 broches vers TRS 3,5 mm (type A ou B : si rien n'arrive, essayez l'autre type). Pour retrouver les lumières des pads, le MIDI OUT du FM-1 doit aussi aller au MIDI IN du Pro (les lumières sont facultatives). Les prises USB des deux sont toutes deux des prises « device » et ne peuvent pas se parler, sauf si vous mettez un ordinateur ou un boîtier hôte USB MIDI entre elles.

1. Sur le FM-1 : GLO settings, REMOTE MIDI CH = 11 (ou n'importe quel canal qui n'est pas TONIC MIDI CH). Si vous voulez aussi des knobs pour les paramètres du son, réglez CC MODE = SELECTED (le canal du Tonic, TONIC MIDI CH = 10, bouge les paramètres de la track **sélectionnée**) ou CHANNELS (un canal par track).
2. Sur le Pro, dans le MIDI Control Center, avec le mode Control réglé : pour chaque **pad** choisissez le type NOTE (ou CC), le canal 11 et la note (ou le numéro de CC) du tableau *Notes et CC par bouton* ; choisissez MOMENTARY (le bouton est pressé tant que vous maintenez le pad). Pour chaque **knob** choisissez le type CC et le canal 11, et le numéro de CC du tableau *CC par knob* (absolu), ou les numéros 60 à 66 en mode relatif.
3. Pour les knobs de paramètres du son (l'autre tableau de CC, *CC par paramètre*), donnez au knob le canal du Tonic (10 en mode SELECTED) ou le canal de la track (mode CHANNELS) et le CC du paramètre.
4. Envoyez les réglages au Pro, passez-le en mode Control et essayez : un pad pour ENV, puis le knob de K1.

**Une disposition suggérée.** Le pad ou le knob qui est sur le panneau s'appelle par son nom, donc le Pro devient une copie du FM-1 :

| Quoi | Sur le Pro | Messages (canal 11) |
| --- | --- | --- |
| 6 ou 7 knobs : K1, K2, K3, K4, ALGORITHM, SELECT (et PRESET) | 6 ou 7 des 16 knobs | CC 73 à 76, 71, 70 (et 72) |
| Vos paramètres les plus importants, par exemple MIX, DIST, OSC FREQ, NOISE FILTER FREQ, REVERB SEND, DELAY SEND, A / B SLIDER | les 9 ou 10 autres knobs | le CC de *CC par paramètre*, sur le canal du Tonic (CC MODE SELECTED) |
| Les boutons FX, SEL, ENV, LFO, EDIT, GLO, HOME, SAVE, ARP, SEQ, PLAY, REC, OCT-, OCT+ | pads | notes 80 à 93 |
| ACCENT, FILL, FUNC | pads | notes 96, 95, 94 |

Cela fait 17 pads pour 16 places : laissez de côté celui que vous utilisez le moins (les boutons PLAY et STOP du Pro envoient MIDI start et stop, que le FM-1 suit si vous activez son clock, voir l'étape 5 du Digitakt, donc PLAY et REC peuvent rester sur le FM-1 lui-même), ou utilisez les touches FUNC, ACCENT et FILL depuis un second contrôleur ou depuis le FM-1.

- Un appui sur un pad fait ce que fait le panneau : appuyez sur le pad d'ENV, puis tournez le knob qui est K1 et il bouge le paramètre que K1 bouge sur la page ENV. Appuyez encore sur le pad et vous êtes sur la deuxième page, comme avec le bouton.
- Maintenez le pad de FUNC (ou de FILL) et appuyez sur un autre pad pour utiliser une combinaison de boutons. Les pads doivent être momentary, pas toggle : le FM-1 lit « bas » et « haut » du pad.
- Le FM-1 ne renvoie pas les knobs. Si les knobs du Pro ont des anneaux ou des lumières, ils ne suivent pas le FM-1.

### Connecter un clavier MIDI

Le FM-1 ne peut pas être l'hôte d'un clavier USB. Utilisez un clavier avec un MIDI OUT 5 broches (avec un adaptateur 5 broches vers TRS dans le TRS MIDI IN), ou faites passer un clavier USB par un ordinateur ou un boîtier hôte USB MIDI vers la prise USB du FM-1.

1. Sur le FM-1 : réglages GLO, REMOTE MIDI CH = le canal sur lequel le clavier émet (1 est le plus courant).
2. Jouez les notes F3 à G5 (53 à 79). Maintenez une touche pour FUNC (note 78, F#5), ACCENT (note 73, C#5) ou FILL (note 75, D#5) et appuyez sur les autres : copier, coller, changement de pattern, mute et solo fonctionnent comme sur le panneau. Un clavier de 49 touches couvre tout le panneau ; sur un clavier plus petit, déplacez-le avec les boutons d'octave.

- **Audio USB.** Le même câble transporte ce qu'entend le casque, après MASTER, comme une entrée 2 canaux 44,1 kHz, sans driver (GLO > USB AUDIO = FULL envoie le niveau plein quoi que dise MASTER). Le premier instant après l'ouverture par une application peut cliquer.

## 7. Installer, sauvegarder, récupérer

- **L'essayer :** l'[émulateur](https://luigirossi-music.github.io/fm1-tonic/emu/) exécute le même code dans le navigateur.
- **Installer ou mettre à jour :** ouvrez l'[installateur web](https://luigirossi-music.github.io/fm1-tonic/install/) dans Chrome ou Edge, branchez le FM-1 avec un câble USB de données, appuyez sur Install et ne le débranchez pas pendant l'écriture. Un autre firmware ne conserve pas votre projet : enregistrez-le d'abord dans un fichier. « Back to the stock firmware » en bas de la même page remet le firmware de M-VAVE. Installer un autre firmware se fait à vos risques.
- **Sauvegarder :** la [page de backup](https://luigirossi-music.github.io/fm1-tonic/backup/) enregistre le projet dans un fichier `.x0b` (Back up), le recharge (Restore : arrêtez le FM-1, puis répondez à RESTORE FROM USB? avec SEL), exporte les presets en fichiers `.mtpreset`, et sauvegarde / restaure les emplacements 1 à 30, un fichier `.tnp` par emplacement (avec son morceau et ses notes dedans). En ligne de commande : `python3 tools/x0x_backup.py backup my-song.x0b` (aussi `restore`, `info`).
- **Si quelque chose tourne mal :** maintenez OCT- et OCT+ cinq secondes = mode mise à jour ; maintenez-les en allumant = calibration du matériel. Après un crash, un écran rouge CRASH redémarre le FM-1 ; s'il plante deux fois au démarrage, il entre en SAFE MODE (pas de son, l'USB fonctionne : réinstallez depuis l'installateur ; PLAY tente un démarrage normal). Si même cela échoue, le script de secours pour Mac `tools/fm1_rescue.sh` remet le firmware de M-VAVE (il vérifie chaque fichier qu'il écrit ; le relancer ne présente aucun risque).
- **Si une mise à jour est refusée.** Si le FM-1 refuse de changer de firmware (par exemple avec « Back to the stock firmware »), son écran de mise à jour affiche FAILED, un numéro d'erreur avec une courte raison (par exemple ERROR -5 HEAD DIFFERS) et l'étape où il s'est arrêté, pendant 8 secondes, puis le FM-1 redémarre FM1 TONIC. ERROR -5 signifie que la zone de démarrage (le « head ») de votre FM-1 n'est pas celle du firmware vers lequel vous allez. Pour cette erreur l'écran montre aussi le premier octet différent, combien d'octets diffèrent et les deux checksums (CRC), pendant 40 secondes. Notez ces chiffres si vous demandez de l'aide.
- **Un bootloader personnalisé.** Si vous avez mis un bootloader personnalisé sur le FM-1 (par exemple m-bootloader, avec M-Flasher), revenir au firmware officiel de M-VAVE depuis la page web peut être refusé avec ERROR -5 HEAD DIFFERS. Remettez d'abord le bootloader d'origine de M-VAVE (dans M-Flasher : FLASH BOOTLOADER, puis STOCK (FROM .FWSC) avec le paquet officiel), puis revenez au firmware d'origine. Sur le FM-1 de l'auteur, tout a de nouveau fonctionné ainsi.
- **FM-1 plus récents.** Certains FM-1 récents ont une autre puce flash (ID B36014 au lieu de 856014). FM1 TONIC accepte les deux : la sauvegarde, les presets, le backup et la restauration fonctionnent donc aussi dessus (pas encore testé sur une unité avec la nouvelle puce).
- **Texte complet** des chapitres installation, backup, rescue et paramètres : `docs/reference/MANUAL_full_wip381.md`.

## 8. L'engine

Chacune des 8 tracks est un synthétiseur de batterie complet : l'engine du FM1 TONIC, rien n'est échantillonné. Les 8 tracks sont identiques et chacune a les mêmes **27 réglages**, conservés par track et enregistrés avec le preset. Ce chapitre est la référence pour tous. L'endroit où se trouve un réglage s'écrit bouton · knob.

```
pitch mod ─► OSCILLATOR ─┐
                         ├─► MIX ─► EQ ─► DIST ─► LEVEL ─┐
NOISE ─► filter ─► env ──┘                               │
          ┌──────────────────────────────────────────────┘
          └─► LOW CUT ─► HIGH CUT ─┬─► PAN ─► master
                                   └─► REVERB / DELAY / CHORUS SEND
```

Un coup sonne jusqu'à ce que ses envelopes s'éteignent. Un nouveau coup sur la même track coupe celui qui sonne encore (les batteries sont monophoniques), et une track du choke group est coupée par les autres (fondu de 3 ms).

**Les knobs sont des courbes, pas des lignes droites.** Les fréquences, les durées et le Q sont exponentiels : le milieu du knob n'est pas la moitié de la valeur. À l'écran, les fréquences s'affichent en Hz ou kHz, l'AMOUNT du pitch mod en demi-tons (sm) et le pan en L / C / R, l'OSC/NOISE MIX comme deux pourcentages (100.00/00.00 = oscillator seul, 00.00/100.00 = noise seul) ; tous les autres knobs montrent un simple nombre de 0 à 127. Servez-vous de ce tableau pour savoir ce que ces nombres signifient.

| Knob | 0 | 32 | 64 | 96 | 127 |
|---|---|---|---|---|---|
| **Frequency** (oscillator, noise filter, EQ) | 20 Hz | 114 Hz | 650 Hz | 3,7 kHz | 20 kHz |
| **Decay** (oscillator, noise, descente du pitch mod) | 10 ms | 57 ms | 0,33 s | 1,8 s | 10 s |
| **Attack** (oscillator, noise) | 0 | 20 ms | 0,16 s | 1 s | 5 s |
| **Filter Q** | 0,1 | 1,8 | 33 | 600 | 10000 |

Un decay est le temps que le son met à tomber dans le silence (60 dB plus bas).

### Oscillator : la hauteur

| Réglage | Où | Plage | Ce que ça fait |
|---|---|---|---|
| **WAVE** | ENV · knob 1 | SINE, TRI, SAW | SINE est pur et doux, TRI creux, SAW brillant et bourdonnant. |
| **FREQUENCY** | ENV · knob 2 | 20 Hz à 20 kHz | La hauteur (pitch). Kick environ 40 à 70 Hz, toms 80 à 250 Hz, corps de caisse claire 150 à 250 Hz. OCT- / OCT+ la déplacent d'une octave. |
| **ATTACK** | ENV · knob 3 | 0 à 5 s | 0 démarre tout de suite. Montez-le pour un crescendo. Le premier quart du knob est sous 20 ms. |
| **DECAY** | ENV · knob 4 | 10 ms à 10 s | La durée du son : court = clic ou tic, long = boom. |

### Pitch mod : le pitch bouge pendant que le son joue

| Réglage | Où | Plage | Ce que ça fait |
|---|---|---|---|
| **SHAPE** | SEL · knob 1 | DECAY, SINE, RANDOM | Le type de mouvement (ci-dessous). |
| **AMOUNT** | SEL · knob 2 | 64 = aucun ; jusqu'à 8 octaves de chaque côté | Au-dessus de 64 le pitch monte, en dessous de 64 il descend. Avec DECAY, le son part aussi loin et glisse jusqu'au pitch réglé. |
| **RATE** | SEL · knob 3 | dépend de SHAPE | DECAY : la durée du glissement, de 10 ms à 10 s (chute du kick = court, laser = long). SINE : la vitesse de l'oscillation, de 0 à 2000 Hz ; seuls les premiers crans font un vibrato, plus haut c'est de la FM (cloches, zap), et un rate plus haut le fait aussi durer plus longtemps. RANDOM : la vitesse à laquelle le pitch dérive au hasard, de 20 Hz à 20 kHz ; lent = dérives, rapide = son métallique. |

### Noise : le claquement et le sifflement

Le noise est un bruit blanc qui passe par un filtre et une envelope. L'oscillator et le noise sont séparés : le MIX décide de ce que vous entendez de chacun.

| Réglage | Où | Plage | Ce que ça fait |
|---|---|---|---|
| **FILTER MODE** | LFO · knob 1 | LOW PASS, BAND PASS, HIGH PASS | Low pass garde les graves (coup sourd, sombre), high pass les aigus (hi-hat, grésillement), band pass une bande autour de la fréquence. |
| **FILTER FREQUENCY** | LFO · knob 2 | 20 Hz à 20 kHz | L'endroit où le filtre travaille. |
| **FILTER Q** | LFO · knob 3 | 0,1 à 10000 | Résonance. Basse = douce, vers le knob 64 = un pic net, haute = le filtre sonne comme un ton avec une hauteur : band pass avec un Q haut et une envelope courte est un ping accordé (tom, cowbell, block). |
| **ENVELOPE MODE** | EDIT · knob 1 | EXP, LIN, CLAP | EXP : une montée rapide et une chute naturelle, comme l'oscillator. LIN : montée et chute en ligne droite. CLAP : quelques rafales courtes, comme des mains. |
| **ENVELOPE ATTACK** | EDIT · knob 3 | 0 à 5 s | EXP et LIN : la montée. CLAP : le temps pendant lequel le noise reste à plein niveau avant les rafales. |
| **ENVELOPE DECAY** | EDIT · knob 4 | 10 ms à 10 s | La chute. En CLAP il fixe aussi l'écart entre les rafales : court = un bourdonnement rapide, long = des battements séparés. |

### Mix, EQ, distorsion

| Réglage | Où | Plage | Ce que ça fait |
|---|---|---|---|
| **OSC/NOISE MIX** | FX · knob 1 | 100.00/00.00 à 00.00/100.00 | L'écran montre la part d'oscillator et la part de noise en pourcentage. 100.00/00.00 = oscillator seul, 49.61/50.39 (le milieu du knob) = les deux à plein niveau, 00.00/100.00 = noise seul. Une track neuve part de 100.00/00.00 : pas de noise tant que vous ne le bougez pas. |
| **EQ FREQUENCY** | FX · knob 2 | 20 Hz à 20 kHz | Le centre de l'unique bande d'EQ. |
| **DIST** | FX · knob 3 | 0 à 127 | Distorsion, très raide : le premier quart est une chaleur légère, au-delà du milieu c'est lourd, tout en haut c'est un fuzz. Elle est asymétrique, donc elle ajoute du volume et du mordant. |
| **EQ GAIN** | FX · knob 4 | 64 = plat ; 40 dB de chaque côté | Accentue ou coupe la bande (large, une seule cloche). L'EQ est **avant** la distorsion : accentuer puis distordre donne un son plus lourd que l'inverse. |

### Velocity : des accents qui changent le son

Le sequencer joue un step normal à environ un tiers de la velocity maximale et un step avec accent à la maximale. Les trois knobs VELOCITY (GLO · VELOCITY, knobs 1 à 3) disent à quel point chaque partie la suit.

| Réglage | Où | Ce que ça fait |
|---|---|---|
| **OSC** | GLO · knob 1 | 0 = l'oscillator ignore la velocity. Plus haut = il joue plus doucement sur les steps normaux, les accents restent au maximum. |
| **NOISE** | GLO · knob 2 | Pareil pour le noise. |
| **PITCH MOD** | GLO · knob 3 | Pareil pour la quantité de pitch mod : sur les steps normaux le mouvement se réduit. |

C'est raide : une petite valeur coupe déjà beaucoup un step normal, et à partir du knob 95 environ un step normal perd entièrement cette partie. Avec les trois à 0, un accent sonne exactement comme un step normal : l'accent ne s'entend qu'à travers ces knobs. Par exemple, une caisse claire avec VELOCITY OSC haut n'a son ton que sur les accents et ne joue que du noise sur les steps normaux.

### Output : level, pan, cut, send

| Réglage | Où | Plage | Ce que ça fait |
|---|---|---|---|
| **LEVEL** | HOME · knob 1 | du silence à environ +10 dB (défaut 101 = environ -2,5 dB) | Le volume de la track. La voix sature en pleine échelle : si ça grésille, baissez-le. |
| **PAN** | HOME · knob 2 | 0 gauche, 64 centre, 127 droite | La position dans le champ stéréo. |
| **LOW CUT** | HOME · knob 3 | 20 à 663 Hz | Retire les graves (12 dB par octave). À 20 Hz il ne fait rien d'audible. |
| **HIGH CUT** | HOME · knob 4 | 20 kHz à 1 kHz | Retire les aigus (12 dB par octave). Tout à droite = ouvert. |
| **REVERB SEND** | FX, 2e appui · knob 1 | 0 à 127 | Quelle part de la track part au reverb. |
| **DELAY SEND** | FX, 2e appui · knob 2 | 0 à 127 | Pareil pour le delay. |
| **CHORUS SEND** | FX, 2e appui · knob 3 | 0 à 127 | Pareil pour le chorus (un chorus large et plein). |

Les send sortent après les cut et le sidechain, avant le pan, et ils fonctionnent quoi que disent le D/W de PERFORM et ALL FX.

### Autour de la voix

Commun à toutes les tracks :

- **Choke group** (EDIT, ALGORITHM à droite) : un coup d'une track du groupe arrête aussitôt les autres (le hi-hat fermé arrête l'ouvert).
- **Sidechain** (FX, 2e appui) : une track d'entrée fait baisser les tracks que vous choisissez dans l'écran SIDECHAIN pendant qu'elle joue ; c'est un compresseur avec une entrée latérale ; le knob de threshold (SENDS, knob 4, ou knob 1 dans l'écran SIDECHAIN) va de 0.0 dB (tout à droite = off) jusqu'à -59 dB, puis -INF.
- **Master low cut** (PERFORM · knob 3, 20 à 663 Hz) : un low cut sur tout le mix, avant le compresseur.
- **Compresseur** (GLO · COMP) : 4:1, soft knee, attack de 0,1 à 100 ms, release de 10 à 1500 ms, threshold de -48 à 0 dB, make-up de 0 à 24 dB. Un limiter placé après lui garde la sortie sous la pleine échelle.
- **Reverb** (maintenez FX) : decay, tone, low cut, niveau de return ; une pièce granuleuse des débuts du numérique. **Delay** (maintenez HOME) : temps synchronisé (de 1/32 à 1/2), feedback, tone, TAPE (du numérique propre à la bande usée), low cut, return, ping-pong.

### Enhanced et classic

22 des 27 réglages sont ce que porte un preset Patternarium (les 21 réglages de son, level compris, plus le pan). Cinq sont des **extras de FM1 TONIC** : LOW CUT, HIGH CUT, REVERB SEND, DELAY SEND et CHORUS SEND, comme le choke group, le sidechain, la section master, les p-locks, la chance et le microtiming. En **classic** (GLO > settings > TONIC ENGINE) les cinq extras sont grisés et silencieux, ainsi que le sidechain, si bien que ce que vous construisez n'utilise que les réglages qu'un fichier `.mtpreset` porte ; les valeurs reviennent avec enhanced. Un preset Patternarium chargé garde ses valeurs exactes jusqu'à ce que vous tourniez ce knob.

### Recettes de sons

Ce sont des points de départ : changez une valeur à la fois et écoutez.


#### Kick

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 20 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +37.04 sm | RATE 39 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 56 Hz | ATTACK 0 | DECAY 72 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

AMOUNT est la profondeur de la chute et RATE sa vitesse. Pour un clic, mettez MIX 40 sur FX (MIXER), puis sur LFO : MODE HIGH PASS, FREQUENCY 2.9 kHz, et sur EDIT : DECAY 15. Pour un boom plus long, montez ENV DECAY.

#### Snare

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 15 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +12.85 sm | RATE 20 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 196 Hz | ATTACK 0 | DECAY 46 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 2.0 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | laissez tel quel | ATTACK 0 | DECAY 55 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Plus de claquement : montez le MIX. Plus de corps : baissez le MIX. Pour des ghost notes légères, mettez GLO (VELOCITY) NOISE à 30 : les steps normaux jouent le noise plus doucement et les accents le jouent à plein.

#### Hi-hat fermé

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | non audible (OSC/NOISE MIX 00.00/100.00), laissez tel quel | | | |
| **ENV** (OSCILLATOR) | non audible (OSC/NOISE MIX 00.00/100.00), laissez tel quel | | | |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 7.1 kHz | Q 22 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | laissez tel quel | ATTACK 0 | DECAY 25 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

OSC/NOISE MIX 00.00/100.00 veut dire noise seul. Baissez la fréquence de LFO pour un hi-hat plus sombre.

#### Hi-hat ouvert

Comme le hi-hat fermé, avec **EDIT DECAY 68**. Mettez les deux hi-hats dans un **choke group** pour que le fermé arrête l'ouvert : sur chacune des deux tracks, maintenez FUNC et tournez le knob 2 de EDIT vers la droite.

#### Clap

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 00.00/100.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | non audible (OSC/NOISE MIX 00.00/100.00), laissez tel quel | | | |
| **ENV** (OSCILLATOR) | non audible (OSC/NOISE MIX 00.00/100.00), laissez tel quel | | | |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.1 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | laissez tel quel | ATTACK 0 | DECAY 60 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Avec ces valeurs vous obtenez 3 à 4 rafales rapides en un dixième de seconde environ. EDIT DECAY plus bas = un bourdonnement plus serré, plus haut = des battements plus lents et séparés et une queue plus longue (75 à 85). Un peu de reverb send (FX, 2e appui: SENDS) en fait un clap de salle.

#### Tom

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +17.39 sm | RATE 30 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 120 Hz | ATTACK 0 | DECAY 65 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Utilisez le même son sur d'autres tracks avec une FREQUENCY différente (80 Hz pour un floor tom, 200 Hz pour un tom aigu).

#### Zap

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +47.62 sm | RATE 291 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.0 kHz | ATTACK 6 | DECAY 50 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Le pitch tombe de 4 octaves en 0,1 s environ et tout le zap est fini en 0,15 s environ (avec DECAY 75 il dure environ 0,6 s). Envoyez-le au delay (FX, 2e appui: SENDS) pour un laser classique.

#### Rimshot

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 49.61/50.39 | EQ FREQ 20 Hz | DIST 30 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +11.34 sm | RATE 17 ms | - |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 552 Hz | ATTACK 0 | DECAY 25 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.8 kHz | Q 40 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | laissez tel quel | ATTACK 0 | DECAY 22 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Un clic sec et court (environ 45 ms). Montez DIST pour un rim plus dur ; déplacez le MIX vers la gauche pour plus de ton.

#### Sub bass

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 35 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +6.80 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 41 Hz | ATTACK 20 | DECAY 80 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Une note grave d'environ 0,9 s avec une petite chute de pitch au début et un peu de DIST, pour qu'elle s'entende aussi sur de petites enceintes. Changez FREQUENCY (30 à 60 Hz) pour une autre note, ou raccourcissez DECAY pour un kick long.

#### Conga

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 82.68/17.32 | EQ FREQ 20 Hz | DIST 10 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +5.29 sm | RATE 19 ms | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 303 Hz | ATTACK 0 | DECAY 54 |
| **LFO** (NOISE FILTER) | MODE BAND PASS | FREQUENCY 1.6 kHz | Q 30 | - |
| **EDIT** (NOISE ENVELOPE) | MODE EXP | laissez tel quel | ATTACK 0 | DECAY 20 |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Un ton rond avec un claquement de noise très court (environ 0,2 s en tout). Montez FREQUENCY (par exemple 400 Hz) sur une autre track pour une conga aiguë.

#### Clave

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE RANDOM | AMOUNT +24.94 sm | RATE 901 Hz | - |
| **ENV** (OSCILLATOR) | WAVE SINE | FREQUENCY 583 Hz | ATTACK 0 | DECAY 50 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 0 | NOISE 0 | PITCH MOD 0 | laissez tel quel |

Un ton aigu et sec d'environ 0,15 s, avec un petit tremblement aléatoire du pitch (AMOUNT +24.94 sm, RATE 901 Hz). Changez FREQUENCY (par exemple de 400 Hz à 1 kHz) pour un autre accordage.

#### Synth keys

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 100.00/00.00 | EQ FREQ 20 Hz | DIST 70 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | laissez tel quel | | | |
| **ENV** (OSCILLATOR) | WAVE TRI | FREQUENCY 725 Hz | ATTACK 0 | DECAY 70 |
| **LFO** (NOISE FILTER) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **EDIT** (NOISE ENVELOPE) | non audible (OSC/NOISE MIX 100.00/00.00), laissez tel quel | | | |
| **GLO** (VELOCITY) | OSC 60 | NOISE 0 | PITCH MOD 65 | laissez tel quel |

Presque un piano électrique, presque un synthé : une note triangle saturée d'environ 0,7 s. Le pitch propre de la track est 725 Hz ; jouez-la sur la page ARP et utilisez OCT- / OCT+ pour les autres octaves. Avec GLO (VELOCITY) OSC 60 et PITCH MOD 65, les steps normaux sonnent plus bas que les accents.

#### Japan suspense

| Bouton | Knob 1 | Knob 2 | Knob 3 | Knob 4 |
|---|---|---|---|---|
| **FX** (MIXER) | OSC/NOISE MIX 53.55/46.45 | EQ FREQ 92 Hz | DIST 0 | EQ GAIN 64 |
| **SEL** (PITCH MOD) | SHAPE DECAY | AMOUNT +30.99 sm | RATE 23 ms | - |
| **ENV** (OSCILLATOR) | WAVE SAW | FREQUENCY 1.4 kHz | ATTACK 44 | DECAY 79 |
| **LFO** (NOISE FILTER) | MODE HIGH PASS | FREQUENCY 901 Hz | Q 68 | - |
| **EDIT** (NOISE ENVELOPE) | MODE CLAP | laissez tel quel | ATTACK 44 | DECAY 112 |
| **GLO** (VELOCITY) | OSC 82 | NOISE 32 | PITCH MOD 0 | laissez tel quel |

Un son de suspense d'environ 2,7 s : une note saw qui descend d'en haut, mêlée à du noise pulsé filtré passe-haut (EDIT MODE CLAP). Avec GLO (VELOCITY) OSC 82 les accents sonnent beaucoup plus fort que les steps normaux.

**Conseils.** Pour entendre une partie seule, tournez le MIX tout à gauche (100.00/00.00, oscillator seul) ou tout à droite (00.00/100.00, noise seul). Pour que les accents changent le son et pas seulement le volume, montez les knobs de GLO. Pour essayer une valeur sur un seul step, maintenez le step et tournez le knob (p-lock, chapitre 4). Un son que vous aimez se garde avec SAVE (chapitre 5).

## 9. Crédits

**FM1 TONIC est fait par Luigi Rossi**, le développeur et l'esprit créatif de ce firmware : la drum machine FM1 Tonic, son sequencer, les écrans, les presets et les outils web (émulateur, installateur, backup). C'est un logiciel libre sous la GNU General Public License, version 3 ; si vous partagez le firmware, vous devez partager son code source.

**Luigi Rossi en ligne :** [linktr.ee/luigirossi](https://linktr.ee/luigirossi)

LICENSING.md indique l'origine et la licence de chaque fichier. Il s'appuie sur le travail de :

- **libpo32** d'Eric Lewis (MIT) : le point de départ du code de synthèse de batterie du FM1 TONIC. Rien n'est échantillonné.
- **X0X** de Charles Vestal, le firmware dont FM1 TONIC est issu, et les pages web (émulateur, installateur, backup) ; X0X est un fork de **Felucca** de Leo Kuroshita (@kurogedelic), Hügelton Instruments : la plateforme (couche matérielle, USB, chargeur de mise à jour, installateur, stockage) et la carte de récupération FM-1-transporter.
- Le reverb et le delay sont portés depuis **9W9** de athousanddetails, basé sur **ER-99** de Matthew Cieplak (GPL-3.0). Le compresseur master suit Giannoulis, Massberg et Reiss ; le filtre master est le filtre à variables d'état TPT de Vadim Zavalishin.
- **Melodee** de keremimo et **Jangada** de zednaked : ce qu'ils ont découvert sur le second cœur du FM-1.
- Polices : **Barlow Semi Condensed** (The Barlow Project Authors), **Terminus** (Dimitar Toshkov Zhekov), **DotGothic16** (The DotGothic16 Project Authors), toutes sous SIL Open Font License.

M-VAVE et FM-1 sont des marques de leurs propriétaires respectifs. FM1 TONIC n'est pas affilié à M-VAVE, Sonic Charge ou Luigi Rossi, ni approuvé par eux.
