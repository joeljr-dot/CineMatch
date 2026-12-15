"""Leitura e consulta da base local."""

from pathlib import Path
from unicodedata import normalize

import pandas as pd

from models import Filme, Usuario

ARQUIVO = Path(__file__).with_name("filmes.csv")
COLUNAS = {
    "id", "titulo", "ano", "generos", "duracao", "nota", "idioma",
    "sinopse", "estado_de_espirito", "popularidade", "imagem_url",
}


def separar(texto: str) -> tuple[str, ...]:
    """Converte uma célula como 'Drama|Romance' em dois valores."""
    return tuple(item.strip() for item in texto.split("|") if item.strip())


def normalizar(texto: str) -> str:
    """Permite encontrar 'Amélie' mesmo digitando 'amelie'."""
    return normalize("NFD", texto.casefold()).encode("ascii", "ignore").decode()


class Catalogo:
    """Mantém a coleção de filmes protegida contra alterações acidentais."""

    def __init__(self, filmes):
        self._filmes = tuple(filmes)
        if len({filme.id for filme in self._filmes}) != len(self._filmes):
            raise ValueError("O CSV tem identificadores repetidos.")

    @property
    def filmes(self) -> tuple[Filme, ...]:
        return self._filmes

    @classmethod
    def carregar(cls, caminho: Path = ARQUIVO) -> "Catalogo":
        """Lê as colunas por nome e indica a linha se a conversão falhar."""
        tabela = pd.read_csv(caminho, dtype=str, keep_default_na=False, encoding="utf-8-sig")
        faltam = COLUNAS.difference(tabela.columns)
        if faltam:
            raise ValueError("Colunas ausentes: " + ", ".join(sorted(faltam)))
        filmes = []
        for numero, linha in enumerate(tabela.itertuples(index=False), start=2):
            try:
                filme = Filme(
                    id=int(linha.id), titulo=linha.titulo.strip(), ano=int(linha.ano),
                    generos=separar(linha.generos), duracao=int(linha.duracao),
                    nota=float(linha.nota), idioma=linha.idioma.strip(),
                    sinopse=linha.sinopse.strip(),
                    estado_de_espirito=separar(linha.estado_de_espirito),
                    popularidade=int(linha.popularidade), imagem_url=linha.imagem_url.strip(),
                )
            except (ValueError, AttributeError, TypeError) as erro:
                raise ValueError(f"Confira a linha {numero} do CSV. {erro}") from erro
            filmes.append(filme)
        return cls(filmes)

    def buscar(self, trecho: str) -> list[Filme]:
        """Busca por uma parte do título."""
        termo = normalizar(trecho.strip())
        return [filme for filme in self.filmes if termo in normalizar(filme.titulo)]

    def filtrar(self, usuario: Usuario) -> list[Filme]:
        """Sem exigências, all() recebe uma sequência vazia e aceita todos."""
        return [
            filme for filme in self.filmes
            if all(usuario.atende(filme, campo) for campo in usuario.obrigatorios)
        ]
