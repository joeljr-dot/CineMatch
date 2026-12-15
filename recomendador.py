"""Regras transparentes, sem treinamento de modelo nem chamadas de rede."""

import random

from catalogo import Catalogo
from models import Filme, Usuario


class Recomendador:
    """Classifica os filmes elegíveis, explica os pontos e sorteia uma opção."""

    PESOS = {"generos": 40, "humor": 20, "duracao": 15,
             "decada": 10, "nota": 10, "idioma": 5}

    def __init__(self, catalogo: Catalogo):
        self._catalogo = catalogo

    def calcular(self, filme: Filme, usuario: Usuario) -> float:
        """Normaliza pelos pesos escolhidos. Só arredondamos na apresentação."""
        ativos = [campo for campo in usuario.ativos() if campo in self.PESOS]
        possiveis = sum(self.PESOS[campo] for campo in ativos)
        if not possiveis:
            # Sem perfil pontuável, todos empatam e a tela omite a porcentagem.
            return 0.0
        ganhos = sum(self.PESOS[campo] for campo in ativos
                     if usuario.atende(filme, campo))
        return 100 * ganhos / possiveis

    def recomendar(self, usuario: Usuario, limite: int = 5) -> list[Filme]:
        """Primeiro filtra. Depois ordena por pontos, faixa, nota e título."""
        candidatos = self._catalogo.filtrar(usuario)

        def chave(filme: Filme):
            # Como sorted é crescente, o sinal negativo coloca o maior valor antes.
            preferido = filme.faixa_popularidade == usuario.popularidade
            return (-self.calcular(filme, usuario), not preferido,
                    -filme.nota, filme.titulo.casefold(), filme.id)

        return sorted(candidatos, key=chave)[:max(0, limite)]

    def surpreender(self, usuario: Usuario) -> Filme | None:
        """Sorteia entre os cinco melhores com pontos. Sem perfil, amplia a busca."""
        if set(usuario.ativos()).intersection(self.PESOS):
            opcoes = [f for f in self.recomendar(usuario) if self.calcular(f, usuario) > 0]
        else:
            opcoes = self._catalogo.filtrar(usuario)
        if usuario.popularidade:
            preferidos = [f for f in opcoes if usuario.atende(f, "popularidade")]
            if preferidos:
                opcoes = preferidos
        return random.choice(opcoes) if opcoes else None

    def explicar(self, filme: Filme, usuario: Usuario) -> str:
        """Produz uma justificativa com os próprios dados do filme."""
        ativos = usuario.ativos()
        votos = f"{filme.popularidade:,}".replace(",", ".")
        if not ativos:
            return f"Escolha livre. Este título recebeu {votos} votos no TMDB."

        coincidencias = {
            "generos": " e ".join(g for g in filme.generos if g in usuario.generos),
            "humor": f"Para {str(usuario.humor).lower()}",
            "duracao": f"{filme.duracao} min",
            "decada": f"Anos {filme.decada}",
            "nota": f"Nota {filme.nota:.2f}".replace(".", ","),
            "idioma": f"Em {filme.idioma.lower()}",
            "popularidade": f"{votos} votos",
        }
        diferencas = {
            "generos": "Outro gênero", "humor": "Outro clima",
            "duracao": "Acima do tempo", "decada": "Outra década",
            "nota": "Abaixo da nota", "idioma": "Outro idioma",
            "popularidade": "Outra faixa de popularidade",
        }
        motivos = []
        for campo in ativos:
            if usuario.atende(filme, campo):
                motivos.append(coincidencias[campo])
            else:
                motivos.append(diferencas[campo])
        return " · ".join(motivos)
