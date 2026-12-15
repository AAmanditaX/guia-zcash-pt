# 18. Tecnologia explicada

!!! question "A pergunta desta página"
    O que acontece por dentro quando eu envio ZEC?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## Uma carta registrada

Quando você envia uma carta registrada, ela passa por várias mãos: a agência, o centro de triagem, o carteiro. Cada pessoa confere o envelope, mas ninguém abre a carta.

Um envio blindado de ZEC é parecido. Vários computadores participam do caminho e conferem que tudo está certo, sem ler o valor nem os endereços. Esta página mostra quem são esses participantes e o que cada um faz.

## O caminho de um envio

<figure style="margin:1.5em 0;width:100%">
--8<-- "caminho-transacao.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: as etapas de um envio blindado, da sua carteira até a carteira de quem recebe.</figcaption>
</figure>

1. **Na sua carteira.** Quando você toca em "Enviar", a carteira monta a transação, assina com a sua chave e cria a **prova de conhecimento zero**, que vimos na [página 6](../trilha-2/06-como-funciona.md). Tudo isso acontece no seu aparelho.
2. **No servidor de dados.** O celular não guarda a blockchain inteira, porque ela é grande demais. Por isso, a carteira conversa com um **servidor de dados**, como o **lightwalletd** ou o **Zaino**, que repassa o envio para um nó. O servidor não consegue ler o conteúdo, mas vê o seu endereço IP. A [página 7](../trilha-3/07-carteira.md) mostra como algumas carteiras escondem esse endereço.
3. **No nó.** O **nó** é um computador que guarda e confere toda a blockchain. Ele verifica se a prova é válida e se o dinheiro não foi gasto antes. Se estiver tudo certo, coloca o envio na **fila de espera**, chamada em inglês de *mempool*.
4. **Na rede.** O nó passa o envio para outros nós, que fazem a mesma conferência. Em pouco tempo, a rede inteira conhece o envio.
5. **No bloco.** Quem **minera** escolhe envios da fila e os coloca em um **bloco**, a "página" do caderno da [página 2](../trilha-1/02-blockchain-sem-jargao.md). Hoje, sai um bloco a cada 25 segundos, em média.
6. **Na carteira de quem recebe.** A carteira de quem recebe baixa uma versão resumida dos blocos e testa cada envio com a própria chave. Quando a chave "abre" um deles, ela sabe que o pagamento é seu. Assim, o servidor entrega os blocos sem saber qual envio pertence a quem.

### As confirmações

Cada bloco novo, colocado depois do bloco do seu envio, conta como uma **confirmação**. Quanto mais confirmações, mais difícil é desfazer o registro. Por isso, as carteiras costumam esperar algumas confirmações antes de deixar gastar um valor recebido. A Zodl, por exemplo, exige um número mínimo.

!!! info "E se o envio não entrar em nenhum bloco?"
    Todo envio tem um prazo. Se não entrar em um bloco em cerca de 50 minutos, ele **expira** e sai da fila. O dinheiro não chega a sair da sua carteira, e você pode tentar de novo.

## Os programas por trás da rede

Até 2026, quase tudo dependia de um único programa, o **zcashd**. Ele foi encerrado em julho de 2026, e o trabalho foi dividido entre programas mais novos, escritos na linguagem Rust.

| Programa | O que faz | Quem mantém |
|---|---|---|
| **Zebra** | É o **nó**: guarda e confere toda a blockchain, mantém a fila de espera e conversa com os outros nós. | Zcash Foundation |
| **Zaino** | É um **indexador**: organiza os dados da blockchain para que carteiras e exploradores encontrem rápido o que precisam. Faz o papel de servidor de dados para as carteiras de celular. | Umbriel Systems, desde novembro de 2026 |
| **lightwalletd** | Servidor de dados mais antigo, com a mesma função de atender as carteiras de celular. Continua recebendo atualizações. | Projeto Zcash, no GitHub |
| **Zallet** | Carteira que funciona junto com um nó completo, feita para substituir a carteira que existia dentro do zcashd. Está em fase de testes (beta). | Projeto Zcash, com a equipe da ZODL |

**Por que separar?** Segundo a equipe do Zaino, separar quem confere (o nó) de quem organiza os dados (o indexador) deixa cada programa menor, mais fácil de manter e de revisar.

!!! note "Uma mudança de endereço"
    O Zaino nasceu na ZingoLabs. Em novembro de 2026, o desenvolvedor principal passou a publicá-lo pela empresa Umbriel Systems. A ZingoLabs lançou outro indexador, o **zingod**. Segundo o anúncio, ter dois indexadores mantidos de forma independente é bom para a Zcash.

## Mineração: quem fecha as páginas do caderno

Para fechar um bloco, quem minera precisa resolver um quebra-cabeça matemático difícil. Quem resolve primeiro ganha o direito de registrar o bloco e recebe uma **recompensa**: moedas novas e parte das taxas. Esse método se chama **prova de trabalho**.

