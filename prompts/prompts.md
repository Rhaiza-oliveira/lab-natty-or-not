# Prompts utilizados

## 1. Claude (texto e roteiro)
Pedi ao Claude para criar uma história infantil curta, em português, com uma raposinha que se perde na floresta e recebe ajuda de outros animais. A lição é que pedir ajuda não é vergonha. Também pedi para dividir o texto em páginas e descrever a cena de cada uma.

Em seguida, pedi ao Claude para transformar cada cena em um prompt em inglês para o Stable Diffusion, mantendo a **mesma descrição dos personagens** em todas as páginas.

## 2. Stable Diffusion XL (imagens)
**Ferramenta:** Fooocus 2.5.5 (local) · **Modelo:** Juggernaut XL v8 · **Proporção:** 1152×896 · **Guidance:** 4 · **Estilos do Fooocus:** nenhum

> No Fooocus, `(texto:1.5)` aumenta o peso de uma parte do prompt. Usei isso para "forçar" o modelo a dar destaque ao que mais importava em cada cena.

### Descrições fixas dos personagens
- **{Lumi}:** `a tiny cute red fox kit, fluffy bright orange fur, white chest and white muzzle, dark brown little legs, big amber eyes, white tip on a bushy tail`
- **{Mamãe}:** `an adult red fox mother with thick orange fur and white chest`

### Estilo (adicionado ao fim de todos os prompts)
`award-winning wildlife photography, photorealistic, highly detailed fur, soft natural light, shallow depth of field, 85mm lens, warm magical storybook atmosphere`

### Prompt negativo (base, em todas as cenas)
`cartoon, anime, drawing, painting, illustration, 3d render, CGI, text, letters, words, watermark, signature, logo, frame, border, human, person, extra legs, extra tail, extra limbs, deformed, mutated, blurry, low quality, dog, cat, wolf`

### Prompts finais de cada cena
| Página | Prompt | Negativo extra |
|---|---|---|
| Capa | `{Lumi} sitting in a magical forest clearing at golden hour, looking at the viewer, sun rays through tall trees, ferns and moss, empty space at the top` | |
| 1 | `(two foxes, a big adult mother red fox lying down and her tiny fox kit beside her:1.5), {Lumi} snuggled next to {Mamãe}, resting together at the entrance of a den among the thick mossy roots of a huge ancient oak tree, morning light` | `single fox, one fox, three foxes` |
| 2 | `(a young red fox cub with a long pointed snout, narrow muzzle, black-backed pointed ears and black legs:1.3), bright orange fur, white chest, white tip on a bushy tail, side view, leaping playfully through a green forest, chasing (a bright blue butterfly flying just in front of its snout:1.25), the fox looking up at the butterfly, both clearly visible, morning sunlight, motion` | `butterfly on fox, blue fox, blue fur, flowers close-up, macro, no fox, kitten, cat face, short snout, round face, flat face` |
| 3 | `{Lumi} standing alone among tall dark trees in a deep forest, looking around confused, misty, small and lost, wide shot` | |
| 4 | `{Lumi} sitting sadly on the forest floor among fallen leaves, ears down, sad eyes, soft light from above` | |
| 5 | `(a cute red squirrel:1.5) sitting on a low tree branch, (squirrel with tufted ears, small rodent body, long fluffy curved tail, tiny paws holding an acorn:1.3), looking down curiously at the camera, low angle view from the ground, sunny forest` | `fox, fox kit, canine, cat, dog` |
| 6 | `(a big tawny owl:1.5) perched on a mossy branch, (bird with brown speckled feathers, huge round dark eyes, small hooked beak, folded wings:1.3), looking down wisely at the camera, low angle view, orange sunset light in the forest, dusk` | `fox, fox kit, canine, mammal, fur, cat, dog, ears` |
| 7 | `(one gentle young roe deer with white spots:1.5) standing in a shallow forest stream with stepping stones, (long thin legs, hooves, big dark kind eyes, large ears:1.3), looking down gently at the camera, low angle view from the stones, evening blue light` | `fox, fox kit, canine, two deer, deer family, herd, cat, dog` |
| 8 | `{Lumi} walking on a forest path at night illuminated by hundreds of glowing fireflies, magical bokeh lights, dark blue night` + **pós-edição em Python** (veja abaixo) | |
| 9 | `{Lumi} and {Mamãe} nuzzling each other lovingly in front of a huge ancient oak tree, moonlight, emotional reunion` | |
| 10 | `(two foxes sleeping with eyes closed:1.5), (a big adult mother red fox and her tiny fox kit:1.3), {Lumi} sleeping peacefully curled up against {Mamãe} inside a cozy den, the mother's bushy tail wrapped around the kit, warm soft light` | `open eyes, looking at camera, single fox, one fox, three foxes` |

## 3. Correções: o que deu errado e como resolvi

Gerei de 3 a 4 versões de cada cena e revisei todas. Vários prompts precisaram de ajustes:

### 🦊 "Todo mundo virou raposa" (páginas 5, 6 e 7)
**Prompt original:** `{Lumi} looking up at a friendly red squirrel sitting on a low tree branch...` (o mesmo modelo para a coruja e o cervo)

**Problema:** nas 9 imagens, o esquilo, a coruja e o cervo saíram como **raposas**. A descrição longa e detalhada da Lumi "dominava" o prompt, e o modelo misturava os animais.

**Correção:** o outro animal virou o **protagonista do prompt**, com peso `:1.5` e uma descrição física própria (orelhas com tufos, penas, cascos...). A cena passou a ser mostrada **"pelos olhos da Lumi"**, com o animal olhando para a câmera, e `fox` foi para o prompt negativo.

