---
tipo: atualizável
---

# Quem cuida da Zcash

!!! question "A pergunta desta página"
    Quem mantém a Zcash funcionando, quem paga por isso e quem decide o que muda?

*Tempo de leitura: 9 minutos · Última revisão: dezembro de 2026*

## Sem dono, mas com muita gente

A Zcash é um projeto de **código aberto**: qualquer pessoa pode ler o código, e **não existe uma empresa ou pessoa que seja dona dela**. Quem a mantém é um conjunto de organizações independentes, equipes menores e voluntários.

Uma imagem ajuda: pense em um bairro construído por várias equipes de obras. Cada uma cuida de uma parte, ninguém é dono do bairro inteiro, e as mudanças importantes dependem de acordo entre os moradores e as equipes.

Para organizar a conversa, vamos olhar para três perguntas:

1. **Quem escreve e mantém o software?**
2. **Quem paga por esse trabalho?**
3. **Quem decide o que muda?**

!!! warning "Esta página muda rápido"
    O cenário descrito aqui é o de **dezembro de 2026** e passou por mudanças grandes durante este ano. Se você chegou depois, confira os links da seção [Onde acompanhar](#onde-acompanhar).

## 1. Quem escreve e mantém o software

Hoje o trabalho está dividido entre várias organizações. Esta é uma visão geral, e não uma lista completa:

| Organização | O que faz |
|---|---|
| **Zcash Foundation** | Organização sem fins lucrativos (nos Estados Unidos). Mantém o **Zebra**, o principal programa que roda a rede (o "nó"). Segundo o comunicado da Bootstrap, também recebeu o domínio z.cash. |
| **ZODL** (Zcash Open Development Lab) | Empresa formada em 2026 e liderada por Josh Swihart. Desenvolve a carteira **Zodl** (antes chamada Zashi) e participa do desenvolvimento da **Zallet**. |
| **Shielded Labs** | Organização sem fins lucrativos sediada na Suíça, mantida por doações. Faz pesquisa de longo prazo, como a proposta Crosslink e estudos sobre segurança futura. |
| **Project Tachyon** | Equipe de pesquisa e desenvolvimento do protocolo. |
| **Valar Group** | Equipe de desenvolvimento que publica o Zakura, uma variante do Zebra, e criou a cadeia usada nas votações de coinholders. |
| **ZingoLabs** | Equipe por trás da Zingo. Criou o Zaino, um serviço que entrega dados da blockchain para aplicativos, e, em novembro de 2026, lançou outro serviço com a mesma função, o zingod. |
| **Umbriel Systems** | Empresa do desenvolvedor principal do Zaino, que passou a publicá-lo em novembro de 2026. Veja a página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md). |

### E a ECC?

A **Electric Coin Company (ECC)** foi a empresa ligada à criação da Zcash. A rede foi lançada em 28 de outubro de 2016 por cientistas, conselheiros e engenheiros ligados à ECC, que apoiou a pesquisa e o desenvolvimento do protocolo até o início de 2026.

No início de 2026, veio a mudança da Zashi para a Zodl: a carteira desenvolvida pela ECC ganhou um novo nome, **Zodl**, e passou a ser desenvolvida por uma nova empresa, a **Zcash Open Development Lab (ZODL)**, liderada por **Josh Swihart**.

Em **27 de fevereiro de 2026**, o conselho da **Bootstrap**, a organização sem fins lucrativos que supervisionava a ECC, publicou um comunicado no fórum da comunidade. Entre outros pontos, ele informa que:

- a Bootstrap autorizou a transferência da tecnologia da carteira Zashi e da propriedade intelectual relacionada;
- a ECC iniciaria um encerramento ordenado das operações;
- o domínio z.cash, o learnzcash.com e a conta @zcash no X seriam transferidos para a Zcash Foundation.

O comunicado não cita o nome da empresa que recebeu a tecnologia. A mudança de nome da carteira foi anunciada pela ZODL no mesmo mês.

Com essa mudança, a ECC deixou de existir. O nome dela ainda aparece em alguns lugares: em dezembro de 2026, a App Store mostrava **The Zerocoin Electric Coin Company** como desenvolvedor da Zodl. Isso acontece porque a Zodl é o novo nome da Zashi, carteira desenvolvida pela ECC.

### O que mudou no software em 2026