- **O quebra-cabeça da Zcash se chama Equihash.** Hoje, para resolvê-lo com chance real, é preciso usar máquinas feitas só para isso, chamadas **ASIC**.
- **A dificuldade se ajusta sozinha.** Se muitos mineradores entram na rede, o quebra-cabeça fica mais difícil. Se saem, fica mais fácil. Assim, o ritmo médio dos blocos se mantém.
- **Parte da recompensa financia o desenvolvimento.** A [página 11](../trilha-4/11-quem-cuida-da-zcash.md) explica como ela é dividida.
- **Parte das taxas sai de circulação.** Desde a atualização NU7, 60% das taxas de cada envio vão para o **Mecanismo de Sustentabilidade da Rede (NSM)**, em vez de irem para quem minera.

## Blocos mais rápidos

O intervalo médio entre os blocos já mudou algumas vezes:

| Período | Um bloco a cada... |
|---|---|
| De 2016 a 2019 | 150 segundos (2,5 minutos) |
| A partir de 2019, com a atualização Blossom | 75 segundos |
| Desde novembro de 2026, com a NU7 | 25 segundos |

**O que melhora.** A primeira confirmação chega, em média, em 25 segundos. Isso ajuda em pagamentos no caixa, em depósitos em corretoras e em trocas como as do NEAR Intents, que vimos na [página 17](17-zcash-no-dia-a-dia.md).

**O que não muda.** A quantidade de moedas novas por dia continua a mesma: como há mais blocos, cada um paga uma recompensa menor. O limite total de 21 milhões de ZEC também continua.

**Os cuidados.** A NU7 criou limites para a quantidade de operações blindadas em cada bloco. Isso evita que as carteiras de celular tenham de baixar dados demais. A proposta também lembra que blocos mais frequentes dão a quem observa uma informação mais precisa sobre **quando** um envio aconteceu.

## O que vem por aí

Duas propostas estão em discussão em dezembro de 2026. Elas ainda são **rascunhos** e podem mudar:

- **Blocos a cada 20 segundos.** É a ZIP 223, que teve apoio nas consultas descritas na [página 15](15-governanca-e-votacoes.md). Ela precisa entrar em uma atualização de rede para valer.
- **NU8.** A ZIP 280 descreve uma atualização com as primeiras proteções contra os **computadores quânticos**, máquinas que, no futuro, poderão quebrar parte da criptografia usada hoje. Ela também começa a encerrar a entrada de dinheiro novo na pool Sapling.

Para acompanhar essas mudanças, veja a [página 14](../trilha-4/14-onde-acompanhar.md).

---

**Anterior:** [17. Zcash no dia a dia](17-zcash-no-dia-a-dia.md) · **Voltar ao** [início](../index.md)

## Fontes

- [Zebra (documentação oficial, em inglês)](https://zebra.zfnd.org/): o que é o nó Zebra.
- [Zaino (GitHub, em inglês)](https://github.com/umbriel-sys/zaino): o que faz um indexador e por que separá-lo do nó.
- [Zaino 0.11.0-rc1: a new home at Umbriel Systems (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zaino-0-11-0-rc1-a-new-home-at-umbriel-systems-and-a-big-step-forward/59544): mudança do Zaino para a Umbriel Systems e lançamento do zingod.
- [lightwalletd (GitHub, em inglês)](https://github.com/zcash/lightwalletd): servidor de dados para carteiras de celular.
- [Zallet (documentação oficial, em inglês)](https://zcash.github.io/zallet/): carteira de nó completo em fase de testes.
- [ZIP 307: protocolo para carteiras leves (em inglês)](https://zips.z.cash/zip-0307): blocos resumidos e como a carteira reconhece os próprios pagamentos sem revelar ao servidor.
- [Modelo de ameaças das carteiras (documentação da Zcash, em inglês)](https://zcash.readthedocs.io/en/latest/rtd_pages/wallet_threat_model.html): o que o servidor de dados pode e não pode ver.
- [Guia de mineração da Zcash (documentação da Zcash, em inglês)](https://zcash.readthedocs.io/en/latest/rtd_pages/zcash_mining_guide.html): prova de trabalho, Equihash e máquinas ASIC.
- [Quando o saldo pode ser gasto (suporte da Zodl, em inglês)](https://support.zodl.com/article/35-when-are-funds-spendable): confirmações exigidas antes de gastar.
- [ZIP 203: expiração de transações (em inglês)](https://zips.z.cash/zip-0203) e [ZIP 218 (em inglês)](https://zips.z.cash/zip-0218): prazo de expiração, mantido em cerca de 50 minutos depois da NU7.
- [ZIP 208: intervalo menor entre blocos (em inglês)](https://zips.z.cash/zip-0208): mudança de 150 para 75 segundos na atualização Blossom.
- [ZIP 218: blocos a cada 25 segundos (em inglês)](https://zips.z.cash/zip-0218): motivos, limites de operações por bloco, emissão diária e efeitos na privacidade.
- [ZIP 259: implantação da NU7 (em inglês)](https://zips.z.cash/zip-0259): o que a NU7 mudou, incluindo as taxas enviadas ao NSM.
- [ZIP 223: blocos a cada 20 segundos (rascunho, em inglês)](https://zips.z.cash/zip-0223): proposta em discussão.
- [ZIP 280: implantação da NU8 (rascunho, em inglês)](https://zips.z.cash/zip-0280): primeiras proteções contra computadores quânticos e fim da entrada de valores na Sapling.
