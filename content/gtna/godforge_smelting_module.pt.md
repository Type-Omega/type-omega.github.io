A **Forja de Energia Heliofulgor** é o primeiro módulo da [Forja dos Deuses](entry.html?id=gtna:forge_of_gods). Ela funde como uma Fornalha Elétrica ou um Alto-Forno Elétrico — o método se escolhe na interface — na temperatura da estrela da Forja, e é o módulo feito para **velocidade e calor**.

## Requisitos

Conecta-se a uma Forja acesa desde o início (**START**) e tira todo o EU da rede sem fio do dono. Processa a **2.000.000.000 EU/t** antes das melhorias; os overclocks não têm limite de tier (2× mais rápido por 4× o EU cada). Uma Escotilha de Thread até UHV acrescenta threads (UIV com **GPCI**, OpV com **CD**, MAX com **END**).

## Calor

O calor do módulo segue o fator de combustível *f* da Forja:

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

Receitas de alto-forno o comparam com o próprio calor *H*ᵣ, como no EBF: a cada 900 K acima, −5 % de EU; a cada 1.800 K, um overclock perfeito (4×).

$$EU' = EU \cdot 0.95^{\lfloor (H - H_r) / 900 \rfloor}, \qquad OC_{4\times} = \lfloor (H - H_r) / 1800 \rfloor$$

Só conta o calor até 15.000 K (30.000 K com **CNTI**, além disso com **NDPE**). Uma receita mais quente que o módulo não começa, e para se a Forja esfriar abaixo dela.

## Paralelos

Paralelos base: **1.024**. Com **DOP** a Forja de Energia recebe os termos mais fortes do Núcleo de Fusão (×3 do **TCT**, divisor de calor 15.000, divisor de melhorias 5):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Dicas

- Suba o fator de combustível antes de investir na fornalha: é o calor que abre as ligas mais quentes.
- **SEFCP** muda a curva de calor para log base 1,12 neste módulo, a mais íngreme dos quatro.
