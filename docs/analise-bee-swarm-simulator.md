# Bee Swarm Simulator: análise de design e engenharia reversa dos sistemas

> **Escopo.** Este documento estuda o *design* do Bee Swarm Simulator (Onett, Roblox, 2018): o loop, a progressão, os atributos e as habilidades. Usa só informação pública (wikis da comunidade, guias, observação do jogo). Não envolve descompilar o cliente nem extrair assets.
>
> A **Parte II** traduz o que foi aprendido num **projeto original do mesmo gênero** (coletor/idle com enxame). Ela tem nomes, números, arte e conteúdo próprios. Não é uma cópia de abelhas, ursos, mapa ou visual do jogo original, que são propriedade do autor.
>
> **Sobre os números.** O jogo é rebalanceado com frequência e as fontes da comunidade às vezes se contradizem. Os valores citados da Parte I servem de ordem de grandeza. Confira na wiki atual antes de usar qualquer um como referência exata.

---

## PARTE I: ENGENHARIA REVERSA (como o jogo funciona)

### 1. Loop central

```
 ┌──────────────┐  coleta   ┌───────────────┐  enche   ┌───────────┐
 │  CAMPO (cor) │ ────────▶ │ PÓLEN (mochila│ ───────▶ │  COLMEIA  │
 │ flores c/    │           │  capacidade)  │          │ converte  │
 │ níveis       │◀───────── └───────────────┘          │ pólen→mel │
 └──────────────┘  volta                               └─────┬─────┘
        ▲                                                    │ mel
        │      ┌──────────────┐   compra   ┌────────────────┐│
        └──────│ ACESSO A NOVOS│◀──────────│ LOJAS / OVOS / ││
               │ CAMPOS (portões│           │ MISSÕES/ITENS  │◀┘
               │ por nº abelhas)│           └────────────────┘
               └──────────────┘
```

1. O jogador entra num **campo** de flores. O jogador (com a ferramenta) e as abelhas coletam **pólen**.
2. O pólen vai para a **mochila**. Quando ela enche, o jogador volta à **colmeia** e o pólen vira **mel** ao longo do tempo.
3. O mel compra **ovos** (novas abelhas), **equipamentos** e **acesso**. Missões dos NPCs dão itens, consumíveis e mais abelhas.
4. Mais abelhas e mais equipamento abrem campos melhores, que exigem uma quantidade mínima de abelhas (os *bee gates*). O ciclo recomeça numa escala maior.

O loop é **incremental**: cada volta multiplica a anterior. O mel cresce de forma quase exponencial e os preços acompanham (uma mochila de meio de jogo, como a Porcelain Port-O-Hive, custa cerca de 250M de mel).

### 2. Gráficos e direção de arte

- **Low-poly e saturado.** Peças do Roblox com cores chapadas e pouca textura. As abelhas são esferas/cápsulas com olhos grandes, estilo *chibi*.
- **Linguagem de cor funcional.** A cor é informação, não só estética:
  - **Vermelho**: flores, abelhas e equipamentos de "ataque/ativo".
  - **Azul**: "coleta/passivo/conversão".
  - **Branco/Incolor**: generalista.
  - O jogador sabe que campo usar só pela paleta do campo e da colmeia.
- **Tokens flutuantes.** As habilidades aparecem como ícones circulares no chão do campo, e o jogador precisa andar até eles para coletar. A interface vira mecânica: o jogo exige movimento ativo.
- **Feedback numérico.** Números de pólen sobem de cada flor (com cor por tipo e crítico destacado). Isso dá a sensação de que o jogo é "suculento".
- **Flores com altura.** Uma flor coletada encolhe e cresce de novo com o tempo. Isso mostra o "esgotamento" do campo e incentiva rotação dentro dele.
- **Mundo vertical.** Campos melhores ficam em níveis mais altos do mapa, e o progresso se vê subindo a montanha.

### 3. Atributos das abelhas

Cada abelha tem estatísticas-base definidas pela espécie:

