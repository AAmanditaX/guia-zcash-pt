# 7. Carteira, passo a passo

!!! question "A pergunta desta página"
    Como eu crio e uso uma carteira de Zcash com segurança?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## O que é uma carteira

Na [página 2](../trilha-1/02-blockchain-sem-jargao.md), vimos que as moedas não ficam guardadas no seu celular: elas são anotações na blockchain. O que você guarda são as **chaves**, que provam que você tem o direito de mexer naquelas anotações.

A **carteira** é o aplicativo (ou aparelho) que guarda essas chaves e permite **receber, enviar e acompanhar** seu saldo. Pense num chaveiro: o dinheiro não está nele, mas quem tem as chaves tem o acesso.

## Antes de começar: escolhendo uma carteira

Existem muitas carteiras para Zcash, e a lista muda com o tempo: surgem novas, outras mudam de nome ou deixam de ser mantidas. Um exemplo é a carteira que se chamava Zashi e, em 2026, passou a se chamar **Zodl**. Por isso, vale conferir no site oficial de cada projeto na hora de escolher.

Para quem está começando, estes critérios ajudam:

- **Suporte a endereços blindados**, para poder usar a privacidade da Zcash. Nem toda carteira que guarda ZEC oferece isso: as carteiras que aceitam muitas moedas, em geral, guardam apenas o lado transparente.
- **Código aberto**, para que qualquer pessoa possa examinar como a carteira funciona.
- **Manutenção ativa**: atualizações recentes e uma equipe responsável por ela.
- **Compatibilidade com as atualizações de 2026.** A carteira precisa estar na versão que acompanha as atualizações **Ironwood** e **NU7**, que vimos nas páginas [6](../trilha-2/06-como-funciona.md) e [11](../trilha-4/11-quem-cuida-da-zcash.md). Quem tinha saldo na antiga pool Orchard pode movê-lo para a Ironwood, e as carteiras compatíveis costumam avisar e oferecer essa migração.
- **Origem confiável**: baixada da loja oficial do seu celular ou do site do projeto.

### Algumas carteiras para conhecer

A tabela abaixo reúne carteiras com suporte a endereços blindados, em ordem alfabética. Ela **não é um ranking nem uma recomendação**: cada pessoa tem um uso diferente. As informações vêm das páginas dos próprios projetos e de listas mantidas pela comunidade, e podem ter mudado quando você ler.

