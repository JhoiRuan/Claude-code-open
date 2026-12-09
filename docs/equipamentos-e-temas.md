# Status de equipamentos e propostas de tema

> Parte 1: os números dos equipamentos do Bee Swarm Simulator (fontes da comunidade; o jogo é rebalanceado com frequência, então trate como ordem de grandeza). Serve para calibrar a nossa curva, não para copiar.
> Parte 2: temas originais que mantêm a lógica **base → seguidores → coleta → conversão**.

---

## PARTE 1: STATUS DE EQUIPAMENTOS

### 1.1 Ferramentas (coleta do jogador)

A ferramenta é definida por **4 números**: pólen por flor, quantidade de flores atingidas, intervalo e padrão (forma da área). A métrica que importa é **pólen por segundo = pólen × flores ÷ intervalo**.

| Ferramenta | Pólen/flor | Flores | Intervalo | Padrão | **Pólen/s** |
|---|---|---|---|---|---|
| Scooper | 2 | 2 | 0,8 s | Linha | **5** |
| Rake | 2 | 3 | 0,7 s | Linha | **8,6** |
| Clippers | 9 | 1 | 0,6 s | Único | **15** |
| Magnet | 2 | 9 | 0,8 s | Ao redor | **22,5** |
| Pulsar | 2 | 29 | 1,0 s | Ao redor | **58** |
| Electro-Magnet | 4 | 9 | 0,5 s | Ao redor | **72** |
| Bubble Wand | 6 | 16 | 0,8 s | Anel | **120** (\*) |
| Ferramenta "crescente" (\*\*) | 13 | 31–36 | 0,5 s | Crescente | **~870** |

\* O número parece alto para uma ferramenta de início; o padrão em anel provavelmente atinge menos flores na prática. Confirmar.
\*\* A fonte não nomeou claramente a ferramenta (provavelmente a Super-Scooper).

O topo de linha (por exemplo, a Dark Scythe) custa trilhões de mel mais materiais raros. A partir do meio do jogo, as ferramentas também ganham **efeitos especiais** (padrões que deixam marcas, bolhas ou chamas no campo).

**O que isso ensina sobre o design:**
- **Os eixos são trocáveis.** Clippers tem muito pólen em uma só flor; Magnet tem pouco pólen em muitas flores. Ferramentas no mesmo patamar têm "personalidades" diferentes.
- **Cada tier rende cerca de ×1,5 a ×3 de pólen/s.** O salto é grande o bastante para ser sentido logo ao comprar.
- **O padrão é a identidade visual.** A forma da área coletada é o que o jogador vê a cada clique, e é aí que mora boa parte do *game feel*.

### 1.2 Mochilas (capacidade)

| Mochila | Capacidade |
|---|---|
| Pouch | 200 |
| Jar | 750 |
| Backpack | 3.500 |
| Canister | 10.000 |
| Mega-Jug | 25.000 |
| Compressor | 50.000 |
| Elite Barrel | 125.000 |
| Port-O-Hive | 250.000 |
| Porcelain / Coconut (fim de jogo) | acima disso, com efeitos extras |

- **Cada tier é cerca de ×2 a ×4 o anterior.** A capacidade cresce mais rápido que a coleta, e isso é proposital: a viagem até a colmeia fica proporcionalmente mais rara.
- Capacidade extra também vem de cinto, adesivos, amuletos e buffs. O fim de jogo funciona com **multiplicadores** (por exemplo, amuleto ×2,5).

### 1.3 Máscaras / chapéus

- São a **peça da build** e trazem um multiplicador forte de uma cor. Uma tabela de guia cita ×1,5 para as máscaras intermediárias e ×3 para a Diamond Mask (provavelmente capacidade).
- Cada uma tem uma **passiva que conta eventos**. Exemplo: a Diamond Mask ativa algo **a cada 30 tokens azuis coletados**.
- Algumas máscaras dão uma **transformação temporária**. A Gummy Mask, por exemplo, dava +1000% de coleta, +300 de ataque e +200% de velocidade por 10 s. Foi enfraquecida em 2019 por ser forte demais, o que mostra o risco de passivas grandes.