| Atributo | O que faz | Exemplo (Basic Bee) |
|---|---|---|
| **Energia** | "Estamina": gasta ao coletar e atacar. Com 0, a abelha volta à colmeia para descansar | 20 |
| **Velocidade de movimento** | Deslocamento no campo | 14 |
| **Ataque** | Dano em monstros | 1 |
| **Coleta** | X pólen a cada Y segundos | 10 pólen / 4 s |
| **Conversão** | X mel a cada Y segundos na colmeia | 80 / 4 s |
| **Cor** | Vermelha, Azul ou Incolor: bônus de cor e sinergia com a colmeia | Incolor |
| **Raridade** | Comum → Rara → Épica → Lendária → Mítica, mais Evento | Comum |

Os valores crescem com a raridade (por exemplo, uma abelha de evento de combate com Energia 50, Velocidade 17,5 e Ataque 9).

**Nível da abelha (1–25+).** O nível sobe com **Bond** (vínculo), ganho ao alimentar com *treats* e frutas. Cada nível aumenta a coleta e o ataque. A **diferença de nível entre abelha e monstro** escala o dano, o que trava conteúdo por nível médio da colmeia.

**Gifted (presenteada).** Uma versão rara de cada abelha que dá:
- um **bônus para a colmeia inteira** (por exemplo, +% velocidade de conversão, +% capacidade), único por espécie;
- versões melhoradas das habilidades ou **habilidades extras** (por exemplo, Inspire vindo de abelhas gifted básicas).

As Gifted são a "coleção" de longo prazo: ter cada espécie gifted vale mais do que ter muitas cópias.

**Royal Jelly / Ovos.** A geleia re-sorteia a espécie de um slot e mantém o bond. Há uma pequena chance de gifted (cerca de 1/287 segundo a wiki) e itens "estrela" garantem gifted. Isso cria um *gacha* com moeda do jogo.

**Mutações.** Um bônus aleatório e permanente numa estatística de uma abelha (por exemplo, +% ataque, +% taxa de habilidade). É mais uma camada de *min-max*.

### 4. Equilíbrio de cores (a decisão estratégica principal)

A **cor da colmeia** é a principal decisão de build. Cada abelha da mesma cor amplia os bônus daquela cor, e a decisão pesa mais com o tempo:

| Colmeia | Identidade | Estilo de jogo |
|---|---|---|
| **Azul** | Coleta passiva, bolhas, conversão | Forte no início, perdoa jogo menos ativo |
| **Vermelha** | Chamas, marcas, críticos, combate | Exige jogo ativo e consumíveis para alcançar o pico |
| **Branca/Mista** | Boosts de campo e multiplicadores gerais | Teto alto no fim de jogo, exige muitos recursos |

**Por que funciona.** Cada cor tem **habilidades que só sinergizam entre si**: as chamas vermelhas são potenciadas por outras abelhas vermelhas e as bolhas azuis por outras azuis. A especialização é recompensada sem proibir colmeias mistas. As abelhas incolores atuam como "suporte universal".

### 5. Equipamentos

Os slots são separados, e cada um tem papel próprio:

| Slot | Papel principal | Observação de design |
|---|---|---|
| **Ferramenta** | Pólen coletado pelo jogador (área, quantidade, cor) | Ferramentas de alto nível geram **efeitos especiais** (padrões de coleta, marcas) |
| **Mochila** | Capacidade de pólen | O "gargalo" que dita a frequência de volta à colmeia |
| **Máscara/Chapéu** | Grande multiplicador de cor + efeito de conversão | Peça de identidade da build (vermelha/azul/branca) |
| **Guardas, cinto, botas** | Bônus de cor, velocidade e capacidade | Complementos |
| **Amuletos** | Atributos aleatórios rolados (com re-rolagem) | *Endgame* com RNG |
| **Beequips** | Equipamento *das abelhas* (um por abelha) com atributos aleatórios | Personaliza abelhas individualmente |
| **Stickers** | Cosméticos que dão bônus ao acumular | Coleção paralela |

**Estilo visual dos equipamentos.** São itens **anexados ao avatar** e lidos de longe: uma ferramenta grande na mão, uma mochila que mostra o pólen (às vezes enchendo visualmente) e máscaras com a cor da build. O estilo é temático (colmeias portáteis, varinhas de bolha, foices), sempre com a paleta vermelho/azul/branco.

