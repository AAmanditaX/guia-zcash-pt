---
tipo: atualizável
---

# Carteiras, ferramentas e projetos

!!! question "A pergunta desta página"
    O que já existe para usar a Zcash, para que serve cada coisa e como saber se ainda está em dia?

*Tempo de leitura: 9 minutos · Última revisão: dezembro de 2026*

Pense nesta página como o guia de lojas de um shopping: ela mostra o que existe e para que serve, para você saber em qual porta bater. Ela **não é uma recomendação nem uma lista completa**.

!!! tip "Está começando agora?"
    Você só precisa de uma carteira. Vá direto para a página [Carteira, passo a passo](../trilha-3/07-carteira.md), que compara as principais e explica como começar. Volte aqui quando quiser conhecer o resto.

## O que você quer fazer?

| Eu quero... | Procure por | Exemplos nesta página |
|---|---|---|
| Guardar, enviar e receber ZEC | Uma **carteira** | Zodl, Zingo, Zkool, Vizor, Noir |
| Guardar as chaves fora do celular | Uma **carteira de hardware** | Keystone, Ledger |
| Receber pagamentos na minha loja | Uma **ferramenta de cobrança** | CipherPay, BTCPay Server |
| Transformar ZEC em reais, ou reais em ZEC | Uma **ponte com o Pix** | 0xramp |
| Receber doações | Uma **ferramenta para quem cria conteúdo** | LiveZEC, Free2Z |
| Conferir um bloco ou uma transação | Um **explorador de blocos** | Zcash Explorer, ZecBlock |
| Ajudar a manter a rede | Um **nó** | Zebra, Zakura |

## Carteiras

### As cinco que o guia compara

A página [Carteira, passo a passo](../trilha-3/07-carteira.md) compara estas cinco em detalhe: quem desenvolve, a troca de moedas, a proteção do IP e a coleta de dados. Aqui, acrescentamos o que mudou com a **NU8**, a atualização de 17 de dezembro de 2026, que criou os **endereços transparentes pós-quânticos**.

| Carteira | Onde usar | Endereços pós-quânticos, em dezembro de 2026 |
|---|---|---|
| **Noir** | Extensão do navegador Chrome | Cria esses endereços, com o nome *Quantum-Safe*. |
| **Vizor** | Celular e computador | Tem uma área separada para esse saldo, o cofre pós-quântico (*Post-quantum vault*). |
| **Zingo** | Celular e computador | A versão 3.1.1 para celular **paga** a esses endereços. Segundo um guia publicado no Fórum em 17 de dezembro, ela ainda não os cria. |
| **Zkool** | Celular e computador | Mostra, recebe e gasta. |
| **Zodl** | Celular | Cria esses endereços e move o saldo para eles, desde a versão 3.23. |

!!! info "Pós-quântico não quer dizer privado"
    Um endereço transparente pós-quântico protege contra um computador quântico no futuro, mas o saldo e os valores ficam **públicos**. A Zodl avisa isso no próprio aplicativo. Para ter privacidade, o caminho continua sendo a pool **Ironwood**. A página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md) conta mais sobre a NU8.

### Outras carteiras com ZEC blindado

| Carteira | Onde usar | Para que serve, segundo o projeto |
|---|---|---|
| **Brave Wallet** | Computador, dentro do navegador Brave | Carteira de várias moedas que já vem no navegador. |
| **Cake Wallet**, **Edge** e **Unstoppable** | Celular | Guardam várias moedas no mesmo aplicativo. |
| **Zapp** | Android. No iPhone, em fase de testes | Junta carteira e mensagens protegidas. Foi feita a partir do código da Zodl e cita o Pix entre as formas de comprar e gastar. |
| **Zucchini** | Android e extensão do navegador Chrome | Envio e recebimento blindados. As trocas usam endereços públicos. |

### Carteiras de hardware

São aparelhos que guardam as chaves fora do computador e do celular. Segundo o OpenZcash:

- **Keystone** e **Ledger** funcionam com ZEC blindado, junto com um aplicativo compatível;
- **Trezor** guarda apenas ZEC transparente.

### Carteiras que mudaram ou pararam

Um nome antigo em um tutorial pode levar você ao lugar errado. Estes são os casos mais comuns:

- **Zashi:** passou a se chamar **Zodl** em 2026. É a mesma carteira.
- **YWallet:** quem a mantém encerrou o suporte à Zcash e indica a **Zkool** no lugar.
- **zcashd:** o programa antigo da rede, que tinha uma carteira dentro, foi encerrado em julho de 2026. A substituta é a **Zallet**, ainda em fase de testes (beta).
- **Nighthawk** e **Zecwallet Lite:** o código foi arquivado, ou seja, não recebe mais atualizações.