### 1.4 Guardas, cinto, botas

- Bônus menores: % de pólen da cor, velocidade e capacidade.
- Algumas botas e cintos têm passivas de movimento (por exemplo, Coconut Haste: um coco caindo dá 1 pilha de Haste e ×1,5 de velocidade das abelhas por 2 s).
- Exemplo de guarda de fim de jogo: Crimson / Cobalt Guard (o par vermelho/azul).

### 1.5 Amuletos (atributos sorteados)

- São **rolados aleatoriamente** e o jogador pode re-rolar. Vários tipos vêm de fontes diferentes:
  - **Star Amulet**: 5 tiers, de Bronze a Supreme.
  - **Ant Amulet**: conversão e crítico.
  - **Shell Amulet**: o único com bônus de gosma e defesa.
- O Supreme Star Amulet exige **40 tipos de abelha gifted** mais 10 bilhões de mel. Ele rola 1 de 6 passivas, com 1/50 de chance de passiva dupla.
- **Design:** o fim de jogo vira *loot* com sorte. O jogador sempre tem "mais uma re-rolagem" para buscar.

### 1.6 Equipamento das abelhas (Beequips)

- Cada abelha equipa um item com atributos aleatórios. Isso permite personalizar abelhas individualmente e dá outro alvo de coleção e troca.

### 1.7 O que levar para o nosso jogo

| Slot | Nossa regra |
|---|---|
| Ferramenta | 4 números (quantidade, área, intervalo, padrão) e um efeito especial a partir do tier 4. Cerca de ×2 de rendimento por tier |
| Mochila | Cerca de ×3 por tier. Capacidade cresce mais rápido que a coleta |
| Máscara | +X% de uma cor e uma passiva "a cada N tokens" |
| Guardas/cinto/botas | Bônus aditivos pequenos e uma passiva de movimento |
| Amuleto | Atributos rolados e re-rolagem, só no fim de jogo |
| Equipamento do seguidor | Um por seguidor, atributos rolados |

**Regra de sanidade:** equipamentos **somam** dentro da mesma categoria. Só buffs temporários e máscaras **multiplicam**. Assim o fim de jogo não explode.

---

## PARTE 2: TEMAS ORIGINAIS

O esqueleto que todos os temas precisam preencher:

| Papel no sistema | No Bee Swarm |
|---|---|
| **Base** (os slots) | Colmeia |
| **Seguidores** | Abelhas |
| **Recurso coletado** (vai para a mochila) | Pólen |
| **Recurso convertido** (a moeda) | Mel |
| **Campos** | Campos de flores |
| **3 afinidades** | Vermelho / Azul / Branco |
| **Tokens** | Tokens de habilidade |
| **"Token Link"** (coleta tudo) | Token Link |
| **Inimigos** | Aranhas, joaninhas etc. |
| **NPCs de missão** | Ursos |

### Tema 1: **Vagalumes** (Bosque Noturno)
- **Base:** um Lampião-Ninho, com slots que acendem quando ocupados.
- **Seguidores:** vagalumes de várias espécies.
- **Coleta → conversão:** *néctar luminoso* de flores e cogumelos bioluminescentes → **Luz** (frascos de luz).
- **Afinidades:** **Âmbar** (calor, ataque), **Ciano** (calma, coleta e conversão), **Violeta** (mística, multiplicadores).
- **"Token Link":** *Constelação*. Ao pegar o token, todos os tokens do chão se ligam por linhas de luz e voam até você em sequência.
- **Inimigos:** mariposas, sapos, corujas (chefe).
- **NPCs:** animais noturnos, como texugo, raposa e coruja anciã.
- **Por que funciona:** o cenário escuro faz **cada efeito brilhar**, e o *juice* sai quase de graça. Visual único na plataforma.

