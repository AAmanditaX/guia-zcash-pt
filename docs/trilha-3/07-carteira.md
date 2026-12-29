---
tipo: atualizável
---

# Carteira, passo a passo

!!! question "A pergunta desta página"
    Como eu crio e uso uma carteira de Zcash com segurança?

*Tempo de leitura: 10 minutos · Última revisão: dezembro de 2026*

## O que é uma carteira

Na página [A blockchain sem jargão](../trilha-1/02-blockchain-sem-jargao.md), vimos que as moedas não ficam guardadas no seu celular: elas são anotações na blockchain. O que você guarda são as **chaves**, que provam que você tem o direito de mexer naquelas anotações.

A **carteira** é o aplicativo (ou aparelho) que guarda essas chaves e permite **receber, enviar e acompanhar** seu saldo. Pense num chaveiro: o dinheiro não está nele, mas quem tem as chaves tem o acesso.

## Antes de começar: escolhendo uma carteira

Existem muitas carteiras para Zcash, e a lista muda com o tempo: surgem novas, outras mudam de nome ou deixam de ser mantidas. Um exemplo é a carteira que se chamava Zashi e, em 2026, passou a se chamar **Zodl**. Por isso, vale conferir no site oficial de cada projeto na hora de escolher.

Para quem está começando, estes critérios ajudam:

- **Suporte a endereços blindados**, para poder usar a privacidade da Zcash. Nem toda carteira que guarda ZEC oferece isso. Segundo o OpenZcash, por exemplo, a Trezor e a Gem Wallet guardam apenas ZEC transparente.
- **Código aberto**, para que qualquer pessoa possa examinar como a carteira funciona.
- **Manutenção ativa**: atualizações recentes e uma equipe responsável por ela.
- **Compatibilidade com as atualizações de 2026.** A carteira precisa estar na versão que acompanha as atualizações de rede de 2026, como a **NU6.3**, que criou a pool Ironwood, a **NU7** e a **NU8**. A página [Atualizações da rede e a história do protocolo](../aprofundamento/atualizacoes-de-rede.md) explica cada uma. Quem tinha saldo na antiga pool Orchard pode movê-lo para a Ironwood, e as carteiras compatíveis costumam avisar e oferecer essa migração.
- **Origem confiável**: baixada da loja oficial do seu celular ou do site do projeto.

### Algumas carteiras para conhecer

A tabela abaixo reúne carteiras com suporte a endereços blindados, em ordem alfabética. Ela **não é um ranking nem uma recomendação**: cada pessoa tem um uso diferente. As informações vêm das páginas dos próprios projetos e de listas mantidas pela comunidade, e podem ter mudado quando você ler. Se algum termo for novo para você, consulte o [glossário](../glossario.md).