!!! warning "Usa uma dessas?"
    Não apague o aplicativo antes de conferir se você tem a **frase-semente** (*seed phrase*) guardada. É com ela que se recupera o saldo em outra carteira. Digite a frase somente dentro da carteira nova, baixada do site oficial, e nunca em um site ou em uma conversa. Veja a página [Segurança e golpes](../trilha-3/09-seguranca.md).

## Para vender e receber

| Ferramenta | Para quem | O que faz, segundo o projeto |
|---|---|---|
| **CipherPay** | Lojas físicas e virtuais | Cria links de pagamento e se conecta a lojas Shopify e WooCommerce. Quem compra pode pagar com outras criptomoedas, e a loja recebe ZEC blindado. |
| **BTCPay Server**, com o complemento de Zcash | Quem quer cuidar do próprio sistema | Programa de cobrança que a loja pode instalar no próprio servidor. Exige mais conhecimento técnico. |
| **[0xramp](https://0xramp.app/)** | Quem vende e quer receber em reais, ou quem quer pagar com ZEC | Vende ZEC e recebe um **Pix**, ou compra ZEC pagando com Pix. Também tem a opção *Pagar com QR*, em fase de testes: quem compra envia ZEC, e a loja recebe um Pix. |
| **LiveZEC** | Quem faz transmissões ao vivo | Recebe doações e mostra o aviso na tela da transmissão. |
| **Free2Z** | Quem escreve e publica | Página para publicar textos e receber apoio direto. |

A CipherPay e o complemento do BTCPay Server pedem uma **chave de visualização**, que mostra os pagamentos, mas não permite gastar. Por isso, use uma conta separada só para a loja. A página [Zcash no dia a dia](../trilha-6/17-zcash-no-dia-a-dia.md) traz os cuidados e um tutorial em português.

Na **0xramp**, o ZEC passa por endereços **transparentes**, e o valor fica público. Antes de usar, veja os cuidados, os limites e o passo a passo em português na [seção sobre a 0xramp](../trilha-6/17-zcash-no-dia-a-dia.md#caminho-2-0xramp-entre-zec-e-reais).

!!! note "Transparência"
    A 0xramp recebe uma subvenção da Zcash Community Grants, e um dos seus criadores também lidera a Zcash Brasil. A autora deste guia, Amanda Camargo, faz parte do time de contribuidores da Zcash Brasil.

## Exploradores de blocos

Um **explorador de blocos** é um site que mostra o que está escrito na blockchain, como uma consulta pública ao caderno da rede. Ele serve para ver se uma transação já entrou em um bloco ou qual é o bloco mais recente.

| Site | O que mostra |
|---|---|
| **[Zcash Explorer](https://mainnet.zcashexplorer.app/)** | Blocos, transações, fila de espera, saldo das pools e atualizações da rede. |
| **[ZecBlock](https://zecblock.com/)** | Blocos, transações, endereços e estatísticas das pools blindadas. Tem código aberto. |
| **[Blockchair](https://blockchair.com/zcash)** | Dados da Zcash e de várias outras blockchains. |
| **[ZecGlobe](https://zecglobe.com/)** | Não mostra transações. É um mapa dos nós da rede pelo mundo. |

**O que aparece em cada caso.** Em uma transação transparente, o explorador mostra endereços e valores. Em uma transação totalmente blindada, mostra que ela existe e quanto pagou de taxa, mas não quem enviou, quem recebeu nem o valor.

!!! warning "Dois cuidados com exploradores"
    1. **Pesquisar também deixa rastro.** O site pode ver o seu IP e o que você procurou. Quem pesquisa o próprio endereço ou a própria transação dá uma pista de que aquilo é seu.
    2. **Não cole a sua chave de visualização em um site.** Alguns exploradores têm essa opção, mas quem recebe a chave passa a poder ver as suas transações. Use a sua própria carteira para isso. Veja a página [Chaves de visualização](../trilha-5/13-chaves-de-visualizacao.md).

## Os programas da rede

Quem só usa uma carteira não precisa instalar nada disto. São os programas que mantêm a Zcash funcionando por trás.

| Programa | O que é | Quem mantém |
|---|---|---|
| **Zebra** | Nó: guarda e confere toda a blockchain | Zcash Foundation |
| **Zakura** | Nó, feito a partir do Zebra, com foco em velocidade e em ocupar menos espaço | Valar Group e Project Tachyon |
| **Zaino**, **zingod** e **lightwalletd** | Organizam os dados da blockchain para as carteiras de celular | Umbriel Systems, ZingoLabs e projeto Zcash, nessa ordem |
| **Zallet** | Carteira que funciona junto com um nó completo (beta) | Projeto Zcash, com a equipe da ZODL |
| **zecd** | Carteira para servidores, usada por empresas e serviços | zec.rocks |

Ter **dois nós** feitos por equipes diferentes ajuda a rede: se um deles tiver um defeito, o outro pode continuar funcionando. A página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md) mostra como essas peças trabalham juntas.

## Projetos em desenvolvimento

- **Tachyon:** projeto para uma nova versão do lado blindado da Zcash, que atenda muito mais gente.
- **FROST:** técnica, desenvolvida em código aberto pela Zcash Foundation, que divide a autorização de gasto entre várias pessoas. A Zkool já oferece.
- **ZeroIndexer:** intermediário da Shielded Labs que ajuda a esconder o IP em alguns envios. A Noir já usa na saída da Orchard.

Projetos em desenvolvimento podem mudar de rumo ou de prazo. A página [Onde acompanhar a Zcash](../trilha-4/14-onde-acompanhar.md) mostra onde ver as novidades.

## Como saber se um projeto está em dia

Antes de instalar algo, desta página ou de qualquer outra, faça cinco perguntas:

1. **Quando saiu a última versão?** Depois da NU8, a versão precisa ser de dezembro de 2026 ou mais nova. Uma carteira antiga pode deixar de enviar ou de mostrar o saldo certo.
2. **Quem faz?** Procure o nome da equipe e um canal de contato.
3. **O código é aberto?** Isso permite que outras pessoas confiram o programa.
4. **Houve auditoria?** É uma revisão feita por uma empresa de fora. Ajuda, mas vale só para a versão revisada e não garante que não haja falhas.
5. **O link veio de onde?** Entre pelo site oficial do projeto, e não por anúncio, mensagem ou resultado patrocinado de busca.

E comece sempre com um **valor pequeno**.

---

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

**Listas gerais**

- [Carteiras (OpenZcash, em inglês)](https://openzcash.org/wallets): plataformas e suporte a ZEC blindado de cada carteira.
- [Histórico dos projetos (OpenZcash, em inglês)](https://openzcash.org/ecosystem/history): fim do suporte da YWallet à Zcash e carteiras arquivadas.
- [Ecossistema da Zcash (z.cash, em inglês)](https://z.cash/ecosystem/): exploradores, ferramentas de pagamento e o nó Zakura.

**Carteiras**

- [Como passar pela NU8 com a Zodl (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/navigating-nu8-with-zodl/60295): endereços pós-quânticos na versão 3.23 e o aviso de que eles são públicos.
- Notas de versão no GitHub, em inglês: [Noir](https://github.com/NoirWallet/noir-wallet/releases), [Vizor](https://github.com/chainapsis/vizor-wallet/releases), [Zingo](https://github.com/zingolabs/zingo-mobile/releases) e [Zkool](https://github.com/hhanh00/zkool2/releases).
- [Guia da NU8 e dos endereços Bonsai (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/60273): situação das carteiras em 17 de dezembro de 2026.
- [Zapp (em inglês)](https://www.justzappit.xyz/) e [Zucchini (em inglês)](https://zucchinifi.xyz/): funções e plataformas.
- [Zallet (documentação oficial, em inglês)](https://zcash.github.io/zallet/): fase de testes e substituição da carteira do zcashd.

**Ferramentas e programas**

- [CipherPay (em inglês)](https://cipherpay.app/): formas de cobrança e recebimento em ZEC blindado.
- [Complemento de Zcash para o BTCPay Server (GitHub, em inglês)](https://github.com/btcpay-zcash/btcpayserver-zcash-plugin): uso de chave de visualização e de uma conta por loja.
- [Documentação da 0xramp (em inglês)](https://docs.0xramp.app/): compra, venda e pagamento com QR em fase de testes.
- [LiveZEC (em inglês)](https://livezec.app/) e [Free2Z (em inglês)](https://free2z.cash/): doações e publicação de textos.
- [Apresentação do ZecGlobe (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/59767): mapa dos nós da rede.
- [Zakura (em inglês)](https://zakura.com/about/): o que é e quem mantém.
- [zecd (GitHub, em inglês)](https://github.com/zecrocks/zecd): carteira para servidores.
- [FROST (Zcash Foundation, em inglês)](https://frost.zfnd.org/): autorização de gasto dividida entre várias pessoas.