- O programa antigo da rede, o **zcashd**, foi encerrado em julho de 2026 e substituído pelo **Zebra** (nó), pelo **Zaino** (dados) e pela **Zallet** (carteira). Segundo o resumo de uma chamada Arborist de fevereiro de 2026, o desenvolvimento da Zallet é feito pela equipe da ZODL.
- Em julho de 2026, a atualização **NU6.3** criou uma nova pool blindada, a **Ironwood**, como contamos na página [Como a privacidade funciona](../trilha-2/06-como-funciona.md).
- Em novembro de 2026, a atualização **NU7** reduziu o tempo entre blocos para 25 segundos.

## 2. Quem paga

Programar, pesquisar e revisar segurança custa dinheiro. Na Zcash, uma parte desse dinheiro vem da própria rede: a cada bloco criado, as novas moedas (a chamada **recompensa de bloco**) são divididas entre os mineradores e um **fundo de desenvolvimento**, o *Dev Fund*. Esse fundo mudou algumas vezes ao longo da história, sempre por decisão da comunidade:

| Período | Mineradores | Fundo de desenvolvimento |
|---|---|---|
| 2020 a 2024 | 80% | 20%, divididos entre a ECC, a Zcash Foundation e as subvenções comunitárias |
| Nov. 2024 a nov. 2025 | 80% | 8% para a Zcash Community Grants e 12% guardados em um "cofre" (*lockbox*) |
| Nov. 2025 a dez. 2026 | 80% | 8% para a Zcash Community Grants e 12% para o **Fundo controlado por coinholders** |
| Desde 17 de dez. 2026 (NU8) | 80% | 8% para um novo cofre, o **Future Dev and Legal Defense Fund**, e 12% para o Fundo controlado por coinholders, até a terceira divisão da recompensa (*halving*), em 2028 |

A página [Mineração, taxas e emissão](../aprofundamento/mineracao-taxas-emissao.md) explica de onde vem a recompensa de bloco e como ela diminui com o tempo.

Dois nomes aparecem muito nessa conversa:

- **Zcash Community Grants (ZCG).** Um comitê que escolhe e financia equipes independentes que trabalham em desenvolvimento e em outros projetos de interesse público da Zcash. Os valores são administrados pela Financial Privacy Foundation (FPF), e o trabalho é pago conforme as etapas são cumpridas. Desde a NU8, a ZCG não recebe mais a fatia de 8% e segue com os recursos que já tinha.
- **Fundo controlado por coinholders.** Os **coinholders**, ou seja, as pessoas que têm ZEC, votam diretamente sobre se e como esse dinheiro será usado, em geral para pagar por trabalhos que já foram concluídos.

## 3. Quem decide o que muda

Não há uma central de decisões. Existem alguns mecanismos que se complementam:

**As propostas (ZIPs).** *Zcash Improvement Proposals* são documentos públicos em que qualquer pessoa pode sugerir uma mudança. Eles são discutidos abertamente, e os editores do processo os organizam. É o caminho oficial das ideias técnicas.

**As atualizações de rede.** Uma mudança só passa a valer quando as equipes de software a incluem em uma atualização (chamada **NU**, de *Network Upgrade*) e as pessoas que operam a rede instalam essa versão. Foi assim com a NU6.3, que criou a pool Ironwood, com a NU7 e com a NU8. A lista completa está em [Atualizações da rede e a história do protocolo](../aprofundamento/atualizacoes-de-rede.md).

**As consultas à comunidade.** Para temas que envolvem dinheiro e rumos do projeto, há consultas organizadas por grupos da comunidade, incluindo painéis de opinião e a **votação de coinholders**. Nas votações mais recentes, o voto é feito por meio de uma cadeia criada para isso, que permite que o peso do voto venha do saldo de ZEC sem expor o saldo de cada participante, e o que conta é o saldo blindado.

### Um exemplo recente

Em novembro de 2026, coinholders e painéis da comunidade votaram o futuro dos 8% que iam para a ZCG. Entre as opções, a que reuniu maior apoio entre os coinholders foi redirecionar essa parcela para um novo cofre, chamado **Future Dev and Legal Defense Fund**. Os grupos organizadores chamaram o resultado de "consenso aproximado". A mudança passou a valer com a atualização **NU8**, em 17 de dezembro de 2026. Como o dinheiro do cofre poderá ser usado ainda depende de uma proposta futura.

Esse caso mostra bem como a Zcash funciona: a comunidade discute, vota, e só depois o software é atualizado. A página [Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md) explica esse caminho em detalhe.