| Carteira | Onde usar | Quem desenvolve | Código aberto | Destaques, segundo o projeto |
|---|---|---|---|---|
| **Noir** | Extensão do navegador Chrome | Parte da equipe da Rhea Finance. O desenvolvimento foi financiado por uma subvenção (*grant*) da Zcash Community Grants | Sim | Conecta a ZEC blindada a aplicativos de finanças descentralizadas (DeFi), como troca e empréstimo. Lançada em maio de 2026. |
| **Vizor** | Computador (macOS, Windows e Linux); o site também informa versões para celular | KPLR, empresa que também desenvolve a carteira Keplr. O código fica na organização chainapsis, no GitHub | Sim (licença Apache-2.0) | Blindada por padrão. Funciona com as carteiras de hardware Ledger e Keystone. O site diz que ainda não teve auditoria formal de terceiros e que uma está planejada. |
| **Zingo** | Celular (Android e iOS) e computador | Zingo Labs | Sim | Segundo a ZecHub, tem versão em português e em espanhol. |
| **Zkool** | Celular e computador | Hanh (hhanh00), criador da YWallet | Sim | Várias contas, assinatura múltipla (FROST), suporte à Ledger e uso pela rede Tor. A documentação avisa que ela é mais difícil de usar. Indica ser sucessora da YWallet. Há um [guia da comunidade com capturas de tela](https://forum.zcashcommunity.com/t/guide-for-zkool-wallet-a-practical-guide-with-3-wallets-screenshots-real-funds/53155), de novembro de 2025, anterior à Ironwood. |
| **Zodl** | Celular (Android e iOS) | ZODL (Zcash Open Development Lab) | Sim | Foco no uso blindado no celular. Tem troca (*swap*) dentro do aplicativo, como vimos na [página 10](10-como-obter-zec.md). |

Existem ainda muitas outras, e várias chegaram em 2026. Alguns exemplos, sem pretender esgotar a lista:

- **Carteiras que guardam várias moedas**, como a Cake Wallet, a Edge e a Unstoppable, que também listam a Zcash.
- **Carteiras de hardware**, aparelhos que guardam as chaves fora do computador e do celular, como a Keystone e a Ledger.
- **Carteiras no navegador**, como a Zillions.
- **Ferramentas para pessoas desenvolvedoras**, como a **Zallet**, uma carteira de nó completo criada para substituir a carteira do zcashd e que ainda está em fase de testes (beta), segundo a ZecHub.

Para ver a lista mais completa e atualizada, que inclui o estado de cada carteira (se está em teste, por exemplo), consulte a [página de carteiras da ZecHub](https://zechub.wiki/using-zcash/wallets).

!!! info "Sobre segurança das carteiras"
    Este guia não avalia a segurança de nenhuma carteira. Carteiras novas, ou que ainda estão em fase de testes (beta), podem ter menos tempo de uso e menos revisões. Procure saber se o projeto passou por uma **auditoria independente** e comece com valores pequenos.

!!! warning "Cuidado com cópias falsas"
    Aplicativos e sites falsos, com nomes parecidos, existem para todas as carteiras. Antes de instalar, confira o nome de quem publica o aplicativo e prefira chegar até ele pelo site oficial do projeto, e não por anúncios ou mensagens de desconhecidos.

## Passo a passo

### 1. Instale a carteira

Baixe pela loja oficial do seu celular (ou pelo site do projeto, no caso do computador e do navegador), seguindo o caminho a partir do site oficial. Confira se a versão é recente.

### 2. Crie uma carteira nova

Ao abrir o aplicativo pela primeira vez, escolha a opção de **criar uma nova carteira**. O aplicativo vai gerar a sua **frase-semente**: uma sequência de palavras que funciona como chave-mestra da carteira.

### 3. Guarde a frase-semente com muito cuidado

Este é o passo mais importante do guia inteiro. Quem tem a frase-semente tem acesso ao dinheiro, e quem a perde pode perder a carteira para sempre.

- **Anote em papel**, com calma, na ordem certa e sem erros.
- **Guarde em um lugar seguro**, de preferência em mais de uma cópia, em locais diferentes.
- **Não tire foto nem print**, não salve em notas do celular, em e-mail ou em nuvem. Fotos costumam ser copiadas para a nuvem sem que a pessoa perceba.
- **Nunca compartilhe**. Nenhuma carteira, suporte ou projeto sério pede a sua frase-semente.

### 4. Veja o seu endereço de recebimento

Na tela de receber, a carteira mostra o seu endereço (em geral, um endereço unificado, como vimos na [página 5](../trilha-2/05-enderecos.md)). Você pode copiá-lo ou mostrar um código de leitura (QR code).

### 5. Faça um teste com um valor pequeno

Antes de movimentar um valor maior, envie uma **quantia pequena** para a sua carteira e confirme que chegou. É o jeito mais simples de ter certeza de que tudo está funcionando.

### 6. Dê tempo para a carteira sincronizar

A carteira precisa se atualizar com a blockchain. Na primeira vez, isso pode levar um tempo, e o saldo só aparece depois.

### 7. Prefira o lado blindado

Quando o dinheiro chega por um endereço transparente, o valor fica à vista. Muitas carteiras oferecem a opção de **blindar** o saldo, passando-o para o lado protegido, como vimos na página 5. Veja se a sua carteira faz isso automaticamente ou se é preciso escolher essa opção.

### 8. Para enviar

Cole o endereço de quem vai receber, confira os primeiros e os últimos caracteres, digite o valor e confirme. **Confira o endereço com atenção antes de enviar**: transações em blockchain não podem ser desfeitas.

## Uma regra de ouro

Sua frase-semente é sua. Não existe uma central para recuperá-la, e é isso que dá autonomia sobre o seu dinheiro. Também é isso que torna o cuidado indispensável.

## E agora?

Com a carteira pronta, vamos tratar das dúvidas mais comuns sobre a Zcash e de alguns mitos que circulam por aí.

---

**Anterior:** [6. Como a privacidade funciona](../trilha-2/06-como-funciona.md) · **Próxima:** [8. Mitos e perguntas frequentes](08-mitos-e-faq.md)

## Fontes

- [Zodl is live on Google Play (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zodl-is-live-on-google-play/54859): mudança de nome da carteira Zashi para Zodl, em 2026.
- [Zcash Wallets (OpenZcash)](https://openzcash.org/wallets): lista de carteiras e suporte a endereços blindados, mantida pela comunidade.
- [Wallets (ZecHub, em inglês)](https://zechub.wiki/using-zcash/wallets): lista comunitária com sistemas, código aberto, pools e estado de cada carteira, em dezembro de 2026.
- [Vizor: Best Zcash desktop wallets (site do Vizor, em inglês)](https://vizor.cash/blog/zcash-desktop-wallet/): plataformas, licença, suporte a Ledger e Keystone e situação da auditoria. É a descrição do próprio projeto.
- [Vizor wallet (GitHub, chainapsis)](https://github.com/chainapsis/vizor-wallet): código e licença da Vizor.
- [Retroactive Grant Application: Vizor Wallet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/retroactive-grant-application-vizor-wallet/57060): equipe responsável (KPLR), plataformas, recursos e licença, segundo a própria equipe.
- [Zkool Documentation (hhanh00.github.io)](https://hhanh00.github.io/zkool2): descrição oficial da Zkool, recursos e limitações.
- [Guide for Zkool wallet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/guide-for-zkool-wallet-a-practical-guide-with-3-wallets-screenshots-real-funds/53155): guia de um usuário, com correções do desenvolvedor.
- [Zcash Update post: 1 month live on Public Mainnet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zcash-update-post-1-month-live-on-public-mainnet/56280): apresentação da Noir pela própria equipe, junho de 2026.
- [Rhea Finance: Zcash Gateway (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/rhea-finance-zcash-gateway-browser-wallet-cross-chain-defi/55073): pedido de subvenção da Noir, com valor e etapas de pagamento, aprovado pela Zcash Community Grants.
- [Zcash Shielded News, Vol. 11 (ZecHub)](https://zechub.substack.com/p/zcash-shielded-news-vol11-64a): atualização da Zingo e suporte a português e espanhol.
- [Blog da Zingo (Zingo Labs, em inglês)](https://zingolabs.org/zingo/blog/): descrição da Zingo como carteira blindada para iOS e Android, criada pela Zingo Labs.
- [Zingo: release announcements (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zingo-labs-zcash-by-anyone-for-everyone/50698): a Zingo Labs e seus projetos.
- [Zodl: Zcash Wallet (F-Droid, IzzyOnDroid)](https://apt.izzysoft.de/ftp/repo/fdroid/index/apk/co.electriccoin.zcash.foss?repo=main): autoria (ZODL) e licença MIT.
- [Zcash activates Ironwood (Forklog, em inglês)](https://forklog.com/en/news/zcash-activates-ironwood-update-following-critical-vulnerability): as carteiras compatíveis com a Ironwood oferecem a migração do saldo da Orchard.
