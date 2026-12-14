# Prompts utilizados

## 1. Claude (texto e roteiro)
Pedi ao Claude para criar uma história infantil curta, em português, com uma raposinha que se perde na floresta e recebe ajuda de outros animais. A lição é que pedir ajuda não é vergonha. Também pedi para dividir o texto em páginas e descrever a cena de cada uma.

Em seguida, pedi ao Claude para transformar cada cena em um prompt em inglês para o Stable Diffusion, mantendo a **mesma descrição dos personagens** em todas as páginas.

## 2. Stable Diffusion XL (imagens)
**Ferramenta:** Fooocus 2.5.5 (local) · **Modelo:** Juggernaut XL v8 · **Proporção:** 1152×896 · **Guidance:** 4

### Descrições fixas dos personagens
- **Lumi:** `a tiny cute red fox kit, fluffy bright orange fur, white chest and white muzzle, dark brown little legs, big amber eyes, white tip on a bushy tail`
- **Mamãe Raposa:** `an adult red fox mother with thick orange fur and white chest`

### Estilo (adicionado ao fim de todos os prompts)
`award-winning wildlife photography, photorealistic, highly detailed fur, soft natural light, shallow depth of field, 85mm lens, warm magical storybook atmosphere`

### Prompt negativo
`cartoon, anime, drawing, painting, illustration, 3d render, CGI, text, letters, words, watermark, signature, logo, frame, border, human, person, extra legs, extra tail, extra limbs, deformed, mutated, blurry, low quality, dog, cat, wolf`

### Cenas
| Página | Cena |
|---|---|
| Capa | `{Lumi} sitting in a magical forest clearing at golden hour, looking at the viewer, sun rays through tall trees, ferns and moss` |
| 1 | `{Lumi} and {Mamãe} resting together at the entrance of a den among the thick mossy roots of a huge ancient oak tree, morning light` |
| 2 | `{Lumi} running and jumping playfully after a bright blue butterfly in a green forest, motion, morning sunlight` |
| 3 | `{Lumi} standing alone among tall dark trees in a deep forest, looking around confused, misty, small and lost, wide shot` |
| 4 | `{Lumi} sitting sadly on the forest floor among fallen leaves, ears down, sad eyes, soft light from above` |
| 5 | `{Lumi} looking up at a friendly red squirrel sitting on a low tree branch, sunny forest` |
| 6 | `{Lumi} looking up at a big tawny owl with huge round eyes perched on a branch, orange sunset sky, dusk` |
| 7 | `{Lumi} carefully stepping on stones crossing a small forest stream, a gentle young deer beside it, evening blue light` |
| 8 | `{Lumi} walking on a forest path at night illuminated by hundreds of glowing fireflies, magical bokeh lights` |
| 9 | `{Lumi} and {Mamãe} nuzzling each other lovingly in front of a huge ancient oak tree, moonlight, emotional reunion` |
| 10 | `{Lumi} sleeping peacefully curled up against {Mamãe} inside a cozy den, the mother's bushy tail wrapped around the kit` |
