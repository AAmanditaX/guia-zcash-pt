import sys, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "docs", "assets", "diagramas")
PREVIEW = os.environ.get("PREVIEW_DIR")  # opcional: pasta para prévias com cores fixas
FG="var(--md-default-fg-color)"; FG2="var(--md-default-fg-color--light)"; LINE="var(--md-default-fg-color--lighter)"
BG="var(--md-default-bg-color)"; PRI="var(--md-primary-fg-color)"; PRIT="var(--md-primary-bg-color)"
SOFT="var(--md-code-bg-color)"
def esc(t): return t.replace("&","&amp;")
def text(x,y,t,size=13,weight=400,fill=FG,anchor="middle"):
    return f'<text x="{x}" y="{y}" text-anchor="{anchor}" style="font-size:{size}px;font-weight:{weight};fill:{fill};font-family:inherit">{esc(t)}</text>'
def rect(x,y,w,h,fill=BG,stroke=LINE,r=10,dash=None,sw=1.5):
    d=f' stroke-dasharray="{dash}"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" style="fill:{fill};stroke:{stroke};stroke-width:{sw}"{d}/>'
def pill(cx,y,w,label,kind):
    x=cx-w/2
    if kind=="on": s=rect(x,y,w,24,PRI,PRI,12)+text(cx,y+16.5,label,12,600,PRIT)
    elif kind=="warn": s=rect(x,y,w,24,BG,PRI,12,"4 3",1.5)+text(cx,y+16.5,label,12,600,FG)
    else: s=rect(x,y,w,24,SOFT,LINE,12)+text(cx,y+16.5,label,12,600,FG2)
    return s
def svg(vb_w,vb_h,title,desc,body,uid="x"):
    return (f'<svg viewBox="0 0 {vb_w} {vb_h}" width="100%" role="img" aria-labelledby="{uid}-t {uid}-d" xmlns="http://www.w3.org/2000/svg" style="height:auto;display:block;margin:0 auto">\n'
            f'<title id="{uid}-t">{esc(title)}</title>\n<desc id="{uid}-d">{esc(desc)}</desc>\n'+"\n".join(body)+"\n</svg>\n")

# ---- A: pools
def pools():
    b=[]
    pools=[("Transparente","2016","Paredes de vidro","Ativa","on",True),
           ("Sprout","2016","Sala fechada","Fechada","off",False),
           ("Sapling","2018","Sala fechada","Só saída","warn",False),
           ("Orchard","2022","Sala fechada","Só saída","warn",False),
           ("Ironwood","2026","Sala fechada","Ativa","on",False)]
    w=138; gap=12; x0=10
    b.append(text(380,22,"As pools da Zcash em dezembro de 2026",15,700))
    for i,(n,y,sub,st,k,glass) in enumerate(pools):
        x=x0+i*(w+gap)
        b.append(rect(x,38,w,128,BG,PRI if not glass else FG2,12,"6 4" if glass else None,2))
        cx=x+w/2
        b.append(text(cx,66,n,16,700))
        b.append(text(cx,88,"desde "+y,12.5,400,FG2))
        b.append(text(cx,110,sub,12.5,400,FG2))
        b.append(pill(cx,126,92,st,k))
    # arrow Orchard -> Ironwood
    xo=x0+3*(w+gap)+w/2; xi=x0+4*(w+gap)+w/2
    b.append(f'<path d="M{xo} 168 C{xo} 212 {xi} 212 {xi} 172" style="fill:none;stroke:{PRI};stroke-width:2"/>')
    b.append(f'<path d="M{xi-6} 180 L{xi} 168 L{xi+6} 180 Z" style="fill:{PRI}"/>')
    b.append(text((xo+xi)/2,232,"migração pela carteira",12.5,600,FG))
    # catraca bar
    xs=x0+1*(w+gap); xe=x0+4*(w+gap)+w
    b.append(rect(xs,252,xe-xs,52,SOFT,LINE,10,None,1.5))
    b.append(text((xs+xe)/2,274,"Catraca (turnstile)",13.5,700))
    b.append(text((xs+xe)/2,293,"Cada pool blindada só paga o que já entrou nela.",12.5,400,FG2))
    b.append(text(x0+w/2,276,"Aqui o saldo",12.5,400,FG2))
    b.append(text(x0+w/2,293,"é visível a todos.",12.5,400,FG2))
    return svg(760,320,"Diagrama das pools da Zcash","Cinco compartimentos lado a lado: transparente (ativa), Sprout (fechada), Sapling (só saída), Orchard (só saída) e Ironwood (ativa). Uma seta mostra a migração da Orchard para a Ironwood. Uma faixa lembra a regra da catraca: cada pool blindada só paga o que já entrou nela.",b,"pools")