### Tema 2: **Dragõezinhos** (Ninho de Dragões)
- **Base:** um ninho na montanha, com ovos nos slots.
- **Seguidores:** filhotes de dragão.
- **Coleta → conversão:** *brasas/cristais* de jardins de cristal → **Ouro** (dragões guardam tesouro).
- **Afinidades:** **Fogo** (ataque, crítico), **Gelo** (coleta, conversão, lentidão nos inimigos), **Tempestade** (velocidade, cadeia de raios).
- **"Token Link":** *Rugido*. Um rugido em onda puxa todos os tokens.
- **Inimigos:** cavaleiros de brinquedo, golens, grifo (chefe).
- **Por que funciona:** dragões têm apelo enorme, e o combate e os elementos encaixam naturalmente nas três afinidades.

### Tema 3: **Fantasminhas** (Mansão Assombrada)
- **Base:** uma mansão cujas janelas são os slots.
- **Seguidores:** fantasminhas fofos.
- **Coleta → conversão:** *névoa/ectoplasma* de jardins assombrados → **Almas-doces** (balas).
- **Afinidades:** **Abóbora** (laranja), **Espectro** (azul), **Sombra** (roxo).
- **"Token Link":** *Assombração*. Os tokens "atravessam paredes" até você.
- **Por que funciona:** humor e fofura, e a estética de Halloween funciona o ano todo.

### Tema 4: **Drones** (Ferro-Velho Futurista)
- **Base:** uma estação de carregamento, com docas nos slots.
- **Seguidores:** mini-drones e robôs.
- **Coleta → conversão:** *sucata/minério* → **Energia** (baterias).
- **Afinidades:** **Laser** (vermelho), **Elétrico** (azul), **Plasma** (verde).
- **"Token Link":** *Ímã Magnético*.
- **Por que funciona:** progressão "tecnológica" muito clara (peças melhores) e público que gosta de *tycoon*.

### Tema 5: **Recife** (Fundo do Mar)
- **Base:** um coral-lar.
- **Seguidores:** peixinhos, cavalos-marinhos, águas-vivas.
- **Coleta → conversão:** *plâncton* de campos de algas → **Pérolas**.
- **Afinidades:** **Coral** (vermelho), **Abissal** (azul escuro), **Espuma** (branco).
- **"Token Link":** *Redemoinho*, que puxa tudo em espiral.
- **Por que funciona:** movimento submarino suave combina com o "molejo". O desafio é a câmera e o movimento em 3D.

### Tema 6: **Confeitaria** (Reino dos Doces)
- **Base:** um forno-casa.
- **Seguidores:** bonequinhos de biscoito e gotas de chocolate.
- **Coleta → conversão:** *açúcar/frutas* de campos de frutas e cana → **Doces** (bolos e balas).
- **Afinidades:** **Morango**, **Mirtilo**, **Baunilha**.
- **"Token Link":** *Chantilly*, uma onda de creme que recolhe tudo.
- **Por que funciona:** apelo infantil forte e visual colorido. Risco: é parecido com muitos jogos existentes.

### Tema 7: **Espíritos do Bosque** (Fadas)
- **Base:** uma árvore-mãe.
- **Seguidores:** fadas e espíritos (folha, flor, pedra).
- **Coleta → conversão:** *orvalho* → **Poções**.
- **Afinidades:** **Flor**, **Água**, **Pedra**.
- **"Token Link":** *Brisa*.
- **Por que funciona:** visual calmo e mágico, com muito espaço para efeitos de partículas.

### Tema 8: **Estrelinhas** (Espaço)
- **Base:** uma nave-mãe.
- **Seguidores:** mini-aliens ou satélites.
- **Coleta → conversão:** *poeira estelar* de asteroides e planetas pequenos → **Estrelas** (energia).
- **Afinidades:** **Solar**, **Lunar**, **Nebulosa**.
- **"Token Link":** *Buraco Negro*, que suga tudo com uma distorção visual.
- **Por que funciona:** mapa por planetas, gravidade diferente por campo e um efeito de sucção muito satisfatório.

