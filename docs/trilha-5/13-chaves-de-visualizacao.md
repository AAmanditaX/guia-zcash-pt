---
tipo: estável
---

# Chaves de visualização

!!! question "A pergunta desta página"
    Como mostrar minhas transações a alguém sem entregar o controle do meu dinheiro?

*Tempo de leitura: 7 minutos · Última revisão: dezembro de 2026*

## Para que serve

Privacidade não é sinônimo de segredo absoluto. Às vezes, você **quer** mostrar suas transações: para a pessoa que cuida da sua contabilidade, para alguém que precisa confirmar um pagamento que você recebeu, ou para um parceiro de confiança.

Para isso existe a **chave de visualização** (em inglês, *viewing key*). Ela dá a quem a recebe o direito de **ver** informações de uma conta blindada, **sem poder gastar nada**. É o que chamamos de **divulgação seletiva**: você decide quem vê o quê.

## A imagem: janela, e não cofre

Pense na sua carteira como uma casa:

- a **frase-semente** (*seed phrase*), assim como a chave de gasto que vem dela, é a chave do **cofre**: quem a tem movimenta o dinheiro;
- a **chave de visualização** é a chave de uma **janela**: quem a tem pode olhar para dentro, mas não pode mexer em nada.

## Os dois tipos

Na Zcash atual, há dois tipos principais, e eles formam uma escada: cada degrau mostra menos do que o de cima.

<figure style="margin:1.5em 0;width:100%">
--8<-- "escada-chaves.svg"
<figcaption style="text-align:center;font-size:.8rem;margin-top:.5em">Figura: a escada das chaves. Cada degrau mostra menos do que o de cima.</figcaption>
</figure>

| Chave | O que quem a recebe vê | Pode gastar? |
|---|---|---|
| **Chave de gasto** (a frase-semente, *seed phrase*) | Tudo, e pode movimentar | **Sim** |
| **Chave de visualização completa** | O que **entra** e o que **sai** da conta | Não |
| **Chave de visualização de entrada** | Só o que **entra** (inclusive os memorandos) | Não |

A chave de entrada não enxerga os gastos. Por isso, o saldo calculado com ela é o **total recebido**, e não o que ainda sobra na conta.

## Uma chave só para a conta inteira

Como vimos na página [Endereços transparentes e blindados](../trilha-2/05-enderecos.md), o endereço unificado reúne vários tipos de receptor. A mesma ideia vale para as chaves de visualização: existe a **chave de visualização completa unificada** e a **chave de visualização de entrada unificada**, que juntam, em uma só, as chaves de cada pool da conta, como vimos na página [Pools: onde o dinheiro fica](12-pools.md). Dá para reconhecê-las pelo começo: *uview* é a completa, e *uivk* é a de entrada. Quem define isso é a **ZIP 316**. Em dezembro de 2026, uma nova revisão dela está em rascunho e prevê trocar esses começos por *uvf* (completa) e *uvi* (de entrada). Enquanto a revisão não é aprovada, valem os atuais.

## Os cuidados que fazem diferença

Quem decide compartilhar uma chave de visualização precisa saber de quatro pontos:

1. **Ela vale para a conta inteira.** Mesmo que você a exporte a partir de um único endereço, ela cobre **todas as pools** daquela conta. Ou seja, mostra mais do que o endereço que você tinha em mente.
2. **Ela mostra o passado e o futuro.** Quem a recebe vê o histórico e também as novas transações da conta, enquanto ela for usada.
3. **Ela não pode ser recolhida.** Depois de entregue, não há como cancelá-la. O jeito de "tirá-la de circulação" é mover o dinheiro para uma conta diferente, à qual a outra pessoa não tenha acesso.
4. **Ela continua válida depois de mudanças de pool.** Uma chave emitida antes da Ironwood segue funcionando depois da migração, e quem a tem vê o saldo se movendo entre as pools.

Por isso, compartilhe chaves de visualização **só com quem você confia** e **só pelo tempo necessário**.

!!! warning "Uma chave de visualização não é segredo menor"
    Ela não gasta, mas expõe o seu histórico financeiro. Trate-a como um dado sensível: não a publique, não a envie por canais abertos e não a entregue a quem pede sem explicar por quê.

## Como conseguir uma

