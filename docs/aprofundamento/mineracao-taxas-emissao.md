---
tipo: atualizável
---

# Mineração, taxas e emissão

!!! question "A pergunta desta página"
    De onde vem cada ZEC novo, quanto se paga para enviar e o que acontece com esse dinheiro?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## Uma casa da moeda com regras públicas

No real, quem decide quanto dinheiro novo entra na economia é o Banco Central. Na Zcash, não há um banco que decida isso. A regra de quanto ZEC novo é criado está escrita no próprio programa, é pública e vale para todo mundo. Mudá-la exige uma **atualização de rede**, que precisa ser aceita pela comunidade (veja a página [Atualizações da rede e a história do protocolo](atualizacoes-de-rede.md)).

Esta página junta três assuntos que andam juntos:

- **Mineração:** o trabalho que registra os blocos;
- **Emissão:** o ritmo em que o ZEC novo é criado;
- **Taxas:** o pequeno valor pago em cada envio, e para onde ele vai.

## Mineração: quem registra os blocos

Lembra do caderno público da página [A blockchain sem jargão](../trilha-1/02-blockchain-sem-jargao.md)? Cada página do caderno é um **bloco**. Quem **minera** junta os envios que estão esperando e fecha um bloco novo.

Para fechar um bloco, é preciso resolver antes um quebra-cabeça matemático. Na Zcash, ele se chama **Equihash**. Quem resolve primeiro registra o bloco e recebe uma recompensa. Esse método se chama **prova de trabalho**, e a página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md) mostra como ele funciona.

Três pontos práticos:

- **A mineração é aberta.** Qualquer pessoa pode minerar, mas hoje só tem chance real quem usa máquinas feitas para isso, as **ASIC**.
- **O ritmo é fixo.** A dificuldade do quebra-cabeça se ajusta sozinha para que saia, em média, **um bloco a cada 25 segundos** (desde a NU7, em novembro de 2026).
- **Minerar não é necessário para usar a Zcash.** Para guardar, enviar e receber, basta uma carteira.

## Emissão: de onde vem cada ZEC novo

Cada bloco cria um pouco de ZEC novo. Esse valor se chama **recompensa de bloco** (em inglês, *block subsidy*), e é assim que todo ZEC passa a existir. Ninguém tem uma "reserva" para imprimir mais.

### O limite de 21 milhões

Como no Bitcoin, a Zcash tem um teto: **nunca existirão mais de 21 milhões de ZEC**. Para chegar lá devagar, a recompensa de bloco **cai pela metade a cada cerca de quatro anos**. Esse momento se chama **divisão da recompensa** (*halving*).

| Período | Recompensa por bloco | Um bloco a cada... | ZEC novo por dia (aprox.) |
|---|---|---|---|
| 2016 a 2019 | 12,5 ZEC | 150 segundos | 7.200 |
| Dez. 2019 a nov. 2020 (Blossom) | 6,25 ZEC | 75 segundos | 7.200 |
| Nov. 2020 a nov. 2024 (1.ª divisão) | 3,125 ZEC | 75 segundos | 3.600 |
| Nov. 2024 a nov. 2026 (2.ª divisão) | 1,5625 ZEC | 75 segundos | 1.800 |
| Desde nov. 2026 (NU7) | cerca de 0,52 ZEC | 25 segundos | 1.800 |
| Por volta de nov. 2028 (3.ª divisão) | cerca de 0,26 ZEC | 25 segundos | 900 |

Repare em duas coisas:

- **Mudar o ritmo dos blocos não muda a emissão.** Na Blossom (2019) e na NU7 (2026), os blocos ficaram mais rápidos, e a recompensa de cada um diminuiu na mesma proporção. O ZEC novo por dia continuou igual.
- **Só as divisões da recompensa reduzem a emissão.** A terceira está marcada para o bloco **6.132.390**, que deve chegar por volta de novembro de 2028.

!!! info "Quanto ZEC já existe?"
    Somando as recompensas de todos os blocos, pouco mais de **17 milhões de ZEC** já foram criados até dezembro de 2026, cerca de 81% do total. Depois de cada divisão, falta cada vez menos, e cada vez mais devagar: os últimos ZEC só serão criados daqui a mais de um século.

!!! note "O menor pedaço de um ZEC"
    Assim como o real se divide em centavos, o ZEC se divide em **zatoshis**: 1 ZEC = 100.000.000 de zatoshis. As regras de taxas e de emissão são escritas em zatoshis.

### Para onde vai a recompensa

A recompensa de cada bloco é dividida. Hoje, **80% vão para quem minera** e **20% financiam o desenvolvimento** da Zcash:

- **8%** para um cofre, o **Future Dev and Legal Defense Fund**, desde a NU8;
- **12%** para o **Fundo controlado por coinholders**, em que quem tem ZEC vota sobre o uso.

Essa divisão vale até a terceira divisão da recompensa, em 2028. A página [Quem cuida da Zcash](../trilha-4/11-quem-cuida-da-zcash.md) mostra como ela mudou ao longo dos anos, e a página [Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md) conta as votações que a definiram.

## Taxas: quanto custa enviar

Cada envio paga uma **taxa** pequena. Ela serve para remunerar quem registra os blocos e para evitar que alguém lote a rede com envios inúteis.

### Como a taxa é calculada

Desde 2023, a Zcash usa a regra da **ZIP 317**: a taxa depende do **tamanho do envio**, e não do valor enviado. Mandar 1 ZEC ou 1.000 ZEC custa o mesmo, se o envio tiver o mesmo tamanho.