**Ordem típica de compra.** Ferramenta → mochila → (ignorar guardas no início) → em ~10 abelhas, loja intermediária → mochila de meio de jogo → máscara da cor escolhida → guardas da cor → amuletos/beequips no *endgame*.

### 6. Habilidades

As habilidades são **procs** (ativações aleatórias). Quando a abelha está coletando ou atacando, a cada ciclo ela tem chance de ativar uma habilidade, e o resultado é um **token** no chão.

- **Tokens de habilidade.** Ícones com duração limitada. Alguns se aplicam sozinhos e outros precisam ser **coletados** pelo jogador.
- **Buffs acumuláveis (stacks).** Muitos tokens dão um buff temporário com pilhas e duração, por exemplo:
  - **Boost de cor** (Red/Blue/White Boost): +% pólen daquela cor por N s, acumulável.
  - **Haste**: velocidade de movimento.
  - **Focus**: crítico.
  - **Inspire**: multiplicador de pólen por alguns segundos.
  - **Baby Love**: ×2 pólen por 30 s (1 stack).
  - **Melody**: buff de crítico (as fontes divergem nos valores).
- **Habilidades de campo.** Criam objetos no campo:
  - **Bolhas** (azul) que dão pólen ao estourar;
  - **Chamas** (vermelho) que dão pólen e convertem enquanto o jogador está nelas;
  - **Marcas** (Pollen Mark, Precise Mark) que dão bônus a quem coleta dentro da área;
  - **Alvos** (Target Practice) que precisam ser ativados.
- **Habilidades de colmeia/conversão.** Conversão instantânea de pólen em mel (porcentagem).
- **Passivas.** Efeitos permanentes por espécie (por exemplo, Flame Fuel prolonga chamas).
- **Taxa de habilidade.** É afetada por amuletos, néctares, máscaras, mutações e beequips. É o atributo que mais escala no fim de jogo.

### 7. Ligação e combinação entre habilidades (sinergias)

Esta é a parte mais profunda do design: **as habilidades têm efeitos que se multiplicam entre si**, não só se somam.

1. **Empilhamento multiplicativo.** Baby Love × Inspire × Pollen Mark × Boost de cor *multiplicam* o pólen. Fazê-los coincidir gera picos enormes (as "janelas de burst").
2. **Gatilhos encadeados.** Uma habilidade gera os objetos que outra consome ou potencia:
   - Bolhas → habilidades que estouram todas as bolhas → buffs que contam bolhas estouradas.
   - Chamas → abelhas que "alimentam" chamas → chamas que convertem → buffs de estrela por chamas ativas.
   - Marcas → habilidade que potencia todas as marcas ativas (Mark Surge).
3. **Contadores de "estrela"/super-modo.** Ações repetidas (estourar bolhas, manter chamas, coletar tokens) enchem um contador. Ao completar, ativa-se um **modo temporário poderoso** (por exemplo, Pop Star, Scorching Star). Isso recompensa sustentar o combo, não apenas iniciá-lo.
4. **Posicionamento do jogador.** Muitos efeitos só valem dentro de uma área (marca, chama, alvo). O jogador ativo **anda até os tokens e áreas**, e o desempenho depende de habilidade, não só de números.
5. **Sinergia por cor.** O bônus de uma habilidade cresce com o número de abelhas daquela cor, e por isso colmeias "puras" atingem picos maiores.
6. **Timing com consumíveis.** Itens como boosts de campo, gomas e glitter são usados para **alinhar** com janelas de habilidade e criar janelas de burst planejadas.

**Em resumo:** o jogo é aditivo no início e **multiplicativo** no fim. A profundidade vem de *quantos multiplicadores você consegue manter ativos ao mesmo tempo*.

### 8. Design de progressão

| Fase | Abelhas | Objetivo | Gargalo |
|---|---|---|---|
| Início | 1–10 | Comprar ferramenta e mochila, completar missões iniciais | Capacidade da mochila |
| Começo do meio | 10–25 | Abrir a loja intermediária e a mochila de meio de jogo, escolher a cor | Mel e nível das abelhas |
| Meio | 25–35 | Máscara e guardas da cor, primeiros chefes | Equipamentos caros e consumíveis |
| Fim | 35–50 | Colmeia pura e gifted, amuletos, beequips, mutações | RNG (re-rolagens) e materiais raros |