Isso depende da carteira. Nem todas permitem **exportar** uma chave de visualização, e nem todas permitem **importá-la** para acompanhar uma conta sem poder gastar (a chamada conta "somente visualização"). Alguns exemplos:

- **Zodl:** a versão 3.15.0, para iOS e Android, passou a permitir **exportar** a chave de visualização pelas Configurações avançadas, em texto ou em código QR.
- **Zkool:** a documentação do projeto diz que ela aceita chaves de visualização completas unificadas, ou seja, permite **importar** uma conta para acompanhá-la.

Confira sempre no site oficial da sua carteira, porque a lista muda.

### Um exemplo: a tela da Zodl

Na Zodl, toque nos três pontinhos da tela inicial, depois em ***Advanced Settings*** (configurações avançadas) e em ***Export Viewing Key*** (exportar chave de visualização). A carteira pergunta qual dos dois tipos você quer:

![Tela Export Viewing Key da Zodl, com as opções Incoming Viewing Key e Full Viewing Key](../assets/telas/zodl-chave-de-visualizacao.webp){ width="300" loading=lazy }

| Na tela | O que é | O que mostra |
|---|---|---|
| ***Incoming Viewing Key*** | Chave de visualização **de entrada** | Só o que foi recebido, com valores e memorandos |
| ***Full Viewing Key*** | Chave de visualização **completa** | Toda a atividade da conta |

No alto, a própria tela avisa: quem recebe a chave vê a atividade da conta, então compartilhe só com pessoas de confiança. Depois de escolher, toque em ***Continue*** (continuar).

Nenhuma das duas permite gastar. A diferença está no uso, como explica a própria Zodl:

- **A chave de entrada** é útil para a contabilidade e para conferir pagamentos. Uma loja, por exemplo, pode usá-la para saber se o cliente pagou.
- **A chave completa** serve para auditorias e exigências legais, quando é preciso mostrar toda a atividade da conta. Serve também para acompanhar a conta em uma carteira de somente visualização.

**Na dúvida, prefira a chave de entrada**, que mostra menos.

!!! warning "Não tire print da chave"
    A captura acima mostra só a escolha do tipo, e isso é proposital. A chave e o QR code dela dão acesso ao histórico da conta, e **não há como cancelá-los** depois.

A captura é da versão 3.24.0 para iPhone, de dezembro de 2026. As outras telas da Zodl estão na página [A carteira em imagens](../referencia/carteira-em-imagens.md).

### O caminho antigo

O caminho antigo, pelos comandos do zcashd, deixou de funcionar com o fim do suporte a ele, em julho de 2026.

## Resumindo

- Chave de visualização **mostra**, não gasta.
- Existem a **de entrada** (só o que entra) e a **completa** (entra e sai).
- Ela cobre **a conta inteira**, vale para **passado e futuro** e **não pode ser cancelada**.
- Compartilhe com cuidado, como qualquer dado financeiro.


## Fontes

- [ZIP 316: Unified Addresses and Unified Viewing Keys (zips.z.cash, em inglês)](https://zips.z.cash/zip-0316): definição das chaves de visualização unificadas completa e de entrada, as pools que elas cobrem e a situação das revisões.
- [Zkool Documentation (hhanh00.github.io, em inglês)](https://hhanh00.github.io/zkool2/recipe/restore): suporte a chaves de visualização completas unificadas.
- [Selective Disclosure in Zcash Explained (zec.eco, em inglês)](https://zec.eco/learn/selective-disclosure/): chaves de visualização como credencial de leitura que não gasta, e diferença de escopo entre elas.
- [Anúncio da versão 3.15.0 da Zodl (suporte da Zodl no X, em inglês)](https://x.com/zodl_support/status/2104594394468786454): exportação da chave de visualização nas Configurações avançadas, com código QR e texto.
- Captura de tela da Zodl 3.24.0, feita por Amanda Camargo em dezembro de 2026: os dois tipos de chave e a explicação de cada um.
- [Is anyone actually using viewing keys for business accounting? (Fórum da Comunidade Zcash, em inglês)](https://forum.zcashcommunity.com/t/is-anyone-actually-using-viewing-keys-for-business-accounting/56300): discussão sobre os dois tipos de chave no uso para contabilidade.