---

## Recomendação

| Tema | Originalidade | *Juice* fácil | Apelo Roblox | Encaixe 3 afinidades | Esforço de arte |
|---|---|---|---|---|---|
| **Vagalumes** | ★★★★★ | ★★★★★ | ★★★★ | ★★★★ | ★★ (luz faz o trabalho) |
| **Dragõezinhos** | ★★★★ | ★★★★ | ★★★★★ | ★★★★★ | ★★★★ |
| Fantasminhas | ★★★★ | ★★★★ | ★★★★ | ★★★ | ★★★ |
| Drones | ★★★ | ★★★ | ★★★★ | ★★★★ | ★★★ |
| Estrelinhas | ★★★★ | ★★★★★ | ★★★ | ★★★★ | ★★★ |
| Recife | ★★★★ | ★★★ | ★★★ | ★★★ | ★★★★ |
| Fadas | ★★★ | ★★★★ | ★★★ | ★★★★ | ★★★ |
| Confeitaria | ★★ | ★★★ | ★★★★ | ★★★ | ★★★ |

**Minha sugestão:**
- **Vagalumes** é o melhor para um primeiro projeto. A sensação "smooth" que você quer vem quase toda da iluminação: cada token, coleta e número brilhando no escuro. A arte também pode ser simples, com formas básicas e *Neon*/*PointLight* no Roblox.
- **Dragõezinhos** é a opção de maior apelo comercial, mas pede mais arte (modelos de dragão) e mais trabalho de combate.

---

## Fontes

- [Wiki: Bags](https://bee-swarm-simulator.fandom.com/wiki/Bags) · [Tools](https://bee-swarm-simulator.fandom.com/wiki/Tools) · [Pulsar](https://bee-swarm-simulator.fandom.com/wiki/Pulsar) · [Dark Scythe](https://bee-swarm-simulator.fandom.com/wiki/Dark_Scythe) · [Porcelain Dipper](https://bee-swarm-simulator.fandom.com/wiki/Porcelain_Dipper) · [Coconut Canister](https://bee-swarm-simulator.fandom.com/wiki/Coconut_Canister)
- [Wiki: Diamond Mask](https://bee-swarm-simulator.fandom.com/wiki/Diamond_Mask) · [Gummy Mask](https://bee-swarm-simulator.fandom.com/wiki/Gummy_Mask) · [Hats](https://bee-swarm-simulator.fandom.com/wiki/Category:Hats) · [Coconut Belt](https://bee-swarm-simulator.fandom.com/wiki/Coconut_Belt)
- [Wiki: Star Amulet](https://bee-swarm-simulator.fandom.com/wiki/Star_Amulet) · [Amulet](https://bee-swarm-simulator.fandom.com/wiki/Amulet)
- [TechWiser: player mechanics](https://techwiser.com/bee-swarm-simulator-player-mechanics-guide/) · [stats mechanics](https://techwiser.com/bee-swarm-simulator-stats-mechanics-guide/) · [amulets](https://techwiser.com/bee-swarm-simulator-amulets-list-stats/) · [beequips](https://techwiser.com/all-bee-swarm-simulator-beequips/)
- [Sportskeeda: Diamond Mask guide](https://sportskeeda.com/roblox-news/bee-swarm-simulator-diamond-mask-guide) · [5 best items](https://sportskeeda.com/roblox-news/5-best-items-to-use-in-roblox-bee-swarm-simulator)
- [GGWTB: best amulet stats](https://ggwtb.com/blog/bee-swarm-simulator-best-amulet-stats-all-7-amulets-best-ssa-by-color) · [Ofzen&Computing: item order](https://ofzenandcomputing.com/bee-swarm-simulator-item-order-guide/)