# ---- B: escada de chaves
def chaves():
    b=[]
    b.append(text(380,22,"Quanto cada chave deixa ver",15,700))
    rows=[("Chave de gasto","(vem da frase-semente)","Vê tudo e pode gastar",1.0,"Cofre","Gasta: sim","on"),
          ("Chave de visualização completa","","Vê o que entra e o que sai",0.66,"Janela","Gasta: não","off"),
          ("Chave de visualização de entrada","","Vê só o que entra",0.33,"Janela","Gasta: não","off")]
    y=44
    for (n,sub,vis,frac,tag,gasta,k) in rows:
        b.append(rect(10,y,740,76,BG,LINE,12,None,1.5))
        b.append(text(24,y+28,n,14.5,700,FG,"start"))
        if sub: b.append(text(24,y+48,sub,12,400,FG2,"start"))
        # visibility bar
        bx=330; bw=290
        b.append(rect(bx,y+20,bw,16,SOFT,LINE,8,None,1))
        b.append(rect(bx,y+20,max(16,bw*frac),16,PRI,PRI,8,None,1))
        b.append(text(bx,y+56,vis,12.5,400,FG2,"start"))
        b.append(pill(695,y+14,70,tag,"on" if tag=="Cofre" else "off"))
        b.append(text(695,y+58,gasta,12.5,600,FG))
        y+=92
    b.append(text(380,y+8,"Quanto mais abaixo, menos a pessoa que recebe a chave consegue enxergar.",12.5,400,FG2))
    return svg(760,y+24,"Escada das chaves de visualização","Três degraus: a chave de gasto vê tudo e gasta (cofre); a chave de visualização completa vê o que entra e o que sai, sem gastar (janela); a chave de visualização de entrada vê só o que entra, sem gastar (janela).",b,"chaves")

# ---- C: quem vê o quê
def visivel():
    b=[]
    b.append(text(380,22,"O que a blockchain deixa à vista em cada tipo de transação",15,700))
    cols=[(385,"Quem envia"),(540,"Valor"),(690,"Quem recebe")]
    for cx,l in cols: b.append(text(cx,56,l,13.5,700))
    rows=[("Transparente → transparente",(1,1,1)),
          ("Transparente → blindado (blindar)",(1,1,0)),
          ("Blindado → transparente (desblindar)",(0,1,1)),
          ("Blindado → blindado",(0,0,0))]
    y=68
    for lab,v in rows:
        b.append(rect(10,y,740,44,BG,LINE,10,None,1.2))
        b.append(text(22,y+27,lab,13,600,FG,"start"))
        for (cx,_),vis in zip(cols,v):
            if vis: b.append(pill(cx,y+10,104,"Visível","warn"))
            else: b.append(pill(cx,y+10,104,"Protegido","on"))
        y+=54
    b.append(text(380,y+14,"Em todos os casos, a taxa aparece e o fato de a transação ter ocorrido fica registrado.",12.5,400,FG2))
    return svg(760,y+34,"O que fica visível em cada tipo de transação","Quatro linhas. Transparente para transparente: remetente, valor e destinatário visíveis. Transparente para blindado: remetente e valor visíveis, destinatário protegido. Blindado para transparente: remetente protegido, valor e destinatário visíveis. Blindado para blindado: tudo protegido.",b,"visivel")

# ---- D: caminho de uma decisao
def decisao():
    b=[]
    b.append(text(380,22,"Do debate à rede: o caminho de uma mudança",15,700))
    etapas=[("1","Proposta","ZIP em rascunho, publicada para todos lerem"),
            ("2","Debate","Fórum e GitHub: perguntas, críticas e revisões"),
            ("3","Sinais","Votações consultivas: painéis e coinholders"),
            ("4","Software","Equipes implementam e publicam as versões"),
            ("5","Ativação","Atualização de rede (NU) em data combinada")]
    w=138; gap=12; x0=10
    for i,(n,t,sub) in enumerate(etapas):
        x=x0+i*(w+gap); cx=x+w/2
        b.append(rect(x,44,w,150,BG,PRI,12,None,2))
        b.append(f'<circle cx="{cx}" cy="72" r="14" style="fill:{PRI}"/>')
        b.append(text(cx,77,n,14,700,PRIT))
        b.append(text(cx,110,t,15.5,700))
        # wrap subtitle in 3 lines
        words=sub.split(); lines=[]; cur=""
        for wd in words:
            if len(cur+" "+wd)>19 and cur: lines.append(cur); cur=wd
            else: cur=(cur+" "+wd).strip()
        lines.append(cur)
        for k,l in enumerate(lines[:4]): b.append(text(cx,134+k*16,l,12,400,FG2))
        if i<4:
            ax=x+w+1
            b.append(f'<path d="M{ax} 119 L{ax+10} 119" style="stroke:{PRI};stroke-width:2"/>')
            b.append(f'<path d="M{ax+6} 113 L{ax+12} 119 L{ax+6} 125 Z" style="fill:{PRI}"/>')
    b.append(rect(10,214,740,58,SOFT,LINE,10,None,1.5))
    b.append(text(380,238,"Não existe voto que altere a rede sozinho.",13.5,700))
    b.append(text(380,258,"As votações informam a decisão. Para valer, a mudança precisa de uma ZIP e de uma atualização de rede.",12.5,400,FG2))
    return svg(760,286,"O caminho de uma mudança na Zcash","Cinco etapas em sequência: proposta (ZIP), debate no fórum e no GitHub, sinais por votações consultivas, implementação do software e ativação em uma atualização de rede. Uma faixa lembra que as votações informam a decisão, mas a mudança só vale com uma ZIP e uma atualização de rede.",b,"decisao")