Mecanismos usados:

- **Portões por número de abelhas.** É uma métrica de progresso visível e fácil de entender.
- **Cadeias de missões (NPCs).** Guiam o jogador ("colete X pólen do campo Y", "derrote Z", "descubra tal abelha") e dão recompensas que abrem o passo seguinte.
- **Monstros por campo, mini-chefes e chefes.** Dão drops e materiais e são travados pelo nível das abelhas.
- **Itens de crafting.** Os equipamentos de alto nível pedem materiais de várias fontes, o que força o jogador a fazer conteúdo variado.
- **Eventos sazonais.** Abelhas e equipamentos limitados mantêm o jogador por anos.
- **Camada social.** Campos compartilhados, colmeias visíveis e trocas (stickers e beequips).

---

## PARTE II: RECONSTRUÇÃO (projeto original do mesmo gênero)

Aqui, os sistemas analisados viram uma especificação **própria**. Nomes provisórios: o jogo é **"Enxame"**, as criaturas são **"Zangões"** e o recurso é **"Néctar → Mel"**. Os nomes, números e conteúdo são originais e devem ser trocados pelo seu próprio universo.

### 9. Arquitetura (Roblox/Luau)

```
ServerScriptService/
  Core/
    DataService.lua        -- perfil do jogador (DataStore / ProfileService)
    HiveService.lua        -- slots, conversão, bônus de colmeia
    FieldService.lua       -- flores, regeneração, spawn de monstros
    SwarmService.lua       -- IA das criaturas (estado: Idle/Coletar/Atacar/Voltar/Descansar)
    AbilityService.lua     -- procs, tokens, buffs, sinergias
    EconomyService.lua     -- lojas, preços, crafting
    QuestService.lua       -- missões em cadeia
ReplicatedStorage/
  Data/                    -- tabelas de definição (data-driven!)
    Creatures.lua
    Abilities.lua
    Gear.lua
    Fields.lua
    Quests.lua
  Shared/Formulas.lua      -- TODAS as fórmulas num lugar só
StarterPlayerScripts/
  UI/, VFX/, TokenCollector.client.lua
```

**Princípios:**
- **Servidor autoritativo** para pólen, mel e procs, contra exploits. O cliente só faz VFX e prediz a coleta visual.
- **Data-driven.** Toda criatura, habilidade e equipamento é uma tabela. Balancear é editar dados, não código.
- **Simulação agregada.** Com 50 criaturas × N jogadores, não simule cada flor por criatura a cada frame. Use *ticks* (por exemplo, 0,25 s) e eventos.

### 10. Modelo de dados (exemplos)

```lua
-- Creatures.lua
return {
  Faisca = {
    color = "Red", rarity = "Rare",
    energy = 22, speed = 15, attack = 2,
    gather = { amount = 12, interval = 4 },
    convert = { amount = 90, interval = 4 },
    abilities = { "RedBoost", "Brasa" },
    giftedBonus = { stat = "RedPollen", mult = 1.10 },
  },
  Orvalho = {
    color = "Blue", rarity = "Epic",
    energy = 25, speed = 14, attack = 1,
    gather = { amount = 10, interval = 3 },
    convert = { amount = 120, interval = 3 },
    abilities = { "BlueBoost", "Gota", "Estouro" },
    giftedBonus = { stat = "ConvertRate", mult = 1.15 },
  },
}

-- Abilities.lua
return {
  Gota = { kind = "FieldObject", object = "Bubble", count = 5, life = 12,
           onPop = { pollenMult = 1.5, color = "Blue" }, procChance = 0.06 },
  Estouro = { kind = "Trigger", target = "Bubble", action = "PopAll",
              feeds = "Maré" },            -- alimenta o contador
  Mare = { kind = "SuperMode", counter = "BubblesPopped", threshold = 60,
           duration = 30, buff = { pollenMult = 2.0, color = "Blue" } },
  Brasa = { kind = "FieldObject", object = "Flame", count = 4, life = 6,
            tick = { pollenMult = 1.2, instantConvert = 0.05 } },
  RedBoost = { kind = "Buff", stat = "RedPollen", perStack = 0.10,
               maxStacks = 10, duration = 15, procChance = 0.08 },
}
```

