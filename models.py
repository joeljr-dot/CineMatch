"""Objetos do CineMatch. As regras deste arquivo não dependem da tela."""

from dataclasses import dataclass

ROTULOS = {
    "generos": "Gêneros",
    "humor": "Estado de espírito",
    "duracao": "Duração máxima",
    "decada": "Década",
    "nota": "Nota mínima",
    "idioma": "Idioma original",
    "popularidade": "Popularidade",
}
FAIXAS = ("Populares", "Menos conhecidos")
LIMIAR_VOTOS = 5000


@dataclass(frozen=True)
class Filme:
    """Uma ficha do CSV. O construtor gerado por dataclass recebe os 11 campos."""

    id: int
    titulo: str
    ano: int
    generos: tuple[str, ...]
    duracao: int
    nota: float
    idioma: str
    sinopse: str
    estado_de_espirito: tuple[str, ...]
    popularidade: int
    imagem_url: str = ""

    def __post_init__(self):
        if self.id <= 0 or self.ano < 1888 or self.duracao <= 0:
            raise ValueError("Confira o identificador, o ano e a duração.")
        if not 0 <= self.nota <= 10 or self.popularidade < 0:
            raise ValueError("Nota ou quantidade de votos fora do intervalo.")
        if not all((self.titulo, self.generos, self.idioma, self.sinopse,
                    self.estado_de_espirito)):
            raise ValueError("Preencha os campos de texto obrigatórios.")

    @property
    def decada(self) -> int:
        """Por exemplo, tanto 2000 quanto 2009 pertencem à década de 2000."""
        return (self.ano // 10) * 10

    @property
    def faixa_popularidade(self) -> str:
        """Usamos a quantidade de votos como uma aproximação de alcance."""
        return FAIXAS[0] if self.popularidade >= LIMIAR_VOTOS else FAIXAS[1]

    def tem_genero(self, generos: tuple[str, ...]) -> bool:
        """Basta um dos gêneros favoritos para atender ao critério."""
        return any(genero in self.generos for genero in generos)


@dataclass(frozen=True)
class Usuario:
    """Preferências de uma consulta. None e a tupla vazia deixam o campo livre."""

    generos: tuple[str, ...] = ()
    humor: str | None = None
    duracao: int | None = None
    decada: int | None = None
    nota: float | None = None
    idioma: str | None = None
    popularidade: str | None = None
    obrigatorios: tuple[str, ...] = ()

    def __post_init__(self):
        if self.duracao is not None and self.duracao <= 0:
            raise ValueError("Use uma duração positiva em minutos.")
        if self.nota is not None and not 0 <= self.nota <= 10:
            raise ValueError("A nota mínima deve estar entre 0 e 10.")
        if self.popularidade is not None and self.popularidade not in FAIXAS:
            raise ValueError("Faixa de popularidade desconhecida.")
        if not set(self.obrigatorios).issubset(self.ativos()):
            raise ValueError("Só é possível exigir preferências preenchidas.")

    def ativos(self) -> tuple[str, ...]:
        """A nota zero é válida, por isso não testamos apenas se o valor é verdadeiro."""
        return tuple(campo for campo in ROTULOS
                     if getattr(self, campo) not in (None, (), ""))

    def atende(self, filme: Filme, criterio: str) -> bool:
        """Uma regra por campo, compartilhada pelo filtro e pela pontuação."""
        if criterio == "generos":
            return filme.tem_genero(self.generos)
        if criterio == "humor":
            return self.humor in filme.estado_de_espirito
        if criterio == "duracao":
            return filme.duracao <= self.duracao
        if criterio == "decada":
            return filme.decada == self.decada
        if criterio == "nota":
            return filme.nota >= self.nota
        if criterio == "idioma":
            return filme.idioma == self.idioma
        if criterio == "popularidade":
            return filme.faixa_popularidade == self.popularidade
        raise ValueError(f"Critério desconhecido: {criterio}")