## Onde acompanhar

- A página [14. Onde acompanhar a Zcash](14-onde-acompanhar.md) reúne os canais e apresenta o **OpenZcash**, um painel de código aberto da comunidade sobre financiamento, governança e ecossistema.
- [Fórum da Comunidade Zcash](https://forum.zcashcommunity.com): onde as propostas e os debates acontecem.
- [Repositório das ZIPs](https://zips.z.cash): as propostas oficiais e o seu andamento.
- [Informações da rede (z.cash)](https://z.cash/network/): visão geral do financiamento e das organizações.


## Fontes

**Fontes primárias sobre a ECC, a Bootstrap e a ZODL**

- [A message from the Bootstrap board (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/a-message-from-the-bootstrap-board/54329?page=2): comunicado do conselho da Bootstrap de 27 de fevereiro de 2026, com a transferência da tecnologia da Zashi, o encerramento da ECC e os domínios.
- [Relatório anual de 2025 da Cypherpunk Technologies, documento 10-K (SEC, em inglês)](https://www.sec.gov/Archives/edgar/data/1509745/000110465926051498/tm261086d3_ars.pdf): documento entregue a um órgão regulador, que descreve a formação da ZODL e a mudança de nome da carteira em fevereiro de 2026.
- [Cypherpunk Technologies announces $5M investment in ZODL (comunicado, Nasdaq, em inglês)](https://www.nasdaq.com/press-release/cypherpunk-makes-5m-investment-zcash-open-development-lab-zodl-2026-03-09): informa que a ZODL foi fundada e é liderada por Josh Swihart (9 de março de 2026).
- [Post "Moving Forward" da ZODL no X](https://x.com/zodl_co/status/2028574093013029356): anúncio da própria ZODL sobre a transferência da tecnologia e a mudança de nome da carteira.

**Demais fontes desta página**

- [What is Zcash? (Chainstack, em inglês)](https://chainstack.com/what-is-zcash/): organizações que mantêm a Zcash em 2026 e linha do tempo da Ironwood e da NU7.
- [What is Zcash? (whatiszcash.com, em inglês)](https://whatiszcash.com/): divisão da recompensa de bloco ao longo do tempo.
- [Network Information (z.cash)](https://z.cash/network/): fundo de desenvolvimento, cofre (*lockbox*) e organizações.
- [NU6.1: Coinholder-Directed Retroactive Grants Program (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/nu6-1-coinholder-directed-retroactive-grants-program/51713): fatias de 8% (ZCG) e 12% (fundo dos coinholders) da ZIP 1016.
- [Zcash (Blockworks Token Transparency, em inglês)](https://blockworks.com/token-transparency/filing/zcash): a FPF recebe e administra os 8% da ZCG.
- [ZIP 1016: Community and Coinholder Funding Model (espelho, em inglês)](https://zcash-zips-qedit.netlify.app/zip-1016): como o fundo controlado por coinholders funciona.
- [Zcash coinholders vote to cut off ZCG: now what? (Bankless, em inglês)](https://www.bankless.com/read/zcash-coinholders-vote-to-cut-off-zcg-now-what): resultado da votação de novembro de 2026 e próximos passos.
- [Zcash holders back 25-second blocks in NU7 vote (crypto.news, em inglês)](https://crypto.news/zcash-holders-back-25-second-blocks-in-nu7-vote/): cadeia de votação criada pela Valar Group.
- [Zcash activates Ironwood upgrade (The Block, em inglês)](https://www.theblock.co/news/ecosystems/2026-07-28-zcash-ironwood-upgrade-launching-new-shielded-pool-after-orchard-vulnerability-409934): ativação da Ironwood e organizações envolvidas.
- [Arborist Call | Zcash Protocol Updates, 19/02/2026 (ZecHub, em inglês)](https://zechub.substack.com/p/arborist-call-zcash-protocol-updates-345): resumo da chamada, que registra o desenvolvimento da Zallet pela equipe da ZODL.
- [ZIP 0: ZIP Process (site das ZIPs, em inglês)](https://zips.z.cash/zip-0000): como funciona o processo de propostas.
- [Zcash votes for 25-second blocks in NU7 (KuCoin, em inglês)](https://www.kucoin.com/blog/zcash-nu7-25-second-blocks-nsm-2031): votação de coinholders com saldo blindado.