### 11. Fórmulas de balanceamento (originais, ajustáveis)

```
PólenPorColeta = Base_criatura
               × (1 + Σ bônus_aditivos_de_cor)          -- equipamentos, colmeia
               × Π multiplicadores_ativos               -- buffs/tokens/super-modos
               × (Crítico ? PoderCrit : 1)
               × FatorFlor(nívelFlor, alturaFlor)

DanoAtaque     = Ataque × (1 + 0.05 × nívelCriatura)
               × FatorNível(nívelCriatura − nívelMonstro)    -- ex.: clamp(1 + 0.1·Δ, 0.25, 2)

ChanceHabilidade = procBase × (1 + TaxaHabilidade)          -- TaxaHabilidade vem de equip/mutação

BônusDeCor(n) = 1 + 0.02 × n_criaturas_da_cor              -- recompensa colmeia pura
```

**Regras de ouro de equilíbrio:**
1. **Separe aditivo de multiplicativo.** Equipamentos são aditivos dentro da mesma categoria. Buffs temporários são multiplicativos entre categorias. Isso evita explosão numérica descontrolada e faz os combos valerem a pena.
2. **Cada cor com um "motor" diferente.** Por exemplo, Vermelho é burst ativo (chamas, crítico), Azul é volume passivo (bolhas, conversão) e Branco é multiplicador de campo. Nenhuma deve ser estritamente melhor; use simulações para igualar a média de mel por hora com o estilo de jogo ideal de cada uma.
3. **Curva de custo vs. renda.** Custo do item n ≈ `C0 × r^n`, com `r` um pouco acima da taxa de crescimento da renda (por exemplo, 1,8 vs. 1,6). O tempo entre compras cresce devagar, sem parede.
4. **Gargalos rotativos.** Alterne qual recurso limita o jogador (capacidade → mel → nível → materiais → RNG) para o jogo não ficar repetitivo.
5. **Simulador offline.** Escreva um script (Python/Lua) que simule 1 hora de campo com uma build dada e compare builds. É assim que se calibra sinergia sem depender de "achismo".

### 12. Sistema de sinergias (implementação)

```lua
-- AbilityService (trecho conceitual)
local function onProc(player, creature, abilityId)
  local def = Abilities[abilityId]
  if def.kind == "Buff" then
    Buffs.addStack(player, def.stat, def.perStack, def.maxStacks, def.duration)
  elseif def.kind == "FieldObject" then
    FieldObjects.spawn(player, def.object, def)
  elseif def.kind == "Trigger" then
    local n = FieldObjects.consumeAll(player, def.target)   -- ex.: estoura bolhas
    if def.feeds then Counters.add(player, def.feeds, n) end
  end
end

Counters.onThreshold = function(player, counterId)
  local mode = Abilities[counterId]
  Buffs.addSuperMode(player, mode.buff, mode.duration)       -- janela de burst
end
```

Grafo de ligações sugerido (original):

```
[Gota] ──gera──▶ Bolhas ──estoura──▶ [Estouro] ──conta──▶ (Maré: super-modo azul)
[Brasa] ─gera──▶ Chamas ──mantidas──▶ [Fôlego] ──conta──▶ (Fornalha: super-modo vermelho)
[Marca] ─área──▶ +% dentro ◀──potencializa── [Pulso de Marca]
[Boost cor] ×  [Inspirar] × [Super-modo]   = janela de burst (alinhada com consumível)
```

### 13. Direção de arte própria (sugestão)

- Mantenha a **leitura funcional por cor**, que é uma boa prática de UX e não pertence a ninguém. Use, porém, uma **paleta e formas próprias** (por exemplo, criaturas angulosas de cristal, ou insetos de papel/origami).
- Tokens com **silhueta única por tipo** (formato > cor, por acessibilidade para daltônicos).
- Números de coleta com tamanho proporcional ao valor e cor por tipo; críticos com animação de "pop".
- Equipamentos visíveis no avatar, com evolução visual clara (tier 1 simples → tier 5 com partículas).

