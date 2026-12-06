A **Forja dos Deuses** é o centro de processamento de fim de jogo do GregTech: Nexus Addon, um anel construído em volta de uma estrela de nêutrons estabilizada. O controlador não roda receitas: ele fornece calor, paralelos e voltagem aos módulos acoplados nos anéis — a **Forja de Energia Heliofulgor** (fundição), o **Núcleo de Fusão Helioflux** (metais fundidos), o **Fabricador de Plasma Heliotérmico** (plasmas) e o **Exotizador de Heliofusão** (plasma de quarks e glúons e magmatéria). Todo o EU vem direto da rede sem fio do dono, e o controlador recalcula cada módulo a cada cinco segundos.

## Módulos e anéis

Uma Forja nova comporta **8 módulos** em um anel. Cada anel a mais traz 4 vagas: o segundo vem com a melhoria **CD** e o terceiro com **END**, até 16 módulos. Quais módulos podem se conectar depende das melhorias: fundição sempre, fundidos com **FDIM**, plasma com **GPCI**, exótico de quarks com **QGPIU** e magmatéria com **EE**.

## Combustível estelar

A estrela queima um de três combustíveis, escolhido no controlador. O **fator de combustível** *f* definido no menu move todo o resto. Consumo por segundo (×0,8 com **STEM**):

- **Resíduo Dimensionalmente Transcendente**

$$c = f \cdot 300 \cdot 1.15^{f}$$

- **Matéria Estelar Bruta**

$$c = f \cdot 2 \cdot 1.08^{f}$$

- **Matéria Estelar Confinada Magneto-hidrodinamicamente**

$$c = f / 25$$

Sem **TSE** o fator vai até 5 (+1 por melhoria ativa com **GEM**, depois ×1,2 com **CFCE**). Com **TSE** os limites passam a 70 para o resíduo (72 com STEM), 181 para a matéria estelar (184 com STEM) e nenhum para a magmatéria; acima de 43, os bônus usam um fator efetivo que cresce bem mais devagar:

$$f_{eff} = 43 + \lfloor (f - 43)^{0.4} \rfloor \quad (f > 43)$$

Acender a estrela custa, uma vez, itens de Combustível Estelar:

$$n = \max(1,\; f \cdot 25 \cdot 1.2^{f})$$

## Calor

O calor de cada módulo cresce com o logaritmo do fator de combustível (base 1,5; com **SEFCP**, 1,12 na Forja de Energia e 1,18 nos demais):

$$H = 12601 + 1000 \cdot \log_{1.5} f$$

Calor acima do pedido pela receita dá bônus no estilo do EBF, mas só até **15.000 K** (30.000 K com **CNTI**). Com **NDPE** o bônus continua acima de 30.000 K, com retorno decrescente (e = 0,85 na Forja de Energia, 0,8 nos demais):

$$H_{OC} = 30000 + (H - 30000)^{e}$$

## Paralelos

Paralelos base: Forja de Energia 1.024, Núcleo de Fusão e Fabricador de Plasma 512, Exotizador 64. As melhorias multiplicam:

$$P = P_0 \cdot 2_{CTCDD} \cdot \left(1 + \tfrac{f_{eff}}{15}\right) \cdot \left(1 + \tfrac{H}{15000}\right) \cdot \left(1 + \tfrac{u}{5}\right)$$

**CTCDD** ×2; termo de combustível de **SA** (×3 nos fundidos, ×2 nos demais com **TCT**); termo de calor de **EPEC** (15.000 nos fundidos, 25.000 nos demais); termo de **POS** pelo número de melhorias *u* (/5 nos fundidos, /8 nos demais). O Exotizador usa a raiz quadrada do total, e só com **PA**.

## Velocidade e voltagem

Com **IGCC** as receitas ficam mais rápidas conforme o calor sobe, e **DOR** acrescenta um termo pelos paralelos do módulo (k = 0,02 no plasma, 0,012 nos demais):

$$m = H^{-0.01} \;/\; P^{k}$$

Todo módulo processa a 2·10⁹ EU/t; **GISS** soma 10⁸ por fator efetivo e **NGMS** multiplica por 4 a cada anel. **TBF** deixa cada módulo escolher a própria voltagem.

