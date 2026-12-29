---
tipo: atualizável
---

# Atualizações da rede e a história do protocolo

!!! question "A pergunta desta página"
    Por que a Zcash muda de tempos em tempos, e o que cada atualização trouxe?

*Tempo de leitura: 8 minutos · Última revisão: dezembro de 2026*

## Regras novas, com data marcada

Imagine que um país decide mudar uma regra de trânsito. A mudança é discutida, aprovada e anunciada com antecedência, e passa a valer para todo mundo no mesmo dia. Quem não se atualizar fica dirigindo com as regras antigas e passa a ter problemas.

Na Zcash, isso se chama **atualização de rede** (em inglês, *network upgrade*, ou **NU**). As novas regras não começam em uma data do calendário, mas em um **bloco** escolhido com antecedência, o **bloco de ativação**. Como cada bloco tem um número, todos os computadores da rede sabem exatamente quando a mudança começa.

O caminho até lá é sempre parecido:

1. **A proposta.** A mudança é descrita em uma ou mais **ZIPs**, as propostas públicas de melhoria.
2. **A discussão.** A comunidade debate no Fórum e, em alguns casos, participa de consultas, como mostra a página [Como a Zcash decide](../trilha-6/15-governanca-e-votacoes.md).
3. **O software.** As equipes publicam versões novas dos programas que mantêm a rede.
4. **A ativação.** Quem opera a rede instala o software novo. Quando o bloco de ativação chega, as regras novas passam a valer.

Para quem usa uma carteira, quase sempre basta **manter o aplicativo atualizado**. A carteira cuida do resto.

!!! info "Nomes de plantas e números: pools e atualizações"
    - **As pools blindadas têm nomes de plantas:** *Sprout* (broto), *Sapling* (muda), *Orchard* (pomar) e *Ironwood* (pau-ferro, uma madeira muito resistente).
    - **As atualizações de rede são chamadas de NU**, de *Network Upgrade*, seguida de um número: NU5, NU6.3, NU8.
    - **As cinco primeiras atualizações também tinham nome próprio:** Overwinter, Sapling, Blossom, Heartwood e Canopy. A atualização Sapling ganhou o mesmo nome da pool que criou. Desde a NU5, de 2022, as atualizações usam apenas a sigla e o número, e a pool criada por cada uma tem o seu próprio nome: a NU5 criou a Orchard, e a NU6.3 criou a Ironwood.

## Todas as atualizações, uma a uma

As datas abaixo são as do bloco de ativação, no horário universal (UTC). No horário de Brasília, algumas caíram na noite do dia anterior.