### 14. Roteiro de construção (MVP → completo)

1. **MVP (2–4 semanas):** 1 campo, flores com regeneração, ferramenta, mochila, colmeia com 5 slots, 3 criaturas, conversão, 1 loja, salvamento.
2. **Loop de progressão:** 4 campos com portões, ovos/gacha, níveis por vínculo, 1 cadeia de missões.
3. **Habilidades:** procs, tokens coletáveis, buffs com pilhas, 2 objetos de campo, 1 super-modo.
4. **Cores e builds:** bônus de colmeia por cor, máscaras/guardas, versões raras ("gifted" próprias).
5. **Combate:** monstros por campo, fator de nível, 1 chefe.
6. **Endgame:** atributos aleatórios rolados, equipamento de criatura, mutações, eventos.
7. **Balanceamento contínuo:** simulador offline e telemetria (mel/hora por fase e por cor).

---

## PARTE III: RITMO E SENSAÇÃO DE JOGO (Token Link, Haste e "smooth")

> **Limite desta parte.** Ela foi feita **sem assistir ao jogo**. Neste ambiente o YouTube é bloqueado e a análise por vídeo com o Gemini depende de uma chave de API (veja a seção 19).
> - O que está em **"Documentado"** vem de fontes da comunidade.
> - O que está em **"Hipótese/Especificação"** é a minha leitura de design e uma proposta de implementação para um jogo próprio. **Precisa ser validada em vídeo** antes de virar conclusão sobre o jogo original.

### 15. Token Link: o "metrônomo" do jogo

**Documentado:**
- Ao ser coletado, o token **coleta todos os outros tokens de habilidade do campo** (menos outros Token Links e os tokens de mel) e dá **25 de mel por token, mais 10 por nível** da abelha.
- A wiki associa o Token Link a abelhas como Exhausted, Rage, Shocked e Music e ao efeito Paper Angel. As fontes divergem sobre quais abelhas o geram.

**Por que ele dá ritmo (hipótese de design):**
1. **Tensão e alívio.** Os tokens se acumulam no chão (tensão: "estou perdendo coisas") até um Token Link aparecer. Pegá-lo esvazia o campo de uma vez (alívio). É um ciclo curto e repetitivo, como um compasso musical.
2. **Recompensa em lote.** Coletar 15 tokens de uma vez dispara 15 buffs e 15 números de mel quase ao mesmo tempo. O cérebro lê isso como um "jackpot".
3. **Pausa na decisão.** Sem o Token Link, o jogador precisa escolher que token pegar. Com ele, a decisão vira "chegar até o Link", um objetivo único e claro.
4. **Sinergia com o Haste.** Quanto mais rápido o jogador, mais Token Links ele alcança antes de sumirem, e cada coleta em massa costuma trazer mais Haste. É um *feedback loop* positivo que acelera o compasso.

**Especificação para um jogo próprio:** veja o código na seção 18.
- A coleta em massa **não é instantânea**. Os tokens voam até o jogador **escalonados** (um a cada 30–50 ms), cada um com curva de aceleração.
- **Áudio com tom crescente** a cada token coletado na sequência (+1 semitom, com limite), o mesmo truque de jogos de moedas em cadeia.
- Um **número agregado** ("+15 tokens") cresce enquanto a sequência acontece e "salta" no final.

### 16. Haste: velocidade como recompensa sensorial

**Documentado:**
- Cada token dá **+10% de velocidade do jogador** e acumula até **10 pilhas**.
- A duração diverge entre as fontes (15 s ou 20 s).
- Há fontes extras de Haste (dispensadores, Haste+ de 1 minuto, Coconut Haste por equipamentos).