# ---- E: caminho de uma transacao
def caminho():
    b=[]
    b.append(text(380,22,"O caminho de um envio blindado",15,700))
    etapas=[("1","Carteira","Monta o envio e a prova no seu aparelho"),
            ("2","Servidor","lightwalletd ou Zaino repassa ao nó"),
            ("3","Nó","O Zebra confere e põe na fila (mempool)"),
            ("4","Rede","Outros nós recebem e conferem também"),
            ("5","Bloco","Quem minera inclui o envio, a cada 25 s em média"),
            ("6","Quem recebe","A carteira reconhece o pagamento com a chave")]
    w=112; gap=13; x0=10
    for i,(n,t,sub) in enumerate(etapas):
        x=x0+i*(w+gap); cx=x+w/2
        b.append(rect(x,44,w,158,BG,PRI,12,None,2))
        b.append(f'<circle cx="{cx}" cy="72" r="14" style="fill:{PRI}"/>')
        b.append(text(cx,77,n,14,700,PRIT))
        b.append(text(cx,110,t,14.5,700))
        words=sub.split(); lines=[]; cur=""
        for wd in words:
            if len(cur+" "+wd)>15 and cur: lines.append(cur); cur=wd
            else: cur=(cur+" "+wd).strip()
        lines.append(cur)
        for k,l in enumerate(lines[:4]): b.append(text(cx,134+k*16,l,12,400,FG2))
        if i<5:
            ax=x+w+1
            b.append(f'<path d="M{ax} 123 L{ax+7} 123" style="stroke:{PRI};stroke-width:2"/>')
            b.append(f'<path d="M{ax+5} 118 L{ax+11} 123 L{ax+5} 128 Z" style="fill:{PRI}"/>')
    b.append(rect(10,222,740,58,SOFT,LINE,10,None,1.5))
    b.append(text(380,246,"Em todo o caminho, o valor e os endereços seguem lacrados.",13.5,700))
    b.append(text(380,266,"O servidor de dados, porém, pode ver de onde a conexão veio: o seu endereço IP.",12.5,400,FG2))
    return svg(760,294,"O caminho de um envio blindado na Zcash","Seis etapas em sequência: a carteira monta o envio e a prova no aparelho; um servidor de dados (lightwalletd ou Zaino) repassa ao nó; o nó Zebra confere e coloca na fila; outros nós da rede recebem e conferem; quem minera inclui o envio em um bloco, a cada 25 segundos em média; a carteira de quem recebe reconhece o pagamento com a chave. Uma faixa lembra que o valor e os endereços seguem lacrados, mas o servidor de dados pode ver o endereço IP de quem envia.",b,"caminho")

files={"pools.svg":pools(),"escada-chaves.svg":chaves(),"quem-ve-o-que.svg":visivel(),"caminho-decisao.svg":decisao(),"caminho-transacao.svg":caminho()}
for n,s in files.items():
    assert "\n\n" not in s
    open(os.path.join(OUT,n),"w").write(s)
    # preview with concrete colours
    p=(s.replace("var(--md-default-fg-color--lighter)","#c9ccd6").replace("var(--md-default-fg-color--light)","#5b5f6e")
        .replace("var(--md-default-fg-color)","#1d1f27").replace("var(--md-default-bg-color)","#ffffff")
        .replace("var(--md-primary-fg-color)","#3f51b5").replace("var(--md-primary-bg-color)","#ffffff")
        .replace("var(--md-code-bg-color)","#f1f2f6").replace('width="100%"','width="760"'))
    if PREVIEW: open(os.path.join(PREVIEW,"prev_"+n),"w").write(p)
print("ok")
