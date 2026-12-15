"""Interface do CineMatch. Execute com python -m streamlit run app.py."""

import base64
import re
from html import escape
from pathlib import Path

import streamlit as st

from catalogo import Catalogo
from models import FAIXAS, LIMIAR_VOTOS, ROTULOS, Filme, Usuario
from recomendador import Recomendador

PASTA = Path(__file__).parent / "assets"
st.set_page_config(page_title="CineMatch", page_icon="🎬", layout="wide")


def carregar_tela(catalogo: Catalogo):
    """O fundo local também é a capa alternativa quando a rede falha."""
    foto = base64.b64encode((PASTA / "sala.jpg").read_bytes()).decode("ascii")
    estilos = (PASTA / "estilo.css").read_text(encoding="utf-8")
    st.html("<style>" + estilos.replace("FOTO_LOCAL", foto) + "</style>")
    idiomas = {filme.idioma for filme in catalogo.filmes}
    st.html(f"""
    <header class="capa">
      <div class="marca"><i></i>Cine<span>Match</span></div>
      <h1>O que vamos assistir?</h1>
      <p>Escolha suas preferências e veja os cinco filmes que mais combinam com você.</p>
      <div class="acervo">{len(catalogo.filmes)} filmes &nbsp; / &nbsp; {len(idiomas)} idiomas</div>
    </header>""")


def limpar():
    """Limpa apenas as escolhas desta tela, inclusive as caixas de exigências."""
    for campo in ROTULOS:
        st.session_state.pop(campo, None)
        st.session_state.pop("exigir_" + campo, None)
    st.session_state.pop("perfil", None)
    st.session_state.pop("sorteio", None)
    st.session_state.pop("escolhido", None)


def ler_preferencias(catalogo: Catalogo) -> Usuario:
    """Monta um objeto com as escolhas atuais e só permite exigir campos ativos."""
    filmes = catalogo.filmes
    generos = sorted({g for f in filmes for g in f.generos})
    idiomas = sorted({f.idioma for f in filmes})
    decadas = sorted({f.decada for f in filmes}, reverse=True)
    humores = sorted({h for f in filmes for h in f.estado_de_espirito})

    with st.container(key="filtros"):
        humor = st.pills("Hoje quero…", humores, key="humor")
        linha = st.columns([1.5, 1, 1, 1, 1.05, 1.2])
        favoritos = linha[0].multiselect(
            "Gêneros favoritos", generos, placeholder="Qualquer gênero", key="generos"
        )
        duracao = linha[1].number_input(
            "Duração máx. (min)", min_value=1, value=None, step=1,
            placeholder="Sem limite", key="duracao"
        )
        decada = linha[2].selectbox(
            "Década", decadas, index=None, format_func=lambda ano: f"Anos {ano}",
            placeholder="Todas", key="decada"
        )
        nota = linha[3].number_input(
            "Nota mínima", min_value=0.0, max_value=10.0, step=0.5,
            value=None, placeholder="Qualquer", key="nota"
        )
        idioma = linha[4].selectbox(
            "Idioma original", idiomas, index=None, placeholder="Todos", key="idioma"
        )
        popularidade = linha[5].selectbox(
            "Popularidade", FAIXAS, index=None, placeholder="Tanto faz", key="popularidade",
            help=f"Populares têm pelo menos {LIMIAR_VOTOS} votos no TMDB. Desempata a lista."
        )
        escolhas = dict(generos=tuple(favoritos), humor=humor, duracao=duracao,
                        decada=decada, nota=nota, idioma=idioma, popularidade=popularidade)
        ativos = Usuario(**escolhas).ativos()
        exigir = []
        acoes = st.columns([1.4, 1.2, 1.25, 0.7])
        with acoes[2].popover("Obrigatórios", icon=":material/tune:", width="stretch"):
            st.caption("Marque o que todo filme precisa atender. Os demais campos só influenciam a ordem.")
            if not ativos:
                st.info("Escolha uma preferência para poder exigi-la.")
            for campo in ativos:
                if st.checkbox(ROTULOS[campo], key="exigir_" + campo):
                    exigir.append(campo)
        perfil = Usuario(**escolhas, obrigatorios=tuple(exigir))
        gerar = acoes[0].button("Recomendar filmes", type="primary", icon=":material/play_arrow:",
                                width="stretch")
        sortear = acoes[1].button("Surpreenda-me", icon=":material/shuffle:", width="stretch")
        acoes[3].button("Limpar", on_click=limpar, width="stretch")
        if exigir:
            st.caption("Filtros obrigatórios · " + " · ".join(ROTULOS[c] for c in exigir))
        if gerar or sortear:
            st.session_state.perfil = perfil
            st.session_state.sorteio = sortear
            if sortear:
                # Reruns causados por outro widget não devem refazer o sorteio.
                st.session_state.escolhido = Recomendador(catalogo).surpreender(perfil)
    return perfil


