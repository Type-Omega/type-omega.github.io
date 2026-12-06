**Grande Fornalha a Vapor** — multibloco grande a vapor do GregTech: Nexus Addon, portado do GT: Not Leisure com os números dele. Roda receitas de **Electric Furnace** em lotes, com vapor em vez de EU, para a base da Era do Vapor crescer sem esperar a eletricidade.

## Como funciona

Roda receitas de Electric Furnace até **HV** no bronze e **HV** no aço; acima disso recusa. Paga em vapor a **2 mB por EU** (a taxa do GTCEu, dobrada em alta pressão). As receitas levam **10 %** do tempo listado no bronze e **5 %** no aço, e cada paralelo cobra **0,5×** o EU/t da receita no bronze e **1×** no aço.

## Paralelo

O controlador de bronze começa com **128** paralelos. O **[+]** dobra e o **[−]** corta pela metade; o teto é **128** no bronze e **256** com a estrutura toda de aço. Cada paralelo gasta o próprio vapor.

## Alta pressão (aço)

Toda em carcaças de aço, a máquina fica no tier 2: o tempo e (na maioria) o EU escalam com o tier, o teto de paralelo sobe e o vapor por EU dobra.

## Overclock a vapor

A tela do controlador ajusta o **overclock a vapor** de 0 a 4 com [−]/[+]. Cada passo corta o tempo pela metade e multiplica o EU/t por 4, então cada passo dobra o vapor por item. Fica salvo na máquina.

| Passos | Tempo (bronze) | Fator de EU/t | Vapor por item |
|---|---|---|---|
| 0 | 10 % | ×1 | ×1 |
| 1 | 5 % | ×4 | ×2 |
| 2 | 2,5 % | ×16 | ×4 |
| 3 | 1,25 % | ×64 | ×8 |
| 4 | 0,62 % | ×256 | ×16 |

## Escotilhas

Pede **exatamente uma Escotilha de Entrada de Vapor**, com ou sem fio, além dos barramentos e escotilhas de item e fluido da receita. Sem ela a estrutura não forma.

## Resumo

| | |
|---|---|
| **Tipo de receita** | Electric Furnace |
| **Receitas** | 0 |
| **Tempo da receita (bronze / aço)** | 10 % / 5 % |
| **Paralelo (bronze / aço)** | 128 / 256 |
| **Fator de EU (bronze / aço)** | 0,5× / 1× |
| **Tier máximo de receita (bronze / aço)** | HV / HV |
| **Estrutura** | 7 × 8 × 8, 260 |
| **Vapor** | 2 mB por EU (×2 em alta pressão) |

## Dicas

- Dimensione o vapor para paralelo × fator de EU × 2 mB por EU: faltando vapor, o lote para.
- Use overclock só com vapor sobrando: quatro passos rodam 16× mais rápido por 256× o EU/t.