| Carteira | Onde usar | Quem desenvolve | Código aberto | Destaques, segundo o projeto |
|---|---|---|---|---|
| **Noir** | Extensão do navegador Chrome | Parte da equipe da Rhea Finance. O desenvolvimento foi financiado por uma subvenção (*grant*) da Zcash Community Grants | Sim | Além do ZEC, funciona com outras redes, como a Ethereum. Conecta o ZEC blindado a serviços financeiros que funcionam sem banco (DeFi), como troca e empréstimo. Funciona com as carteiras de hardware Ledger e Keystone, com alguns limites. Os relatórios de auditoria da empresa BlockSec são públicos. Lançada em maio de 2026, com o código aberto por completo em outubro. A versão para celular está prevista para o início de 2027. |
| **Vizor** | Celular (Android e iOS) e computador (macOS, Windows e Linux) | KPLR, empresa que também desenvolve a carteira Keplr. O código fica na organização chainapsis, no GitHub | Sim (licença Apache-2.0) | Blindada por padrão. Funciona com as carteiras de hardware Ledger e Keystone. O site diz que ela ainda não passou por uma auditoria independente e que uma está planejada. |
| **Zingo** | Celular (Android e iOS) e computador | Zingo Labs | Sim | Tem versão em português: o Fórum da Comunidade Zcash registra o suporte ao idioma desde a versão 1.3.5. Confira no aplicativo. |
| **Zkool** | Celular e computador | Hanh (hhanh00), criador da YWallet | Sim | Várias contas, opção de exigir a aprovação de mais de uma pessoa para gastar (assinatura múltipla, com a técnica FROST) e suporte à Ledger. A documentação avisa que ela é mais difícil de usar. Indica ser sucessora da YWallet. Há um [guia da comunidade com capturas de tela](https://forum.zcashcommunity.com/t/guide-for-zkool-wallet-a-practical-guide-with-3-wallets-screenshots-real-funds/53155), de novembro de 2025, anterior à Ironwood. |
| **Zodl** | Celular (Android e iOS) | ZODL (Zcash Open Development Lab) | Sim | Foco no uso blindado no celular. Na App Store, os idiomas informados em dezembro de 2026 são inglês e espanhol. Tem o CrossPay, para pagar com ZEC quem recebe em outra moeda. |

### Troca de moedas e proteção do IP

As cinco carteiras da tabela permitem **trocar** ZEC por outras criptomoedas, e vice-versa, sem sair do aplicativo. Todas usam o **NEAR Intents**, um serviço que explicamos na página [Zcash no dia a dia](../trilha-6/17-zcash-no-dia-a-dia.md).

Elas diferem mais em outro ponto: a proteção do **endereço IP**, o número que identifica a sua conexão na internet. Os pagamentos blindados escondem os dados da transação, mas não escondem o IP. Para isso, algumas carteiras usam uma destas redes:

- **Tor:** faz a conexão passar por vários computadores no caminho, para esconder de onde ela saiu.
- **Nym:** também passa por vários computadores e, além disso, mistura as mensagens de muitas pessoas. Assim, fica mais difícil ligar quem enviou ao que foi enviado.

| Carteira | Troca dentro do aplicativo | Proteção do IP |
|---|---|---|
| **Noir** | NEAR Intents | **Só na saída da Orchard**, a pool antiga. O recurso se chama envio privado (*Private Broadcast*), já vem ligado e usa o **ZeroIndexer**, explicado abaixo. Os pagamentos do dia a dia, feitos na Ironwood, e a sincronização usam a conexão comum. Para a migração, o aplicativo também sugere usar a NymVPN ou a Tor por fora. |
| **Vizor** | NEAR Intents | **Tor**, opcional, no celular e no computador. No computador, cobre a sincronização e os envios e, se a Tor falhar, a carteira bloqueia a conexão direta. |
| **Zingo** | NEAR Intents e outros serviços, reunidos pelo SwapKit | **Nym**. No celular, fica sempre ligada; no computador, dá para desligar, e ela volta ligada ao reabrir o programa. Cobre os pagamentos, mas não a sincronização nem as cotações de troca. |
| **Zkool** | NEAR Intents | **Tor**, **Nym** ou outro intermediário, à escolha da pessoa, para falar com os servidores da Zcash. |
| **Zodl** | NEAR Intents | **Tor**, opcional, em fase de testes (beta). Cobre os envios, os dados das transações e as cotações. |

**Por que a Noir protege justamente a saída da Orchard?** Desde julho de 2026, nenhum valor novo entra na Orchard: o saldo que ainda está lá só pode sair, em geral migrando para a **Ironwood**, a pool atual. Nessa passagem, o **valor fica visível** na blockchain, como explica a página [Pools: onde o dinheiro fica](../trilha-5/12-pools.md). Se alguém também souber de qual IP veio o envio, pode ligar o valor à pessoa. Quem já tem todo o saldo na Ironwood não passa por essa etapa.

É esse risco que o **ZeroIndexer** procura reduzir. Ele é um intermediário entre a carteira e a rede, e é um projeto novo, da Shielded Labs. A própria equipe avisa que a proteção ainda é parcial: quem fornece a sua internet, por exemplo, ainda pode ligar o seu IP ao envio. E, se o serviço falhar, a Noir envia pela conexão comum.

!!! tip "Vale conferir nas configurações"
    Quando a proteção é opcional, é você quem precisa ligá-la. Se puder, ative antes da primeira sincronização. A carteira pode ficar um pouco mais lenta, o que é normal.

### Coleta de dados

Outro ponto que vale comparar é o que a **equipe da carteira** recebe sobre o seu uso. Muitos aplicativos enviam **estatísticas de uso**, como as telas que você abre, e **relatórios de falhas**, quando algo dá errado. Isso ajuda a melhorar o aplicativo, mas também é informação sobre você.

| Carteira | O que a equipe recebe, segundo o projeto |
|---|---|
| **Noir** | A versão de 13 de dezembro de 2026 passou a enviar estatísticas de uso **por padrão**. Segundo a política de privacidade, elas podem incluir valores de transações, taxas e saldos, inclusive os protegidos, mas não endereços, chaves ou a frase-semente (*seed phrase*). **Dá para desligar** em *Settings > Security & Privacy* (Configurações > Segurança e Privacidade). |
| **Vizor** | Diz não usar ferramentas de estatísticas, de publicidade nem de relatórios de falhas. Na App Store, declara que não coleta dados. |
| **Zingo** | Na App Store, declara que não coleta dados. |
| **Zkool** | Na App Store, declara que não coleta dados. |
| **Zodl** | Recebe dados de uso **anônimos**: relatórios de falhas, erros, telas visitadas e o total de carteiras criadas. Diz não ter acesso às transações blindadas nem aos memorandos. Na App Store, declara coletar dados de diagnóstico, não vinculados à sua identidade. |

!!! note "Como ler esta tabela"
    As informações vêm do que cada projeto **declara** na política de privacidade ou na App Store. A Apple não confere essas declarações. A Noir é uma extensão do navegador e não está na App Store. Coleta de dados também é diferente da visibilidade do **endereço IP**, que vimos na seção anterior: mesmo uma carteira que não coleta nada se conecta a servidores que podem ver o seu IP.

!!! tip "Vale conferir nas configurações"
    Se a carteira tiver uma opção para desligar as estatísticas de uso, você pode desligá-la. A carteira continua funcionando normalmente.

### Outras carteiras

Existem ainda muitas outras, e várias chegaram em 2026. Alguns exemplos, sem pretender esgotar a lista:

- **Carteiras que guardam várias moedas**, como a Cake Wallet, a Edge e a Unstoppable, que, segundo o OpenZcash, também oferecem ZEC blindado.
- **Carteiras de hardware**, aparelhos que guardam as chaves fora do computador e do celular. Segundo o OpenZcash, a Keystone e a Ledger funcionam com ZEC blindado, desde que o aplicativo e o programa interno do aparelho (*firmware*) sejam compatíveis, e a Trezor guarda apenas ZEC transparente.
- **Carteiras no navegador**, como a Brave Wallet, que fica dentro do navegador Brave.
- **Ferramentas para pessoas desenvolvedoras**, como a **Zallet**, criada para substituir a carteira do zcashd, o programa antigo da rede. Ela funciona junto com um nó completo, ou seja, um computador que guarda e confere toda a blockchain. Segundo a documentação oficial, ainda está em fase de testes (beta), e o código não foi totalmente revisado.

Para ver uma lista mais ampla, com o estado de cada carteira, consulte a [seção de carteiras do OpenZcash](https://openzcash.org/wallets). Ela só considera capacidades documentadas e deixa como desconhecido o que não está comprovado. Este guia não verificou cada item dessa lista. A página [Carteiras, ferramentas e projetos](../ecossistema/carteiras-ferramentas-projetos.md) reúne outras carteiras, as que mudaram de nome ou pararam e o suporte de cada uma à NU8.

!!! info "Sobre segurança das carteiras"
    Este guia não avalia a segurança de nenhuma carteira. Carteiras novas, ou que ainda estão em fase de testes (beta), podem ter menos tempo de uso e menos revisões. Procure saber se o projeto passou por uma **auditoria independente** e comece com valores pequenos.

!!! warning "Cuidado com cópias falsas"
    Aplicativos e sites falsos, com nomes parecidos, existem para todas as carteiras. Antes de instalar, confira o nome de quem publica o aplicativo e prefira chegar até ele pelo site oficial do projeto, e não por anúncios ou mensagens de desconhecidos.

## Passo a passo

Nunca instalou uma carteira? A página [A carteira em imagens](../referencia/carteira-em-imagens.md) mostra as telas de verdade, com a tradução dos botões.

### 1. Instale a carteira

Baixe pela loja oficial do seu celular (ou pelo site do projeto, no caso do computador e do navegador), seguindo o caminho a partir do site oficial. Confira se a versão é recente.

### 2. Crie uma carteira nova

Ao abrir o aplicativo pela primeira vez, escolha a opção de **criar uma nova carteira**. O aplicativo vai gerar a sua **frase-semente** (*seed phrase*): uma sequência de palavras que funciona como chave-mestra da carteira.

### 3. Guarde a frase-semente (*seed phrase*) com muito cuidado {#3-guarde-a-frase-semente-com-muito-cuidado}

Este é o passo mais importante do guia inteiro. Quem tem a frase-semente (*seed phrase*) tem acesso ao dinheiro, e quem a perde pode perder a carteira para sempre.

- **Anote em papel**, com calma, na ordem certa e sem erros.
- **Guarde em um lugar seguro**, de preferência em mais de uma cópia, em locais diferentes.
- **Não tire foto nem print**, não salve em notas do celular, em e-mail ou em nuvem. Fotos costumam ser copiadas para a nuvem sem que a pessoa perceba.
- **Nunca compartilhe**. Nenhuma carteira, suporte ou projeto sério pede a sua frase-semente (*seed phrase*).

### 4. Veja o seu endereço de recebimento

Na tela de receber, a carteira mostra o seu endereço (em geral, um endereço unificado, como vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md)). Você pode copiá-lo ou mostrar um código de leitura (QR code).

### 5. Faça um teste com um valor pequeno

Antes de movimentar um valor maior, envie uma **quantia pequena** para a sua carteira e confirme que chegou. É o jeito mais simples de ter certeza de que tudo está funcionando.

### 6. Dê tempo para a carteira sincronizar

A carteira precisa se atualizar com a blockchain. Na primeira vez, isso pode levar um tempo, e o saldo só aparece depois.

### 7. Prefira o lado blindado

Quando o dinheiro chega por um endereço transparente, o valor fica à vista. Muitas carteiras oferecem a opção de **blindar** o saldo, passando-o para o lado protegido, como vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md). Veja se a sua carteira faz isso automaticamente ou se é preciso escolher essa opção.