- **Um envio comum**, de uma pessoa para outra, costuma pagar a taxa mínima. Desde **19 de novembro de 2026**, ela é de **2.000 zatoshis (0,00002 ZEC)**. Antes, era de 10.000 zatoshis (0,0001 ZEC).
- **Envios maiores**, que juntam muitas entradas ou pagam muitas pessoas de uma vez, pagam um pouco mais por cada parte extra.

A redução de novembro de 2026 veio da **ZIP 2009**. Como a taxa é fixa em ZEC, ela tinha ficado mais cara em reais à medida que o preço subiu, e a ZIP a trouxe de volta para um valor baixo.

!!! tip "Deixe a carteira escolher a taxa"
    A taxa é **pública**, até nos envios blindados. Uma taxa diferente da comum chama atenção e pode ajudar alguém a identificar a sua carteira. Por isso, o melhor é deixar a carteira calcular a taxa sozinha.

### Para onde vai a taxa

Desde a NU7, a taxa de cada envio é dividida:

- **40% vão para quem minera** o bloco;
- **60% saem de circulação** e vão para o **Mecanismo de Sustentabilidade da Rede (NSM)**.

## O NSM: o ZEC que sai e volta

O **NSM** (sigla de *Network Sustainability Mechanism*) é como uma caixa d'água da rede. Parte do ZEC sai de circulação e fica guardado nela. Depois, volta aos poucos, como um acréscimo à recompensa de bloco.

**O que entra na caixa:**

- **60% de todas as taxas**, desde a NU7;
- **valores que qualquer pessoa decida retirar** de circulação, desde a NU8 (ZIP 233);
- **50 mil ZEC da ZCG**, previstos na NU8 (ZIP 1018), como conta a página [Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md);
- **cerca de 369 ZEC antigos**, que mineradores deixaram de recolher em blocos de anos atrás.

**Quando volta:** pelas regras da NU7 (ZIP 237), a devolução começa no bloco **8.939.664**, por volta de 2031. A partir daí, cada bloco devolve uma pequena fração do que estiver na caixa. O ritmo foi escolhido para que **metade do saldo volte a cada cerca de quatro anos**, o mesmo ritmo das divisões da recompensa.

**Por que isso existe:** a recompensa de bloco diminui a cada divisão. Sem uma fonte extra, um dia quem minera dependeria só das taxas. O NSM cria essa fonte, sem ultrapassar o limite de 21 milhões, porque só devolve o que antes saiu de circulação.

!!! note "Divisões da recompensa continuam"
    Em 2026, houve uma consulta sobre trocar as divisões a cada quatro anos por uma emissão em curva suave (ZIP 234). A NU7 manteve as divisões e escolheu outra regra, a **ZIP 237**, que só acrescenta a devolução do NSM por cima do calendário de sempre.

## Resumindo

| Pergunta | Resposta curta |
|---|---|
| Quem cria ZEC novo? | A própria rede, a cada bloco, para quem minera e para os fundos de desenvolvimento. |
| Quanto ZEC pode existir? | No máximo 21 milhões. |
| Quanto é criado hoje? | Cerca de 1.800 ZEC por dia, até a divisão de 2028. |
| Quanto custa um envio comum? | 0,00002 ZEC, desde novembro de 2026. |
| Para onde vai a taxa? | 40% para quem minera e 60% para o NSM. |
| O que o NSM faz? | Guarda o ZEC retirado de circulação e o devolve aos poucos, a partir de 2031. |

---

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- [What are the economics of Zcash? (z.cash, em inglês)](https://z.cash/learn/what-are-the-economics-of-zcash/): limite de 21 milhões de ZEC e divisões da recompensa.
- [ZIP 208: intervalo menor entre blocos (site das ZIPs, em inglês)](https://zips.z.cash/zip-0208): mudança de 150 para 75 segundos na Blossom, com a recompensa por bloco ajustada.
- [ZIP 218: blocos a cada 25 segundos (site das ZIPs, em inglês)](https://zips.z.cash/zip-0218): recompensa de 0,52083333 ZEC por bloco, emissão diária mantida e valores após a terceira divisão.
- [ZIP 259: implantação da NU7 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0259): bloco da terceira divisão (6.132.390), início da devolução do NSM (8.939.664) e as mudanças da NU7.
- [ZIP 235: 60% das taxas fora de circulação (site das ZIPs, em inglês)](https://zips.z.cash/zip-0235): divisão das taxas entre quem minera e o NSM.
- [ZIP 237: emissão que preserva as divisões da recompensa (site das ZIPs, em inglês)](https://zips.z.cash/zip-0237): como o NSM devolve o ZEC, o saldo inicial de cerca de 369 ZEC e o ritmo de devolução.
- [ZIP 233: retirada de valores de circulação (site das ZIPs, em inglês)](https://zips.z.cash/zip-0233): retirada voluntária de ZEC para o NSM.
- [ZIP 280: implantação da NU8 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0280): inclui a ZIP 233 e a ZIP 1018 entre as mudanças da NU8.
- [ZIP 234: emissão em curva suave (site das ZIPs, em inglês)](https://zips.z.cash/zip-0234): proposta substituída pela ZIP 237.
- [ZIP 317: taxas proporcionais (site das ZIPs, em inglês)](https://zips.z.cash/zip-0317): como a taxa é calculada pelo tamanho do envio.
- [ZIP 2009: redução da taxa (site das ZIPs, em inglês)](https://zips.z.cash/zip-2009): taxa mínima de 2.000 zatoshis a partir do bloco 3.590.000 e o motivo da mudança.
- [Bloco 3.590.000 (Blockchair, em inglês)](https://blockchair.com/zcash/block/3590000): data em que a taxa menor passou a valer, 19 de novembro de 2026.
- [ZIP 214: fundo de desenvolvimento (site das ZIPs, em inglês)](https://zips.z.cash/zip-0214): divisão da recompensa até a terceira divisão.
