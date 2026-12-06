**Grande Montadora de Circuitos a Vapor** — multibloco grande a vapor do GregTech: Nexus Addon, portado do GT: Not Leisure com os números dele. Roda receitas de **Circuit Assembler** em lotes, com vapor em vez de EU, para a base da Era do Vapor crescer sem esperar a eletricidade.

## Como funciona

Roda receitas de Circuit Assembler até **LV** no bronze e **HV** no aço; acima disso recusa. Paga em vapor a **2 mB por EU** (a taxa do GTCEu, dobrada em alta pressão). As receitas levam **90,09 %** do tempo listado no bronze e **45,05 %** no aço, e cada paralelo cobra **1,25×** o EU/t da receita no bronze e **2,5×** no aço.

## Paralelo

O controlador de bronze começa com **16** paralelos. O **[+]** dobra e o **[−]** corta pela metade; o teto é **16** no bronze e **16** com a estrutura toda de aço. Cada paralelo gasta o próprio vapor.

## Alta pressão (aço)

Toda em carcaças de aço, a máquina fica no tier 2: o tempo e (na maioria) o EU escalam com o tier, o teto de paralelo sobe e o vapor por EU dobra.

## Overclock a vapor

A tela do controlador ajusta o **overclock a vapor** de 0 a 4 com [−]/[+]. Cada passo corta o tempo pela metade e multiplica o EU/t por 4, então cada passo dobra o vapor por item. Fica salvo na máquina.

| Passos | Tempo (bronze) | Fator de EU/t | Vapor por item |
|---|---|---|---|
| 0 | 90,09 % | ×1 | ×1 |
| 1 | 45,05 % | ×4 | ×2 |
| 2 | 22,52 % | ×16 | ×4 |
| 3 | 11,26 % | ×64 | ×8 |
| 4 | 5,63 % | ×256 | ×16 |

## Escotilhas

Pede **exatamente uma Escotilha de Entrada de Vapor**, com ou sem fio, além dos barramentos e escotilhas de item e fluido da receita. Sem ela a estrutura não forma.

## Resumo

| | |
|---|---|
| **Tipo de receita** | Circuit Assembler |
| **Receitas** | 102 |
| **Tempo da receita (bronze / aço)** | 90,09 % / 45,05 % |
| **Paralelo (bronze / aço)** | 16 / 16 |
| **Fator de EU (bronze / aço)** | 1,25× / 2,5× |
| **Tier máximo de receita (bronze / aço)** | LV / HV |
| **Estrutura** | 3 × 4 × 10, 100 |
| **Vapor** | 2 mB por EU (×2 em alta pressão) |

## Dicas

- Dimensione o vapor para paralelo × fator de EU × 2 mB por EU: faltando vapor, o lote para.
- Use overclock só com vapor sobrando: quatro passos rodam 16× mais rápido por 256× o EU/t.
