O **Olho da Harmonia** dobra um bolsão de espaço-tempo maior por dentro e minera um planeta inteiro dentro dele. Cada execução é uma aposta contra o universo: ou devolve tudo o que o planeta tem, ou Espaço-Tempo e parte da energia.

## Preparando uma execução

Coloque um **Bloco de Planeta** no slot de planeta do controlador: ele escolhe o programa, e o seu tier *T* define quanto a execução demora, a chance de dar certo, quanto gás ela pede e quanta energia volta. Encha o reservatório com **Hidrogênio** e **Hélio**: parado, o controlador puxa os dois a cada segundo e gasta **tudo** quando uma execução começa. Não aceita escotilha de energia: o EU de partida vem direto da rede sem fio do dono (um Data Stick troca o dono).

| Tier do planeta | Tempo base | Chance base | H₂ e He cada | EU devolvido |
|---:|---:|---:|---:|---:|
| 0 | 18.000 s (5,0 h) | 100 % | 1.000.000 B | × 0,6 |
| 1 | 25.200 s (7,0 h) | 95 % | 2.000.000 B | × 0,7 |
| 2 | 35.279 s (9,8 h) | 90 % | 3.000.000 B | × 0,8 |
| 3 | 49.391 s (13,7 h) | 85 % | 4.000.000 B | × 0,9 |
| 4 | 69.148 s (19,2 h) | 80 % | 5.000.000 B | × 1,0 |
| 5 | 96.808 s (26,9 h) | 75 % | 6.000.000 B | × 1,1 |
| 6 | 135.531 s (37,6 h) | 70 % | 7.000.000 B | × 1,2 |
| 7 | 189.744 s (52,7 h) | 65 % | 8.000.000 B | × 1,3 |
| 8 | 265.642 s (73,8 h) | 60 % | 9.000.000 B | × 1,4 |
| 9 | 371.898 s (103,3 h) | 55 % | 10.000.000 B | × 1,5 |

## Os três geradores de campo

A estrutura tem três geradores de campo de nove tiers cada:

- **Compressão de Espaço-Tempo** (*C*) define o maior tier de planeta que ela roda e corta 3 % do tempo por tier acima do da receita (*C*ᵣ).
- **Dilatação do Tempo** (*A*) corta o tempo pela metade a cada tier, mas custa 9,25 % de chance por tier.
- **Estabilização** (*S*) soma 5 % de chance por tier e custa 5 % de rendimento por tier; estabilização baixa também corta o EU devolvido (−40 % no tier mais baixo, +5 % por tier acima).

Um Circuito Programado *k* (0–24) num barramento de entrada corta o tempo pela metade a cada passo e multiplica o EU de partida por 4 a cada passo:

$$t = t_{base} \cdot 0.5^{A} \cdot 0.97^{\,C - C_r} \cdot 2^{-k}$$

## Sucesso, rendimento e gás

$$p = p_{base} - 0.0925\,A + 0.05\,S - \pi_{H} - \pi_{He}$$

$$y = 1 - 0.05\,S - \pi_{H} - \pi_{He}$$

Guardar mais gás que o planeta pede é punido com força. Para cada gás, com *o* o excesso:

$$\pi = 1 - e^{-(30\,o)^2}, \qquad o = \frac{\text{stored}}{\text{required}} - 1$$

Assim, 1 % a mais custa uns 9 % de chance; 5 % a mais, uns 89 %. Encha na quantidade exata.

## Energia

$$E_{in} = (E_{plasma} + t_{base}[\text{ticks}] \cdot 100\,000\,524\,288) \cdot 4^{k}, \qquad E_{out} = E_{in}' \cdot (0.6 + T/10)$$

O circuito não muda o EU devolvido (*E*′ é o custo antes do circuito). Numa **falha** a máquina ainda devolve o EU e dá Espaço-Tempo no lugar da produção do planeta (*r* = tier da receita):

$$\text{Spacetime} = p \cdot 14\,400 \cdot 2^{\,r + 1}$$

Falhas repetidas nas mesmas condições acumulam **piedade**, então um sucesso acaba vindo; ela zera num sucesso ou em qualquer mudança.

## Dicas

- Meça o gás com exatidão: o excesso é o motivo mais comum de uma execução perdida.
- A Dilatação do Tempo é tempo barato e chance cara; equilibre com a Estabilização, lembrando que ela custa rendimento.
- Só um universo roda por vez: este porte não tem os paralelos do Astral Array.

*Mecânicas portadas do GT5-Unofficial (GTNH); organização desta página inspirada na wiki do GTNH.*
