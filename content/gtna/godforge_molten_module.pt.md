O **Núcleo de Fusão Helioflux** é o segundo módulo da [Forja dos Deuses](entry.html?id=gtna:forge_of_gods). Ele derrete os materiais direto na forma líquida e é o módulo feito para **processamento em paralelo**; um material sem forma líquida sai sólido.

## Requisitos

Conecta-se depois da melhoria **FDIM** (Módulo de Integração de Fluidodinâmica). Como todo módulo, processa a **2.000.000.000 EU/t** antes das melhorias, com overclocks sem limite e threads de uma Escotilha de Thread.

## Calor

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

As receitas usam os mesmos bônus de calor do EBF que a Forja de Energia (−5 % de EU a cada 900 K, um overclock 4× a cada 1.800 K, contados até 15.000 K ou 30.000 K com **CNTI**):

$$EU' = EU \cdot 0.95^{\lfloor (H - H_r) / 900 \rfloor}, \qquad OC_{4\times} = \lfloor (H - H_r) / 1800 \rfloor$$

## Paralelos

Paralelos base: **512**, mas aqui todas as melhorias de paralelo são mais fortes: **TCT** triplica o termo de combustível, **EPEC** usa divisor de calor 15.000 e **POS** divisor de melhorias 5 (*h* = 15000, *d* = 5):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Dicas

- É o módulo que mais cresce com **SA → TCT → EPEC → POS**; planeje a árvore em volta dele se metais fundidos forem o seu gargalo.
- Coloque Congeladores a Vácuo ou solidificadores depois dele: tudo sai líquido.
