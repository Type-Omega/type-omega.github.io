O **Fabricador de Plasma Heliotérmico** é o terceiro módulo da [Forja dos Deuses](entry.html?id=gtna:forge_of_gods). Ele ioniza materiais em plasma e é o módulo feito para **eficiência de energia e de overclock**.

## Requisitos

Conecta-se depois de **GPCI** (Indutor Gravitacional de Contenção de Plasma). Começa no **tier 1** de plasma; **SEDS** abre o tier seguinte e **EE** o mais alto (com os plasmas exóticos). Plasmas feitos em várias etapas pedem **TPTP**.

## Energia e overclocks

O Fabricador de Plasma é quem mais aproveita as melhorias de energia. Com **GGEBE** o fator de tempo do overclock segue o calor em vez do 2 fixo:

$$t_{OC} = 4 - \frac{25000}{H}$$

e o desconto pela carga da bateria do **IMKG** vale inteiro aqui (os outros módulos recebem ⅔ dele):

$$d_{IMKG} = 1 - (0.15 - 0.6\,\varphi^2), \qquad \varphi = \frac{carga}{B} - 0.5$$

**DOR** o desacelera um pouco mais que os outros (paralelos elevados a 0,02 em vez de 0,012).

## Paralelos

Paralelos base: **512**, com os termos padrão (*h* = 25000, *d* = 8):

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{h}\right) \cdot \left(1 + \tfrac{u}{d}\right)$$

## Dicas

- Com **IMKG** ativo, mantenha a bateria interna perto da metade: o desconto é máximo em 50 %.
- Confira o tier de plasma da receita antes de comprar melhorias para ela: um plasma de tier 3 pede **EE**.
