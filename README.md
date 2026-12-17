# 🦊 Lumi, a Raposinha que se Perdeu

## 📒 Descrição
Um livro infantil ilustrado, criado com IA generativa, sobre uma raposinha que se perde na floresta e volta para casa com a ajuda de um esquilo, uma coruja, um cervo e muitos vaga-lumes. A lição da história: **quando a gente se perde, não tem vergonha nenhuma em pedir ajuda.**

As ilustrações seguem o estilo de **fotografia de natureza realista**, ligado ao tema do desafio: *dá para saber que foi feito por IA?*

## 🤖 Tecnologias Utilizadas
- **Claude (Anthropic):** criação da história, divisão em páginas e escrita dos prompts de imagem
- **Stable Diffusion XL**, pelo **Fooocus** rodando localmente, com o modelo **Juggernaut XL v8**: geração das ilustrações
- **Python:** script para gerar todas as cenas automaticamente e pós-edição da página 8 (vaga-lumes)
- **Git e GitHub:** versionamento e publicação

## 🧐 Processo de Criação
1. **História:** com o Claude, defini a personagem, a lição e um roteiro de 10 páginas mais a capa ([texto completo](historia/livro.md)).
2. **Consistência:** escrevi uma descrição fixa da Lumi e da Mamãe Raposa, repetida em todos os prompts, para que as personagens saíssem parecidas em todas as páginas.
3. **Geração:** cada cena foi gerada várias vezes no Stable Diffusion, e eu escolhi a melhor versão de cada uma.
4. **Revisão e correções:** revisei cada imagem e reescrevi os prompts que não funcionaram (veja abaixo).
5. **Prompts:** todos os prompts usados, inclusive os que deram errado, estão em [prompts/prompts.md](prompts/prompts.md).

## 🚀 Resultados

<p align="center"><img src="imagens/00_capa.jpg" width="600" alt="Capa: Lumi sentada na floresta ao entardecer"></p>

| | |
|---|---|
| ![Página 1](imagens/01_toca.jpg)<br>**1.** No pé de um carvalho bem velhinho, morava Lumi com a mamãe Raposa. | ![Página 2](imagens/02_borboleta.jpg)<br>**2.** Uma borboleta azul passou voando bem pertinho do nariz de Lumi. |
| ![Página 3](imagens/03_perdida.jpg)<br>**3.** Lumi olhou para um lado, olhou para o outro. Ela estava perdida. | ![Página 4](imagens/04_triste.jpg)<br>**4.** Lumi sentou no chão da floresta e sentiu vontade de chorar. |
| ![Página 5](imagens/05_esquilo.jpg)<br>**5.** Tico, o esquilo: "Siga em direção ao sol!" | ![Página 6](imagens/06_coruja.jpg)<br>**6.** Dona Coruja: "Siga o riacho, pequena." |
| ![Página 7](imagens/07_riacho.jpg)<br>**7.** Bento, o cervo gentil, caminhou ao lado dela. | ![Página 8](imagens/08_vagalumes.jpg)<br>**8.** Centenas de vaga-lumes iluminaram o caminho. |
| ![Página 9](imagens/09_reencontro.jpg)<br>**9.** Lá estava o carvalho velho, e a mamãe Raposa! | ![Página 10](imagens/10_dormindo.jpg)<br>**10.** "Quando a gente se perde, não tem vergonha nenhuma em pedir ajuda." |

📖 [Leia a história completa](historia/livro.md)

## 🛠️ Desafios: quando a IA erra
Um dos grandes desafios desse projeto foi conseguir fazer a IA desenhar o que queria, o que eu planejei para determinada cena, e não o que ela achava que a cena deveria conter.
Abaixo estão algumas situações que ocorreram durante a elaboração do projeto:

- **Todo mundo virou raposa:** na primeira versão, o esquilo, a coruja e o cervo saíram como raposas, porque a descrição detalhada da Lumi dominava o prompt. A solução foi tornar cada animal o protagonista da sua própria cena, mostrada "pelos olhos da Lumi".
- **Duas espécies na mesma foto:** ao tentar colocar a raposa e o cervo juntos, o modelo criou **raposas com pintinhas de cervo**.
- **Detalhes que somem:** a mamãe Raposa e a borboleta azul apareciam pequenas ou nem apareciam. Resolvi ajustando o peso dessas partes no prompt, por exemplo com `(texto:1.25)`. Mas com peso demais, a borboleta "engoliu" a cena e a Lumi sumiu!
- **Raposa com cara de gato:** revisando o livro, percebi que a Lumi da página 2 parecia um gatinho. Refiz a cena descrevendo o que torna uma raposa única (focinho comprido, orelhas pretas atrás, patas escuras) e coloquei `kitten, cat face` no prompt negativo.
- **Vaga-lumes:** com peso alto, o brilho deixou o pelo da Lumi com aspecto de purpurina; com outra descrição, as luzes sumiram. A solução foi uma **pós-edição em Python**, que adicionou cerca de 220 vaga-lumes à melhor imagem ([script](scripts/vagalumes_overlay.py)).

Todos os prompts, antes e depois de cada correção, estão em [prompts/prompts.md](prompts/prompts.md).

## 💭 Reflexão
As imagens ficaram tão realistas que parecem fotos de natureza de verdade. Ou seja, são bem **"natty"**! Mas o processo mostrou que a IA não faz tudo sozinha: foi preciso revisar cada imagem com olhar crítico, entender por que ela errava e reescrever os prompts várias vezes. A IA generativa é uma ferramenta poderosa, e quem dá direção, critério e criatividade ao resultado continua sendo a pessoa por trás dela.


## ⚖️ O que é o peso no Prompt
Ao escrever um prompt, a inteligência artificial não confere a mesma atenção a todas as palavras, então o peso é uma forma de dizer para a IA "prestar mais atenção em determinada parte".
Nas ferramentas utilizadas - no Fooocus (a ferramenta que uso para rodar o Stable Diffusion nos meus projetos) - isso precisa ser feito com **parênteses e um número**, onde o número vai conferir o peso para determinado trecho.

Exemplo da borboleta da página 2:

|Tentativa     |Peso          |Resultado    |
|--------------|--------------|-------------|
|Primeira      |1.0           |Borboleta minúscula |
|Segunda       |1.5           |Borboleta "tomou" a cena a raposa sumiu |
|Terceira      |1.25          |Equilíbrio entre personagens |


## Continuação

📖 Esta história virou um livro interativo:
- [Ler o livro](https://rhaiza-oliveira.github.io/lumi-livro-interativo/)
- [Ver o código](https://github.com/Rhaiza-oliveira/lumi-livro-interativo)