def cartao(filme: Filme, usuario: Usuario, motor: Recomendador, posicao: int) -> str:
    """Gera o HTML de uma ficha. Dados do CSV são tratados como texto."""
    url = filme.imagem_url
    # Evita injetar CSS a partir de um endereço desconhecido no CSV.
    valida = re.fullmatch(r"https://image\.tmdb\.org/t/p/(w\d+|original)/[\w.-]+", url)
    imagem = f"background-image:url('{url}')" if valida else ""
    nota = f"{filme.nota:.2f}".replace(".", ",")
    pontos = motor.calcular(filme, usuario)
    barra = ""
    if set(usuario.ativos()).intersection(motor.PESOS):
        valor = f"{pontos:.2f}".rstrip("0").rstrip(".").replace(".", ",")
        barra = f"""<div class="pontos">{valor}% de compatibilidade</div>
                     <div class="trilho"><div style="width:{pontos}%"></div></div>"""
    titulo = escape(filme.titulo)
    return f"""
    <article class="filme">
      <div class="poster">
        <div class="alternativa">CineMatch</div>
        <div class="foto" role="img" aria-label="Capa de {titulo}" style="{imagem}"></div>
        <b class="posicao">{posicao:02d}</b><b class="nota">★ {nota}</b>
      </div>
      <div class="ficha">
        {barra}
        <h3>{titulo}</h3>
        <div class="metadados">{filme.ano} · {filme.duracao} min · {escape(filme.idioma)}</div>
        <div class="generos">{escape(" · ".join(filme.generos))}</div>
        <p>{escape(filme.sinopse)}</p>
        <div class="motivo"><b>Por que este filme?</b> {escape(motor.explicar(filme, usuario))}</div>
      </div>
    </article>"""


def mostrar_resultados(catalogo: Catalogo, perfil: Usuario):
    """Nunca exibe uma recomendação calculada com preferências desatualizadas."""
    motor = Recomendador(catalogo)
    if perfil != st.session_state.get("perfil", Usuario()):
        st.info("Preferências alteradas. Clique em Recomendar filmes ou Surpreenda-me.")
        return

    sorteio = st.session_state.get("sorteio", False)
    if sorteio:
        escolhido = st.session_state.escolhido
        lista = [escolhido] if escolhido else []
        titulo = "Sua surpresa"
    else:
        lista = motor.recomendar(perfil)
        titulo = "Sua seleção" if perfil.ativos() else "Mais bem avaliados"

    if not lista:
        if not catalogo.filtrar(perfil):
            st.warning("Nenhum filme atende a todos os filtros. Desmarque uma exigência em Obrigatórios.")
        else:
            st.warning("Nenhum filme pontuou para o sorteio. Experimente outras preferências.")
        return

    conteudo = "".join(cartao(f, perfil, motor, i) for i, f in enumerate(lista, 1))
    modo = "unico" if sorteio else ""
    resumo = "Sorteio" if sorteio else f"{len(lista)} de {len(catalogo.filtrar(perfil))} disponíveis"
    st.html(f"""<div class="cabecalho"><h2>{titulo}</h2><span>{resumo}</span></div>
                <section class="grade {modo}">{conteudo}</section>""")


def principal():
    """Conecta os objetos do domínio aos componentes do Streamlit."""
    try:
        catalogo = Catalogo.carregar()
        carregar_tela(catalogo)
    except (OSError, ValueError) as erro:
        st.error(f"Não foi possível abrir o projeto. Verifique filmes.csv e assets. {erro}")
        return
    if not catalogo.filmes:
        st.warning("O catálogo está vazio. Inclua filmes no arquivo filmes.csv.")
        return

    perfil = ler_preferencias(catalogo)
    mostrar_resultados(catalogo, perfil)
    with st.expander("Como o CineMatch escolhe os filmes?"):
        st.write("Primeiro aplicamos os filtros obrigatórios. Depois, cada preferência atendida "
                 "rende o peso inteiro. Um gênero em comum já basta.")
        st.write(" · ".join(f"{ROTULOS[c]} {p}%" for c, p in Recomendador.PESOS.items()))
        st.write("Dividimos os pontos ganhos pelos possíveis só nos campos preenchidos. "
                 "A popularidade desempata antes da nota. Sem campos com peso, omitimos o percentual. "
                 "A estrela mostra a nota do TMDB, arredondada para duas casas.")
        st.write("Surpreenda-me sorteia entre os cinco primeiros com pontos. Sem critérios com peso, "
                 "usa todo o catálogo elegível. O sorteio prioriza a faixa de popularidade escolhida.")
        st.caption("Metadados e pôsteres do TMDB via TMDB Movies Dataset. "
                   "Os estados de espírito são sugestões editoriais. O TMDB não patrocina o projeto.")


if __name__ == "__main__":
    principal()