| Atualização | Data | Bloco | O que mudou, em linguagem simples |
|---|---|---|---|
| **Lançamento** | 28 de outubro de 2016 | 0 | A rede começa, com o lado transparente e a primeira pool blindada, a **Sprout**. |
| **Overwinter** | 26 de junho de 2018 | 347.500 | Preparou a rede para atualizações seguras e criou o **prazo de expiração** dos envios. |
| **Sapling** (atualização) | 29 de outubro de 2018 | 419.200 | Nova pool, também chamada **Sapling**, que tornou os envios blindados rápidos o bastante para o celular. |
| **Blossom** | 11 de dezembro de 2019 | 653.600 | O intervalo entre blocos caiu de 150 para **75 segundos**. |
| **Heartwood** | 16 de julho de 2020 | 903.000 | A recompensa de quem minera passou a poder ir direto para o lado blindado. |
| **Canopy** | 18 de novembro de 2020 | 1.046.400 | Criou o **fundo de desenvolvimento** de 20% e fechou a Sprout para valores novos. Coincidiu com a primeira divisão da recompensa (*halving*). |
| **NU5** | 31 de maio de 2022 | 1.687.104 | Nova pool, a **Orchard**, com o Halo 2, que dispensa a cerimônia inicial, e o **endereço unificado**. |
| **NU6** | 23 de novembro de 2024 | 2.726.400 | Novo arranjo do fundo: 8% para a Zcash Community Grants e 12% guardados em um **cofre**. Coincidiu com a segunda divisão da recompensa. |
| **NU6.1** | 24 de novembro de 2025 | 3.146.400 | Os 12% passaram a ir para o fundo controlado por *coinholders*. |
| **Correção de emergência** | Início de junho de 2026 | 3.363.426 | A Orchard foi **pausada** depois que uma auditoria encontrou uma falha no circuito de provas. |
| **NU6.2** | 3 de junho de 2026 | 3.364.600 | O circuito da Orchard foi corrigido, e ela voltou a funcionar. |
| **NU6.3** | 28 de julho de 2026 | 3.428.143 | Nova pool, a **Ironwood**. A Orchard passou a aceitar apenas saídas. |
| **NU7** | 6 de novembro de 2026 | 3.543.405 | Blocos a cada **25 segundos**, limites de operações blindadas por bloco e o **Mecanismo de Sustentabilidade da Rede (NSM)**, que recebe 60% das taxas. O formato antigo de transação (versão 4) deixou de valer. |
| **NU8** | 17 de dezembro de 2026 | 3.685.000 | Endereços transparentes **pós-quânticos**, um formato novo de transação (versão 7) e os 8% da ZCG enviados para um novo cofre. A **Sapling** passou a permitir **apenas saídas**: nada mais pode entrar nela. |

Algumas dessas mudanças são explicadas em detalhe em outras páginas:

- as pools e a catraca, em [Pools: onde o dinheiro fica](../trilha-5/12-pools.md);
- a falha da Orchard e a criação da Ironwood, em [Como a privacidade funciona](../trilha-2/06-como-funciona.md);
- o fundo de desenvolvimento, em [Quem cuida da Zcash](../trilha-4/11-quem-cuida-da-zcash.md);
- os blocos mais rápidos e a NU8, em [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md).

## Meu saldo está em uma pool antiga: o que fazer?

As atualizações mudaram as regras de algumas pools. Para quem guarda ZEC há anos, a pergunta prática é: **onde está o meu saldo, e preciso fazer alguma coisa?**

| Onde está o saldo | Situação em dezembro de 2026 | O que fazer |
|---|---|---|
| **Ironwood** | Ativa. É a pool atual. | Nada. |
| **Orchard** | O saldo **só pode sair**, desde a NU6.3. | Mover para a Ironwood. Muitas carteiras atualizadas oferecem essa migração com poucos toques. |
| **Sapling** | Desde a NU8, **só permite saídas**: nada mais pode entrar nela. | O saldo continua podendo ser gasto ou movido. Vale movê-lo para a Ironwood quando for conveniente. |
| **Transparente** (endereço que começa com *t*) | Ativo, mas o saldo fica à vista na blockchain. | Para ter privacidade, **blindar** o saldo, passando-o para a Ironwood. |
| **Sprout** | Desde a NU7, os valores que ainda estavam nela **não podem mais ser gastos**, porque ela dependia do formato antigo de transação. | Veja o aviso abaixo. |

Três cuidados valem para qualquer caso:

- **Atualize a carteira antes de tudo.** Uma carteira desatualizada pode não reconhecer as regras novas.
- **A passagem entre pools mostra a quantia.** Ao sair de uma pool e entrar em outra, o valor fica visível na blockchain, como explica a página [Pools: onde o dinheiro fica](../trilha-5/12-pools.md).
    - **Algumas carteiras têm uma proteção extra para essa etapa.** A quantia continua visível, mas elas escondem o seu **endereço de internet (IP)**, para que ninguém consiga ligar aquele valor a você. A **Zodl** usa a rede **Tor** nessa camada de proteção da migração, e a **Zingo** usa a **Nym Mixnet**. A **Noir** também protege a saída da Orchard, com o **ZeroIndexer**. A comparação completa está em [Carteira, passo a passo](../trilha-3/07-carteira.md#troca-de-moedas-e-protecao-do-ip).
- **Ninguém precisa da sua frase-semente (*seed phrase*) para migrar.** A migração é feita dentro da sua própria carteira. Quem pedir a frase, oferecer ajuda por mensagem privada ou prometer "recuperar" saldo é golpista. Veja a página [Segurança e golpes](../trilha-3/09-seguranca.md).

!!! warning "Saldo na Sprout"
    A Sprout deixou de aceitar valores novos em 2020, com a Canopy, mas o saldo que estava nela podia sair até a NU7, em novembro de 2026. Se você acha que ainda tem ZEC na Sprout, procure as fontes oficiais e a comunidade no Fórum, e **desconfie de qualquer serviço que prometa recuperar esse saldo**.

Para ver as atualizações junto com os outros marcos da história da Zcash, como a criação da Zcash Foundation e as votações da comunidade, consulte a [Linha do tempo da Zcash](../referencia/linha-do-tempo.md).

## Como ficar sabendo da próxima atualização

As atualizações são anunciadas com semanas ou meses de antecedência, no Fórum, nos blogs das organizações e nos canais das carteiras. A página [Onde acompanhar a Zcash](../trilha-4/14-onde-acompanhar.md) mostra onde olhar e como ler um anúncio.

O que pode vir depois da NU8, como blocos ainda mais rápidos e a proteção pós-quântica do lado blindado, está na página [Tecnologia explicada](../trilha-6/18-tecnologia-explicada.md).

---

## Fontes

!!! info "Por que as fontes estão em inglês?"
    Boa parte da informação sobre a Zcash só existe em inglês, e este guia nasceu para mudar isso. O que você precisa saber está explicado em português nesta página. Os links abaixo servem para quem quiser conferir a origem.

- [ZIP 200: mecanismo das atualizações de rede (site das ZIPs, em inglês)](https://zips.z.cash/zip-0200): como uma atualização é ativada em um bloco combinado.
- [ZIP 201: Overwinter (site das ZIPs, em inglês)](https://zips.z.cash/zip-0201): bloco de ativação da Overwinter.
- [ZIP 205: implantação da Sapling (site das ZIPs, em inglês)](https://zips.z.cash/zip-0205): bloco de ativação da Sapling.
- [ZIP 206: implantação da Blossom (site das ZIPs, em inglês)](https://zips.z.cash/zip-0206): bloco de ativação e blocos de 75 segundos.
- [ZIP 250: implantação da Heartwood (site das ZIPs, em inglês)](https://zips.z.cash/zip-0250): bloco de ativação e recompensa de mineração blindada.
- [ZIP 251: implantação da Canopy (site das ZIPs, em inglês)](https://zips.z.cash/zip-0251): bloco de ativação, fundo de desenvolvimento e fechamento da Sprout.
- [ZIP 252: implantação da NU5 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0252): bloco de ativação, Orchard e endereços unificados.
- [ZIP 253: implantação da NU6 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0253): bloco de ativação e novo arranjo do fundo.
- [ZIP 255: implantação da NU6.1 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0255): bloco de ativação e fundo controlado por coinholders.
- [ZIP 257: correção de emergência da Orchard e NU6.2 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0257): a falha encontrada em 29 de maio de 2026, a pausa da Orchard e a correção.
- [ZIP 258: implantação da NU6.3 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0258): bloco de ativação, Ironwood e regras da Orchard.
- [ZIP 259: implantação da NU7 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0259): bloco de ativação, blocos de 25 segundos, NSM e fim das transações de versão 4, que tornou a Sprout impossível de gastar.
- [ZIP 280: implantação da NU8 (site das ZIPs, em inglês)](https://zips.z.cash/zip-0280): bloco de ativação e mudanças da NU8.
- [Explorador de blocos da Zcash (Blockchair, em inglês)](https://blockchair.com/zcash): data e hora de cada bloco de ativação.