**Hipótese/especificação de "sensação":**
- **Aceleração suave, não instantânea.** A velocidade-alvo muda por pilha, mas a velocidade real se aproxima dela por interpolação exponencial (`v += (alvo − v) · (1 − e^(−k·dt))`), com k ≈ 8–12. Isso dá o "molejo".
- **FOV da câmera acompanha a velocidade** (+0 a +10°, com suavização). É o truque mais barato para "parecer rápido".
- **Rastro/partículas nos pés** proporcionais às pilhas, e um ícone de pilhas que pulsa ao ganhar uma nova.
- **Queda gradual.** Ao expirar, perca uma pilha por vez ou desacelere ao longo de ~0,5 s, nunca de uma vez. Uma queda brusca dá sensação de "freio".

### 17. "Smooth" = *game feel* / *juice*

O termo técnico para o que você descreveu é ***game feel*** (sensação de jogo), também chamado ***juice***: pequenos efeitos que respondem a cada ação. Os elementos típicos deste gênero (a validar no vídeo do jogo original):

| Elemento | Como implementar | Efeito percebido |
|---|---|---|
| Token surgindo | Escala 0 → 1,15 → 1,0 (*ease out back*), ~0,25 s | "Pop" vivo |
| Token parado | Flutuação senoidal (amplitude ~0,3 studs, 1–1,5 Hz) e rotação lenta | O campo parece vivo |
| Token prestes a sumir | Piscar acelerando nos últimos ~2 s | Urgência |
| Coleta | Ímã: o token voa até o jogador com *ease in* (acelera), encolhe e solta partículas | Satisfação de "sugar" |
| Coleta em massa | Escalonamento de 30–50 ms e tom crescente | Ritmo, sensação de "cascata" |
| Número de pólen/mel | Sobe e desacelera (*ease out*), some com fade; críticos maiores e com tremor | Leitura do ganho |
| Flores | Encolhem ao serem coletadas e voltam a crescer com *ease out* | O campo "respira" |
| Abelhas | Movimento em curvas (*bezier*/*steering*), não em linha reta, com leve balanço vertical | Organicidade |
| Câmera | FOV por velocidade e leve *shake* só em eventos grandes | Impacto sem cansar |
| UI | Barras que deslizam (*tween*) em vez de saltar; ícones de buff com "bump" ao acumular | Clareza e recompensa |

### 18. Implementação (Luau, original)

```lua
-- TokenLink.client.lua (conceito): coleta escalonada com curva e tom crescente
local TweenService = game:GetService("TweenService")
local STAGGER = 0.04            -- s entre tokens
local FLY_TIME = 0.35           -- s de voo de cada token
local function flyToPlayer(token, root, index)
    task.delay(index * STAGGER, function()
        local start = token.Position
        local t0 = os.clock()
        local conn
        conn = game:GetService("RunService").RenderStepped:Connect(function()
            local a = math.clamp((os.clock() - t0) / FLY_TIME, 0, 1)
            local e = a * a * a                         -- ease-in cúbico (acelera)
            local arc = Vector3.new(0, math.sin(a * math.pi) * 3, 0) -- arco
            token.Position = start:Lerp(root.Position, e) + arc
            token.Size = token.Size:Lerp(Vector3.zero, e * 0.2)
            if a >= 1 then
                conn:Disconnect(); token:Destroy()
                playPickupSound(1 + math.min(index, 12) / 12) -- tom crescente
                bumpCounter(index + 1)                        -- número agregado
            end
        end)
    end)
end

-- Haste: velocidade suavizada e FOV
local k = 10
RunService.RenderStepped:Connect(function(dt)
    local target = BASE_SPEED * (1 + 0.10 * hasteStacks)
    speed += (target - speed) * (1 - math.exp(-k * dt))
    humanoid.WalkSpeed = speed
    camera.FieldOfView += ((70 + hasteStacks) - camera.FieldOfView) * (1 - math.exp(-6 * dt))
end)
```

### 19. Como fazer a análise em vídeo (pendente)

Estes passos analisam o **movimento contínuo**, não quadro a quadro:
1. **Gemini com vídeo do YouTube.** O script `tools/gemini_video_analysis.py` envia a URL do vídeo com **taxa de amostragem alta** (por exemplo, 24 fps num trecho curto). O modelo vê a sequência como movimento e é instruído a descrever curvas de aceleração, tempos de duração e escalonamento. Precisa da variável `GEMINI_API_KEY` ou de uma chave salva no ambiente para `generativelanguage.googleapis.com`.
2. **Medição objetiva (opcional).** Com o arquivo de vídeo em mãos, use rastreamento por fluxo óptico em todos os quadros (60 fps) para **medir a curva real** de um token voando ou da aceleração do Haste. Assim, "suave" vira número (duração, *easing*, *overshoot*).
3. **Vídeos sugeridos.** Um tutorial de início (do zero até ~10 abelhas), um vídeo de meio de jogo com Token Link frequente e um de fim de jogo com Haste no máximo. Procure por "bee swarm simulator beginner guide" e "bee swarm token link".

## Fontes

- [Bee Swarm Simulator Wiki: Bees](https://bee-swarm-simulator.fandom.com/wiki/Bees)
- [Wiki: Basic Bee](https://bee-swarm-simulator.fandom.com/wiki/Basic_Bee) · [Bomber Bee](https://bee-swarm-simulator.fandom.com/wiki/Bomber_Bee) · [Cobalt Bee](https://bee-swarm-simulator.fandom.com/wiki/Cobalt_Bee) · [Tabby Bee](https://bee-swarm-simulator.fandom.com/wiki/Tabby_Bee)
- [Wiki: Ability Tokens](https://bee-swarm-simulator.fandom.com/wiki/Ability_Tokens) · [Passive Abilities](https://bee-swarm-simulator.fandom.com/wiki/Passive_Abilities)
- [Wiki: Royal Jelly](https://bee-swarm-simulator.fandom.com/wiki/Royal_Jelly) · [Star Treat](https://bee-swarm-simulator.fandom.com/wiki/Star_Treat) · [Sticker](https://bee-swarm-simulator.fandom.com/wiki/Sticker)
- [Wiki: Pro Shop](https://bee-swarm-simulator.fandom.com/wiki/Pro_Shop) · [Mobs](https://bee-swarm-simulator.fandom.com/wiki/Mobs) · [Science Bear](https://bee-swarm-simulator.fandom.com/wiki/Science_Bear)
- [Blog da wiki: Instant conversion stats](https://bee-swarm-simulator.fandom.com/wiki/User_blog:Thebeeshurtme/Instant_conversion_stats) (fonte não oficial)
- [TechWiser: All bees list & stats](https://techwiser.com/bee-swarm-simulator-all-bees-list-stats/) · [Stats & mechanics guide](https://techwiser.com/bee-swarm-simulator-stats-mechanics-guide/) · [Ability tokens](https://techwiser.com/bee-swarm-simulator-ability-tokens-how-get/) · [Fields](https://techwiser.com/all-fields-bee-swarm-simulator/) · [Mobs](https://techwiser.com/bee-swarm-simulator-mobs/)
- [Roonby: Hive color progression](https://roonby.com/2026/01/03/all-best-hive-color-beesmas-honeymaking-bee-swarm-simulator-progression-guide/amp/) · [Item order guide](https://roonby.com/2025/12/18/bee-swarm-simulator-item-order-guide-what-to-upgrade-first/amp/) · [Ability tokens guide](https://roonby.com/2026/01/21/all-bee-swarm-simulator-ability-tokens-guide-how-they-work/amp/)
- [Bloxodes: Gifted bees](https://bloxodes.com/articles/bee-swarm-simulator-gifted-bees) · [Equipment](https://bloxodes.com/wiki/bee-swarm-simulator/equipment)
- [Sportskeeda: How to play, Bees and Bears](https://sportskeeda.com/roblox-news/roblox-bee-swarm-simulator-how-play-bees-bears)
- [Wiki: Exhausted Bee (Token Link)](https://bee-swarm-simulator.fandom.com/wiki/Exhausted_Bee) · [Scratch (Haste+)](https://bee-swarm-simulator.fandom.com/wiki/Scratch) · [Coconut Belt](https://bee-swarm-simulator.fandom.com/wiki/Coconut_Belt)
- [Ofzen&Computing: Ability tokens guide](https://www.ofzenandcomputing.com/bee-swarm-simulator-ability-tokens-guide/)
- [TV Tropes: Bee Swarm Simulator](https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/BeeSwarmSimulator)
