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

- **Suporte a endereços blindados**, para poder usar a privacidade da Zcash. Nem toda carteira que guarda ZEC oferece isso. Segundo o OpenZcash, por exemplo, a Trezor e a Gem Wallet guardam apenas ZEC transparente.
- **Código aberto**, para que qualquer pessoa possa examinar como a carteira funciona.
- **Manutenção ativa**: atualizações recentes e uma equipe responsável por ela.
- **Compatibilidade com as atualizações de 2026.** A carteira precisa estar na versão que acompanha as atualizações **Ironwood** e **NU7**, que vimos nas páginas [6](../trilha-2/06-como-funciona.md) e [11](../trilha-4/11-quem-cuida-da-zcash.md). Quem tinha saldo na antiga pool Orchard pode movê-lo para a Ironwood, e as carteiras compatíveis costumam avisar e oferecer essa migração.
- **Origem confiável**: baixada da loja oficial do seu celular ou do site do projeto.

### Algumas carteiras para conhecer

A tabela abaixo reúne carteiras com suporte a endereços blindados, em ordem alfabética. Ela **não é um ranking nem uma recomendação**: cada pessoa tem um uso diferente. As informações vêm das páginas dos próprios projetos e de listas mantidas pela comunidade, e podem ter mudado quando você ler. Se algum termo for novo para você, consulte o [glossário](../glossario.md).