### 8. Para enviar

Cole o endereço de quem vai receber, confira os primeiros e os últimos caracteres, digite o valor e confirme. **Confira o endereço com atenção antes de enviar**: transações em blockchain não podem ser desfeitas.

## Uma regra de ouro

Sua frase-semente (*seed phrase*) é sua. Não existe uma central para recuperá-la, e é isso que dá autonomia sobre o seu dinheiro. Também é isso que torna o cuidado indispensável.

## E agora?

Com a carteira pronta, vamos tratar das dúvidas mais comuns sobre a Zcash e de alguns mitos que circulam por aí.


## Fontes

- [Zodl is live on Google Play (Fórum da Comunidade Zcash)](https://forum.zcashcommunity.com/t/zodl-is-live-on-google-play/54859): mudança de nome da carteira Zashi para Zodl, em 2026.
- [Zcash Wallets (OpenZcash, em inglês)](https://openzcash.org/wallets): lista de carteiras de software e de hardware, com plataformas e situação do suporte ao ZEC blindado. O site informa que só considera capacidades documentadas.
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
- [Vizor (site oficial, em inglês)](https://vizor.cash/): troca pelo NEAR Intents.
- [Zcash Wallets With Tor (site da Vizor, em inglês)](https://vizor.cash/blog/zcash-tor-wallet/): como funciona a Tor na Vizor e comparação com outras carteiras, feita pela própria Vizor.
- [Zingo para celular](https://github.com/zingolabs/zingo-mobile) e [Zingo para computador](https://github.com/zingolabs/zingo-pc) (GitHub, em inglês): serviços de troca e o que passa, ou não, pela rede Nym.
- [Zkool (GitHub, em inglês)](https://github.com/hhanh00/zkool2): opções de conexão (direta, Tor, Nym ou intermediário) e troca pelo NEAR Intents.
- [Noir (site oficial, em inglês)](https://www.zknoir.com/): redes, carteiras de hardware e versões previstas.
- [Documentação da Noir (em inglês)](https://docs.zknoir.com/): troca pelo NEAR Intents, envio privado e limites de cada carteira de hardware.
- [Noir (GitHub, em inglês)](https://github.com/NoirWallet/noir-wallet): código, aviso sobre o uso da NymVPN ou da Tor e indicação das auditorias.
- [Relatórios de auditoria da BlockSec (GitHub, em inglês)](https://github.com/blocksecteam/audit-reports): auditorias da Noir de junho e dezembro de 2026.
- [ZeroIndexer (GitHub da Shielded Labs, em inglês)](https://github.com/ShieldedLabs/zero-indexer): como funciona, por que começou pela migração da Orchard para a Ironwood e o que ainda não protege.
- [A rede Nym (site oficial, em inglês)](https://nym.com/mixnet): como ela mistura as mensagens de várias pessoas.
- [Política de privacidade da Noir (documentação, em inglês)](https://docs.zknoir.com/privacy-policy) e [histórico de versões da Noir (GitHub, em inglês)](https://github.com/NoirWallet/noir-wallet/blob/main/CHANGELOG.md): estatísticas de uso ligadas por padrão desde a versão 2.2.0, de 13 de dezembro de 2026, o que pode ser enviado e como desligar.
- [Política de privacidade da Vizor (em inglês)](https://vizor.cash/privacy-policy.html): sem ferramentas de estatísticas, publicidade ou relatórios de falhas.
- [Política de privacidade da Zodl (em inglês)](https://zodl.com/privacy-policy): dados de uso anônimos recebidos pela equipe.
- Páginas na App Store brasileira da [Vizor](https://apps.apple.com/br/app/vizor-private-zcash-wallet/id6776591245), da [Zingo](https://apps.apple.com/br/app/zingo/id1668209531), da [Zkool](https://apps.apple.com/br/app/zkool/id6736854027) e da [Zodl](https://apps.apple.com/br/app/zodl-zcash-wallet/id1672392439): seção "Privacidade do app", consultada em dezembro de 2026.
- [Como ativar a proteção da Tor (suporte da Zodl, em inglês)](https://support.zodl.com/article/17-enabling-tor-protection): o que passa pela Tor na Zodl.
- [Zcash activates Ironwood (Forklog, em inglês)](https://forklog.com/en/news/zcash-activates-ironwood-update-following-critical-vulnerability): as carteiras compatíveis com a Ironwood oferecem a migração do saldo da Orchard.
