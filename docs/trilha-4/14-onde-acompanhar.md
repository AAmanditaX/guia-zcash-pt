# 14. Onde acompanhar a Zcash

!!! question "A pergunta desta página"
    Como saber o que está acontecendo na Zcash, e onde conferir uma informação?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## Por que isso importa

A Zcash é um projeto aberto. Não existe uma central que envia um comunicado único para todo mundo: as propostas são discutidas em público, as decisões ficam registradas em vários lugares e as notícias chegam por muitos canais.

Isso é uma vantagem, porque tudo pode ser conferido. Mas também significa que a informação está **espalhada**. Esta página organiza esse mapa em dois grupos:

- **fontes de origem**, onde as coisas acontecem (fórum, propostas, código, sites das organizações);
- **painéis que reúnem tudo em um só lugar**, como o OpenZcash, que facilitam a leitura.

## Em destaque: o OpenZcash

O **OpenZcash** ([openzcash.org](https://openzcash.org/zcg)) é um site e um projeto de **código aberto** que reúne, em um só lugar, informações públicas sobre o financiamento, a governança e o ecossistema da Zcash.

Ele foi criado por **Michael Guima (Michae2xl)**, que lidera a Zcash Brasil e hoje é *community lead* (líder de comunidade) da Shielded Labs. Ele apresentou o projeto no Fórum da Comunidade Zcash em junho de 2026. A ideia, nas palavras do autor, foi acabar com a rotina de abrir muitas abas para acompanhar o que acontece. O código está publicado no GitHub, com licença MIT, e o site também é listado entre os projetos da comunidade na ZecHub.

### O que você encontra lá

| Área do site | Para que serve |
|---|---|
| **ZCG** | Os projetos aprovados pelo comitê da Zcash Community Grants, os pagamentos, os destinatários, o comitê atual e as propostas em análise. |
| **Fundo dos coinholders** | Visão geral do fundo de 12% da recompensa de bloco (ZIP 1016), com propostas, resultados e atividade de votação. |
| **Cofre (*lockbox*) do fundo de desenvolvimento** | O valor guardado no cofre, lido diretamente da blockchain. |
| **Governança** | Votações, reuniões e eleições do comitê. |
| **Rede** e **Observatório ZEC** | Dados públicos da rede, do mercado e da oferta de ZEC. O guia não analisa preços nem dá orientação de investimento. |
| **Ecossistema** | Organizações, carteiras, projetos e a pilha Z3 (Zebra, Zaino e Zallet). |
| **Notícias** | Uma seção de notícias sobre a Zcash. |
| **Zarvis** | Um assistente de inteligência artificial que responde perguntas sobre a Zcash, inclusive em português, com indicação das fontes. |
| **API aberta** | Dados em formato JSON e CSV, de leitura, sem necessidade de chave, para quem quiser construir algo em cima deles. |

### Exemplos de perguntas que ele ajuda a responder

- Quais projetos a ZCG financiou neste ano?
- O que está em votação agora?
- Quem faz parte do comitê atual?
- O que mudou na rede desde a última atualização?

### Como usar com cuidado

!!! info "Três cuidados simples"
    1. **Ele reúne dados de outras fontes.** Segundo o autor, as informações vêm da planilha pública da ZCG, do GitHub (propostas), do fórum (atas e eleições) e de um explorador de blocos (cofre), com links para os originais. Quando houver diferença entre o painel e a fonte, **vale a fonte original**. O próprio autor diz que, se as fontes discordam, a planilha prevalece.
    2. **Ele é um projeto da comunidade.** O site se apresenta como um projeto próprio e, nas páginas que consultamos, não declara vínculo institucional com as organizações da [página 11](11-quem-cuida-da-zcash.md). O criador é uma pessoa conhecida e ativa na comunidade, o que ajuda a dar contexto, mas o ideal continua sendo conferir os dados na origem.
    3. **O Zarvis pode errar.** O próprio site avisa isso. Use as respostas como ponto de partida e confira nas fontes indicadas. E, como em qualquer lugar, **nunca digite frase-semente, chave privada ou chave de visualização** em um assistente ou site (veja a [página 9](../trilha-3/09-seguranca.md) e a [página 13](../trilha-5/13-chaves-de-visualizacao.md)).

O site também tem uma seção de carteiras, com a situação do suporte a endereços blindados em cada uma. Ela pode ser lida junto com a [página 7](../trilha-3/07-carteira.md), sem ser uma recomendação.

## As fontes de origem

Estes são os lugares onde as discussões e as decisões acontecem.

| Fonte | O que você encontra |
|---|---|
| [**Fórum da Comunidade Zcash**](https://forum.zcashcommunity.com) | Discussão de ideias e propostas, atas, anúncios de equipes e debates sobre atualizações. É o lugar principal para acompanhar decisões em andamento. |
| [**Repositório das ZIPs**](https://zips.z.cash) | As propostas oficiais de mudança (ZIPs), cada uma com seu autor, seu texto e seu status. Veja a seção abaixo sobre como ler esse status. |
| [**z.cash/network**](https://z.cash/network/) | Informações gerais da rede, avisos de atualização e visão geral do financiamento. |
| **GitHub** ([zcash](https://github.com/zcash) e [ZcashFoundation](https://github.com/ZcashFoundation)) | O código dos programas e a conversa técnica sobre ele. O repositório do zcashd, programa que deixou de ter suporte em julho de 2026, continua lá com o aviso de fim de vida. |
| **Sites e blogs das organizações** | Cada organização da [página 11](11-quem-cuida-da-zcash.md) publica os próprios comunicados. A Zcash Foundation, por exemplo, está em [zfnd.org](https://zfnd.org). |
| [**ZecHub**](https://zechub.wiki/zcash-community/community-projects) | Wiki mantida pela comunidade, em inglês, com explicações, lista de carteiras e um catálogo de projetos da comunidade (explorador de blocos, painéis de estatísticas, materiais de estudo e mídia em outras línguas). Por ser mantida pela comunidade, algumas páginas podem estar desatualizadas: confira a data e a fonte. |

!!! note "Reuniões abertas"
    - **Chamada Arborist:** reunião de desenvolvimento do protocolo, que acontece **quinzenalmente**. A ZecHub publica um resumo de cada uma.
    - **Zcon:** conferência **anual** da comunidade.
    - **Zeal e Gardening Club:** a documentação do zcashd cita essas chamadas mensais (atualizações gerais e apresentações de projetos de código aberto), mas não informa se continuam ativas. Confirme no fórum antes de planejar participar.

## Como ler uma ZIP

Uma ZIP (*Zcash Improvement Proposal*) é a forma pública de propor uma mudança. O que importa para quem lê sem ser da área técnica:

- Toda ZIP tem um **status**. Uma ZIP em **rascunho** (*Draft*) ainda está em discussão e **não é uma decisão**. Segundo o texto da ZIP 0, que descreve o processo, o avanço para o estágio seguinte depende de a pessoa autora considerá-la completa e de haver consenso nos debates públicos.
- Estar aprovada no papel não significa que a mudança já vale na rede. Para valer, ela precisa ser **incluída em uma atualização de rede**, ter o software publicado e chegar ao **momento combinado de ativação**.
- Cada ZIP tem um número e um título, o que ajuda a acompanhar. Você já viu alguns neste guia, como a ZIP 316 (chaves unificadas) e as ZIPs 1015 e 1016 (financiamento).

## Como ler o anúncio de uma atualização de rede

Quando a rede passa por uma atualização (NU), como a NU7 de novembro de 2026, que reduziu o intervalo entre blocos de 75 para 25 segundos, os anúncios seguem um padrão. Uma leitura em cinco perguntas:

1. **Qual é o nome e quando ela ativa?** Procure o nome (por exemplo, NU7) e a data ou a altura do bloco de ativação.
2. **Eu preciso fazer algo?** Quem usa uma carteira costuma só precisar mantê-la **atualizada**. Quem opera um nó precisa instalar a versão nova antes da data. O mecanismo das atualizações (ZIP 200) existe justamente para dar um período definido para essa troca.
3. **O que muda?** O anúncio deve listar as ZIPs incluídas.
4. **Onde confirmar?** Compare o fórum, o z.cash/network e o site da sua carteira.
5. **Quem está falando?** Desconfie de "atualização urgente" recebida por mensagem, e-mail ou link. Baixe sempre pelo site oficial da sua carteira (veja a [página 9](../trilha-3/09-seguranca.md)).

## Qual fonte para qual pergunta

| Se você quer saber... | Comece por... |
|---|---|
| O que está sendo debatido agora | Fórum da Comunidade Zcash |
| Se uma proposta já vale na rede | A ZIP, o anúncio da atualização e o z.cash/network |
| Quem recebeu financiamento da ZCG | OpenZcash, conferindo na planilha pública da ZCG |
| Qual versão da carteira usar | O site da própria carteira |
| Como um conceito funciona | Este guia e as fontes citadas em cada página |
| Se uma mensagem é golpe | A [página 9](../trilha-3/09-seguranca.md) |

## Bons hábitos

- **Veja a data.** Na Zcash, muita coisa mudou em 2026. Uma página sem data pode estar desatualizada.
- **Vá à origem.** Notícias, painéis e vídeos são úteis, mas costumam resumir. Procure o link para o fórum, a ZIP ou o comunicado.
- **Misture fontes.** Uma informação confirmada em dois lugares independentes é mais confiável do que repetida em dois sites que citam o mesmo texto.

---

**Anterior:** [13. Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md) · **Próxima:** [15. Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md)

## Fontes

**Sobre o OpenZcash**

- [Openzcash.org | public transparency (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/openzcash-org-public-transparency/56404): apresentação do projeto pelo autor em junho de 2026, origem dos dados e comentários da comunidade.
- [OpenZcash (repositório no GitHub, em inglês)](https://github.com/Michae2xl/openzcash): descrição do projeto, recursos, API aberta, origem dos dados, modelo somente de leitura e licença MIT.
- [OpenZcash · Zarvis (openzcash.org, em inglês)](https://openzcash.org/zarvis): seções do site, descrição do assistente, aviso de que ele pode errar e orientação de não compartilhar chaves.
- [OpenZcash · Zcash Wallets (openzcash.org, em inglês)](https://openzcash.org/wallets): seção de carteiras e critérios de verificação.
- [OpenZcash · Zcash Community Grants (openzcash.org, em inglês)](https://openzcash.org/zcg): contabilidade pública da ZCG e atalhos do site.
- [Community Projects (ZecHub, em inglês)](https://zechub.wiki/zcash-community/community-projects): listagem do OpenZcash e de outros projetos e materiais da comunidade.

**Sobre as demais fontes**

- [Zcash Documentation: Community Spaces (zcash.readthedocs.io, em inglês)](https://zcash.readthedocs.io/en/master/rtd_pages/ecosystem.html): fórum, Discord, chamadas periódicas, Zcon e organizações no GitHub.
- [Anúncio da chegada de Michael Guima à equipe da Shielded Labs (X, em inglês)](https://x.com/aquietinvestor/status/2120551576641351915): sua função de *community lead* na Shielded Labs, a liderança da Zcash Brasil e a autoria do OpenZcash, descrito como um recurso da comunidade com links para as fontes originais.
- [Arborist Call | Zcash Protocol Updates, 19/03/2026 (ZecHub, em inglês)](https://zechub.substack.com/p/arborist-call-zcash-protocol-updates-a2e): descrição das chamadas Arborist como reuniões quinzenais de desenvolvimento do protocolo.
- [Zcash Brazil | 2026 (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zcash-brazil-2026/53702): relatórios da Zcash Brasil, que incluem o trabalho de Michae2xl.
- [ZIP 0: ZIP Process (repositório zcash/zips, em inglês)](https://github.com/zcash/zips/blob/master/zip-0000.rst): como funciona o processo de propostas e os status.
- [Zcash Improvement Proposals (repositório zcash/zips, em inglês)](https://github.com/zcash/zips): lista das ZIPs e propostas para atualizações.
- [Zcash (repositório do zcashd no GitHub, em inglês)](https://github.com/zcash/zcash): aviso de fim de vida do zcashd.
- [Zcash's November upgrade (crypto.news, em inglês)](https://crypto.news/zcash-nu7-1-20-second-blocks-legal-defense-fund/): mudança do intervalo entre blocos de 75 para 25 segundos na atualização de novembro.
- [How Zcash Is Actually Governed (BloFin Academy, em inglês)](https://blofin.com/academy/education/zcash/zcash-governance-and-zips): limites do processo de ZIPs e o significado do status final.
- [Network Information (z.cash)](https://z.cash/network/): avisos de atualização e visão geral do financiamento.
