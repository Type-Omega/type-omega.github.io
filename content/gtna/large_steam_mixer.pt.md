**Grande Misturador a Vapor** — multibloco grande a vapor do GregTech: Nexus Addon, portado do GT: Not Leisure com os números dele. Roda receitas de **Mixer** em lotes, com vapor em vez de EU, para a base da Era do Vapor crescer sem esperar a eletricidade.

## Como funciona

Roda receitas de Mixer até **LV** no bronze e **MV** no aço; acima disso recusa. Paga em vapor a **2 mB por EU** (a taxa do GTCEu, dobrada em alta pressão). As receitas levam **149,25 %** do tempo listado no bronze e **74,63 %** no aço, e cada paralelo cobra **1×** o EU/t da receita no bronze e **2×** no aço.

## Paralelo

O controlador de bronze começa com **8** paralelos. O **[+]** dobra e o **[−]** corta pela metade; o teto é **8** no bronze e **16** com a estrutura toda de aço. Cada paralelo gasta o próprio vapor.

**Modo HV.** Um botão no controlador soma 1 ao tier de receita e ao fator de EU, tira 0,25 do multiplicador de tempo e libera 32 paralelos no aço.

## Alta pressão (aço)

Toda em carcaças de aço, a máquina fica no tier 2: o tempo e (na maioria) o EU escalam com o tier, o teto de paralelo sobe e o vapor por EU dobra.

## Overclock a vapor

A tela do controlador ajusta o **overclock a vapor** de 0 a 4 com [−]/[+]. Cada passo corta o tempo pela metade e multiplica o EU/t por 4, então cada passo dobra o vapor por item. Fica salvo na máquina.

| Passos | Tempo (bronze) | Fator de EU/t | Vapor por item |
|---|---|---|---|
| 0 | 149,25 % | ×1 | ×1 |
| 1 | 74,63 % | ×4 | ×2 |
| 2 | 37,31 % | ×16 | ×4 |
| 3 | 18,66 % | ×64 | ×8 |
| 4 | 9,33 % | ×256 | ×16 |

## Escotilhas

Pede **exatamente uma Escotilha de Entrada de Vapor**, com ou sem fio, além dos barramentos e escotilhas de item e fluido da receita. Sem ela a estrutura não forma.

## Resumo

| | |
|---|---|
| **Tipo de receita** | Mixer |
| **Receitas** | 184 |
| **Tempo da receita (bronze / aço)** | 149,25 % / 74,63 % |
| **Paralelo (bronze / aço)** | 8 / 16 |
| **Fator de EU (bronze / aço)** | 1× / 2× |
| **Tier máximo de receita (bronze / aço)** | LV / MV |
| **Estrutura** | 7 × 7 × 7, 243 |
| **Vapor** | 2 mB por EU (×2 em alta pressão) |

## Dicas

- Dimensione o vapor para paralelo × fator de EU × 2 mB por EU: faltando vapor, o lote para.
- Use overclock só com vapor sobrando: quatro passos rodam 16× mais rápido por 256× o EU/t.