## Desconto de energia

**REC** dá desconto pelo tamanho da bateria interna *B*, e **IMKG** outro pelo quanto ela está cheia (φ = carga/B − 0,5), mais forte no plasma:

$$d_{REC} = 1 - \frac{1 - 1.05^{-0.05 B}}{20}, \qquad d_{IMKG} = 1 - (0.15 - 0.6\,\varphi^2)$$

## Marcos e Fragmentos de Gráviton

As melhorias são compradas com **Fragmentos de Gráviton**, ganhos em quatro marcos de sete níveis cada. Um marco no nível *n* já deu n(n+1)/2 fragmentos no total.

| Marco | Conta | Nível 1 | Cada nível seguinte |
|---|---|---|---|
| Carga | EU gasto por todos os módulos | 10¹⁵ EU | ×9 |
| Conversão | Receitas processadas | 10⁷ | ×4 |
| Catalisador | Unidades de combustível queimadas | 10⁴ | ×3 |
| Composição | Tipos de módulo e anéis extras | — | — |

Quando os quatro chegam ao nível 7, a Forja entra em **inversão**, e os marcos seguem contando além dele.

## Melhorias

| # | Código | Efeito |
|---|---|---|
| 0 | **START** | Desbloqueia a funcionalidade básica da Forja dos Deuses: 8 vagas de módulo, 1 anel, o módulo Forja de Energia Helioflare, 2 bilhões de EU/t de tensão de processamento e limite de bônus de calor de 15.000K. |
| 1 | **IGCC** | Desbloqueia um multiplicador de redução do tempo de receita baseado no calor atual da máquina. O bônus é calculado pela fórmula: Multiplicador = 1 / (Calor^0,01) |
| 2 | **STEM** | Aumenta a eficiência de combustível multiplicando o consumo real de combustível por 0,8 |
| 3 | **CFCE** | Multiplica o consumo máximo de combustível por 1,2 |
| 4 | **GISS** | Aumenta a tensão base de processamento de todos os módulos em: Unidades de Combustível Estelar/s * 10^8 EU/t |
| 5 | **FDIM** | Desbloqueia o módulo Núcleo de Fusão Helioflux. |
| 6 | **SA** | Desbloqueia um multiplicador do paralelo máximo baseado na taxa de consumo de combustível. O bônus é calculado pela fórmula: Multiplicador = 1 + (Unidades de Combustível Estelar/s) / 15 |
| 7 | **GPCI** | Desbloqueia o módulo Fabricador de Plasma Heliotérmico e o processamento básico de elemento -> plasma (plasmas de 1 etapa, no máximo fusão T3). |
| 8 | **REC** | Desbloqueia uma janela de configuração do tamanho máximo da bateria e aumenta o limite para o máximo de int. Além disso, desbloqueia um desconto de energia que escala com o tamanho da bateria (limitado a 0,05, ou 5%). O desconto é calculado assim: Desconto = (1 - 1,05^(-0,05 * Capacidade Máxima da Bateria)) / 20 |
| 9 | **GEM** | Aumenta o consumo máximo de combustível em 1 Unidade de Combustível Estelar/s para cada melhoria comprada. |
| 10 | **CTCDD** | Adiciona um multiplicador x2 ao paralelo máximo. |
| 11 | **QGPIU** | Desbloqueia o módulo Exotizador Heliofusão e a criação de plasma de quarks e glúons. Neste ponto o módulo não é afetado por nenhum outro multiplicador ou bônus de outras melhorias. |
| 12 | **SEFCP** | Melhora a fórmula de conversão consumo de combustível -> calor. Fórmula melhorada: Calor da Forja de Energia = log_1,12(Unidades de Combustível Estelar/s) * 1000 + 12601, Calor do Núcleo de Fusão = log_1,18(Unidades de Combustível Estelar/s) * 1000 + 12601 |
| 13 | **TCT** | Multiplica o bônus do SA por 3 no Núcleo de Fusão Helioflux (e na Forja de Energia Heliofulgor com DoP) e por 2 nos outros módulos. |
| 14 | **GGEBE** | Permite que o fator de OC escale com o calor atual. Forjas de Energia e Núcleos de Fusão ganham um fator de OC fixo de 2,15. Fator de OC do Fabricador de Plasma = 4 - 25000 / Calor |
| 15 | **TPTP** | Permite que o Fabricador de Plasma Heliotérmico processe plasmas de múltiplas etapas. A restrição de tier continua valendo. |
| 16 | **DOP** | Permite que a Forja de Energia Helioflare receba todos os benefícios do caminho de melhorias do Núcleo de Fusão Helioflux. |
| 17 | **CNTI** | Aumenta o limite dos bônus de calor do EBF para 30.000K. |
| 18 | **EPEC** | Desbloqueia um multiplicador do paralelo máximo baseado no calor atual. O bônus é calculado pela fórmula: Multiplicador = 1 + Calor / 15000 |
| 19 | **IMKG** | Melhora o bônus de redução de energia por calor do EBF de 5% para 8% e adiciona um desconto de energia baseado no nível de carga da bateria interna. O bônus é calculado pela fórmula: Desconto = (Carga atual / Capacidade Máxima - 0,5)^2 * (-0,6) + 0,15, multiplicado por 2/3 para módulos que não sejam o Fabricador de Plasma |
| 20 | **NDPE** | Os bônus de calor do EBF são concedidos acima de 30.000K, mas o calor usado nos cálculos de bônus é determinado pela fórmula: Calor da Forja de Energia = 30000 + (Calor Atual - 30000)^0,85, Calor do Núcleo de Fusão = 30000 + (Calor Atual - 30000)^0,8 |
| 21 | **POS** | Desbloqueia um multiplicador do paralelo máximo baseado no total de melhorias compradas. O bônus é calculado pela fórmula: Multiplicador = 1 + Quantidade de Melhorias / 5 |
| 22 | **DOR** | Melhora o IGCC com base no paralelo máximo atual. Fórmula melhorada: Multiplicador = (1 / Calor^0,01) / (Paralelo^0,02) |
| 23 | **NGMS** | Multiplica a tensão máxima de processamento por 4 a cada anel ativo, aplicado depois dos outros bônus. |
| 24 | **SEDS** | Permite que o Fabricador de Plasma Heliotérmico processe plasmas até T5. |
| 25 | **PA** | Permite que o Exotizador Heliofusão seja afetado pelos benefícios das outras melhorias, mas esses benefícios passam primeiro por raiz quadrada. O bônus de overclock é ajustado pela fórmula: Fator de OC = 2 + (Fator de OC Base - 2)^2 |
| 26 | **CD** | Permite construir o segundo anel e adiciona 4 vagas de módulo. |
| 27 | **TSE** | Remove o limite do consumo máximo de combustível, mas o consumo usado nos cálculos de bônus escala pela fórmula: CC Real = CC Máx Atual + (CC Atual - CC Máx Atual)^0,4, onde CC é o consumo de combustível e CC máx é o consumo máximo sem esta melhoria. O consumo de combustível não pode passar de 2^31 por razões técnicas. |
| 28 | **TBF** | Remove o limite da tensão máxima de processamento. A tensão pode ser definida na GUI de cada módulo. |
| 29 | **EE** | Desbloqueia a produção de Magmatéria no Exotizador Heliofusão e a criação de plasmas exóticos no Fabricador de Plasma Heliotérmico. |
| 30 | **END** | Permite construir o terceiro anel, adiciona 4 vagas de módulo e desbloqueia a ejeção e a injeção de Fragmentos de Grávitons. |

## Dicas

- Suba o fator de combustível aos poucos: o consumo cresce exponencialmente e o calor só logaritmicamente.
- Planeje o caminho de melhorias pelo módulo que você mais usa; ligações vermelhas pedem todas as anteriores, azuis qualquer uma.
- Com **IMKG** ativo, mantenha a bateria interna grande e pela metade: o desconto é máximo com 50 % de carga.

*Mecânicas portadas do GT5-Unofficial (GTNH); organização desta página inspirada na wiki do GTNH.*