| Carteira | Onde usar | Quem desenvolve | Código aberto | Destaques, segundo o projeto |
|---|---|---|---|---|
| **Noir** | Extensão do navegador Chrome | Parte da equipe da Rhea Finance. O desenvolvimento foi financiado por uma subvenção (*grant*) da Zcash Community Grants | Sim | Conecta a ZEC blindada a serviços financeiros que funcionam sem banco (DeFi), como troca e empréstimo. Lançada em maio de 2026, com o código aberto por completo em outubro. |
| **Vizor** | Celular (Android e iOS) e computador (macOS, Windows e Linux) | KPLR, empresa que também desenvolve a carteira Keplr. O código fica na organização chainapsis, no GitHub | Sim (licença Apache-2.0) | Blindada por padrão. Funciona com as carteiras de hardware Ledger e Keystone. O site diz que ela ainda não passou por uma auditoria independente e que uma está planejada. |
| **Zingo** | Celular (Android e iOS) e computador | Zingo Labs | Sim | Tem versão em português: o Fórum da Comunidade Zcash registra o suporte ao idioma desde a versão 1.3.5. Confira no aplicativo. |
| **Zkool** | Celular e computador | Hanh (hhanh00), criador da YWallet | Sim | Várias contas, opção de exigir a aprovação de mais de uma pessoa para gastar (assinatura múltipla, com a técnica FROST), suporte à Ledger e uso pela rede Tor, que esconde o endereço de internet. A documentação avisa que ela é mais difícil de usar. Indica ser sucessora da YWallet. Há um [guia da comunidade com capturas de tela](https://forum.zcashcommunity.com/t/guide-for-zkool-wallet-a-practical-guide-with-3-wallets-screenshots-real-funds/53155), de novembro de 2025, anterior à Ironwood. |
| **Zodl** | Celular (Android e iOS) | ZODL (Zcash Open Development Lab) | Sim | Foco no uso blindado no celular. Na App Store, os idiomas informados em dezembro de 2026 são inglês e espanhol. Tem troca (*swap*) dentro do aplicativo, como vimos na [página 10](10-como-obter-zec.md). |

Existem ainda muitas outras, e várias chegaram em 2026. Alguns exemplos, sem pretender esgotar a lista:

- **Carteiras que guardam várias moedas**, como a Cake Wallet, a Edge e a Unstoppable, que, segundo o OpenZcash, também oferecem ZEC blindada.
- **Carteiras de hardware**, aparelhos que guardam as chaves fora do computador e do celular. Segundo o OpenZcash, a Keystone e a Ledger funcionam com ZEC blindada, desde que o aplicativo e o programa interno do aparelho (*firmware*) sejam compatíveis, e a Trezor guarda apenas ZEC transparente.
- **Carteiras no navegador**, como a Brave Wallet, que fica dentro do navegador Brave.
- **Ferramentas para pessoas desenvolvedoras**, como a **Zallet**, criada para substituir a carteira do zcashd, o programa antigo da rede. Ela funciona junto com um nó completo, ou seja, um computador que guarda e confere toda a blockchain. Segundo a documentação oficial, ainda está em fase de testes (beta), e o código não foi totalmente revisado.

Para ver uma lista mais ampla, com o estado de cada carteira, consulte a [seção de carteiras do OpenZcash](https://openzcash.org/wallets). Ela só considera capacidades documentadas e deixa como desconhecido o que não está comprovado. Este guia não verificou cada item dessa lista.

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
- [Zcash Wallets (OpenZcash, em inglês)](https://openzcash.org/wallets): lista de carteiras de software e de hardware, com plataformas e situação do suporte à ZEC blindada. O site informa que só considera capacidades documentadas.
- [Best Zcash Wallet for Phone and Desktop (site da Vizor, em inglês)](https://vizor.cash/blog/zcash-desktop-wallet/): plataformas e suporte a Ledger e Keystone. É a descrição do próprio projeto.
- [Is Vizor Safe? (site da Vizor, em inglês)](https://vizor.cash/blog/is-vizor-safe): licença e situação da auditoria, segundo o próprio projeto.
- [Vizor wallet (GitHub, chainapsis)](https://github.com/chainapsis/vizor-wallet): código e licença da Vizor.
- [Retroactive Grant Application: Vizor Wallet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/retroactive-grant-application-vizor-wallet/57060): equipe responsável (KPLR), plataformas, recursos e licença, segundo a própria equipe.
- [Zkool Documentation (hhanh00.github.io)](https://hhanh00.github.io/zkool2): descrição oficial da Zkool, recursos e limitações.
- [Guide for Zkool wallet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/guide-for-zkool-wallet-a-practical-guide-with-3-wallets-screenshots-real-funds/53155): guia de um usuário, com correções do desenvolvedor.
- [Zcash Update post: 1 month live on Public Mainnet (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zcash-update-post-1-month-live-on-public-mainnet/56280): apresentação da Noir pela própria equipe, junho de 2026.
- [Rhea Finance: Zcash Gateway (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/rhea-finance-zcash-gateway-browser-wallet-cross-chain-defi/55073): pedido de subvenção da Noir, com valor e etapas de pagamento, aprovado pela Zcash Community Grants, e aviso da equipe, de 29 de outubro de 2026, sobre a abertura completa do código.
- [Zingo! Release Announcements (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/zingo-release-announcements/46895/10): suporte ao português na versão 1.3.5.
- [Zallet (documentação oficial, em inglês)](https://zcash.github.io/zallet/) e [repositório da Zallet (GitHub, em inglês)](https://github.com/zcash/zallet): carteira de nó completo em desenvolvimento, fase de testes beta e aviso de que o código não foi totalmente revisado.
- [Blog da Zingo (Zingo Labs, em inglês)](https://zingolabs.org/zingo/blog/): descrição da Zingo como carteira blindada para iOS e Android, criada pela Zingo Labs.
- [Zingo: release announcements (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zingo-labs-zcash-by-anyone-for-everyone/50698): a Zingo Labs e seus projetos.
- [Zodl: Zcash Wallet (F-Droid, IzzyOnDroid)](https://apt.izzysoft.de/ftp/repo/fdroid/index/apk/co.electriccoin.zcash.foss?repo=main): autoria (ZODL) e licença MIT.
- [Zodl: Zcash Wallet (App Store, em inglês)](https://apps.apple.com/us/app/zodl-zcash-wallet/id1672392439): idiomas informados para a versão de iPhone.
- [Zcash activates Ironwood (Forklog, em inglês)](https://forklog.com/en/news/zcash-activates-ironwood-update-following-critical-vulnerability): as carteiras compatíveis com a Ironwood oferecem a migração do saldo da Orchard.