### 🦌 Cervo e raposa juntos (página 7)
**Tentativa 2:** `(a gentle young roe deer fawn with white spots:1.5) ... and next to it a much smaller red fox kit` gerou **dois cervos**, uma mãe com o filhote, e nenhuma raposa.

**Tentativa 3:** `(a small orange red fox kit:1.4) ... and (one gentle young roe deer with white spots:1.3)` gerou **raposas com pintinhas de cervo**: o modelo fundiu as duas espécies.

**Correção final:** o cervo sozinho, visto pelos olhos da Lumi, no mesmo estilo das páginas 5 e 6.

> 💡 **Aprendizado:** o Stable Diffusion tem muita dificuldade de colocar **duas espécies diferentes** na mesma imagem. As características de uma "vazam" para a outra.

### 👩‍👧 Mamãe sumida (páginas 1 e 10)
**Prompt original:** `{Lumi} and {Mamãe} resting together at the entrance of a den...`

**Problema:** na página 1, só a Lumi apareceu nas 3 versões. Na página 10, as raposas estavam de olhos abertos.

**Correção:** comecei o prompt com `(two foxes, a big adult mother red fox ... and her tiny fox kit:1.5)` e `(two foxes sleeping with eyes closed:1.5)`, e coloquei `single fox, open eyes` no negativo.

### 🦋 Borboleta pequena demais (página 2)
**Prompt original:** `{Lumi} running and jumping playfully after a bright blue butterfly in a green forest, motion, morning sunlight`

**Problema:** a borboleta saiu minúscula, no canto da imagem, ou nem apareceu. Como ela é o motivo de a Lumi se perder, precisava estar bem visível.

**Tentativa 2:** coloquei a borboleta no começo do prompt, com peso alto: `(a large bright blue morpho butterfly flying in the foreground, clearly visible, in sharp focus:1.5), {Lumi} leaping playfully behind it...`

➡️ **Passou do ponto:** a borboleta tomou a imagem inteira e **a Lumi desapareceu**. Saíram 4 fotos de borboletas pousadas em flores.

**Correção final:** a Lumi voltou a ser a protagonista, e a borboleta entrou com **peso moderado (`:1.25`)** e uma posição bem definida: `chasing (a bright blue butterfly flying just above its nose:1.25), the fox kit looking up at the butterfly, both clearly visible`. No negativo, `blue fox, blue fur, butterfly on fox, macro, no fox` evita a mistura e o "close de borboleta".

> 💡 **Aprendizado:** o peso funciona como um volume. Se for baixo demais, o detalhe some; se for alto demais, ele "engole" o resto da cena.

### 🐱 Raposa com cara de gato (página 2, revisão)
**Problema:** olhando de novo a imagem escolhida, a Lumi parecia um **gatinho**: cara redonda, focinho curto e olhos enormes. Palavras como `tiny cute kit` e `big eyes` puxam o modelo para filhotes de gato. Revisei as 11 versões já geradas: nas que a raposa estava fiel, a borboleta era minúscula, e nas que a borboleta aparecia bem, a raposa tinha cara de gato.

**Correção:** em vez da descrição padrão da Lumi, descrevi a **anatomia que diferencia uma raposa de um gato**, com peso: `(a young red fox cub with a long pointed snout, narrow muzzle, black-backed pointed ears and black legs:1.3)`. Pedi também `side view` (de perfil, o focinho aparece melhor) e coloquei `kitten, cat face, short snout, round face, flat face` no negativo.

> 💡 **Aprendizado:** "fofo" e "olhos grandes" fazem o modelo aproximar qualquer filhote de um gatinho. Para manter o animal fiel, é preciso descrever as partes do corpo que o tornam único.

### ✨ Poucos vaga-lumes (página 8)
**Prompt original:** `{Lumi} walking on a forest path at night illuminated by hundreds of glowing fireflies, magical bokeh lights, dark blue night`

**Problema:** a história fala em "centenas de vaga-lumes", mas as imagens tinham só umas 5 a 10 luzinhas.

**Tentativa 2:** `(hundreds of tiny glowing yellow fireflies filling the air all around, everywhere in the scene:1.5), (the path lit by the glow of countless fireflies:1.3)`

➡️ **O brilho "contaminou" a raposa:** o pelo da Lumi ficou amarelo, com aspecto de purpurina, e os vaga-lumes viraram **insetos visíveis** em vez de pontos de luz.

**Tentativa 3:** troquei "fireflies" por `(the air filled with countless tiny warm glowing points of light floating among the trees:1.25), long exposure firefly photography`, e coloquei `yellow fur, glitter, glowing fur, visible insects` no negativo.

➡️ A Lumi voltou ao normal, mas **as luzes sumiram completamente**.

**Solução final: pós-edição.** Usei a melhor imagem da primeira rodada, em que a Lumi estava perfeita e havia alguns vaga-lumes, e **adicionei cerca de 220 vaga-lumes com um script em Python** ([scripts/vagalumes_overlay.py](../scripts/vagalumes_overlay.py)). O script desenha pontos de luz amarelados com brilho suave (desfoque gaussiano) e mistura tudo à foto no modo *screen*, como a luz se soma numa fotografia real. Os pontos evitam o rosto da Lumi, e alguns ficam maiores e desfocados, como se estivessem mais perto da câmera.

> 💡 **Aprendizado:** nem tudo precisa sair pronto da IA. Combinar a imagem gerada com uma edição simples foi mais rápido e deu mais controle do que insistir no prompt.
