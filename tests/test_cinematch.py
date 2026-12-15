"""Testes locais. Na raiz do projeto, rode python -m unittest discover -s tests -v."""

from dataclasses import replace
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from catalogo import Catalogo
from models import Usuario
from recomendador import Recomendador


class TesteCineMatch(TestCase):
    @classmethod
    def setUpClass(cls):
        """Uma única leitura para todos os testes, pois os filmes são imutáveis."""
        cls.catalogo = Catalogo.carregar()
        cls.motor = Recomendador(cls.catalogo)
        cls.comedia = cls.catalogo.buscar("minha mae")[0]
        cls.chaplin = cls.catalogo.buscar("Tempos Modernos")[0]
        cls.perfil = Usuario(generos=("Comédia",), humor="Rir", duracao=90,
                             idioma="Português", obrigatorios=("duracao",))

    def test_base_completa(self):
        filmes = self.catalogo.filmes
        self.assertEqual(len(filmes), 100)
        self.assertEqual(len({f.id for f in filmes}), 100)
        self.assertEqual(len({f.idioma for f in filmes}), 15)
        self.assertTrue(all(f.sinopse and f.generos and f.estado_de_espirito for f in filmes))

    def test_busca_sem_acentos(self):
        self.assertEqual(self.comedia.id, 203217)
        self.assertEqual(self.catalogo.buscar("AMELIE")[0].id, 194)

    def test_base_incompleta(self):
        with TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "invalido.csv"
            caminho.write_text("id,titulo\n1,Exemplo\n", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Colunas ausentes"):
                Catalogo.carregar(caminho)

    def test_id_repetido(self):
        with self.assertRaisesRegex(ValueError, "repetidos"):
            Catalogo([self.comedia, self.comedia])

    def test_campos_invalidos(self):
        with self.assertRaises(ValueError):
            replace(self.comedia, nota=11)
        with self.assertRaises(ValueError):
            Usuario(obrigatorios=("idioma",))

    def test_pesos_completos(self):
        f = self.comedia
        perfil = Usuario(("Comédia",), "Rir", 85, 2010, 7, "Português")
        self.assertEqual(sum(self.motor.PESOS.values()), 100)
        self.assertEqual(self.motor.calcular(f, perfil), 100)
        for campo, valor in dict(generos=("Terror",), humor="Refletir", duracao=84,
                                 decada=1990, nota=9, idioma="Inglês").items():
            with self.subTest(campo=campo):
                alterado = replace(perfil, **{campo: valor})
                self.assertEqual(self.motor.calcular(f, alterado), 100 - self.motor.PESOS[campo])

    def test_exemplo_da_apresentacao(self):
        self.assertEqual(self.motor.calcular(self.comedia, self.perfil), 100)
        self.assertEqual(self.motor.calcular(self.chaplin, self.perfil), 93.75)
        lista = self.motor.recomendar(self.perfil)
        self.assertEqual([f.id for f in lista], [203217, 3082, 862, 808, 425])
        self.assertIn("Outro idioma", self.motor.explicar(self.chaplin, self.perfil))

    def test_um_genero_em_comum_basta(self):
        perfil = Usuario(generos=("Comédia", "Terror"))
        self.assertEqual(self.motor.calcular(self.comedia, perfil), 100)

    def test_sem_preferencias(self):
        usuario = Usuario()
        self.assertEqual(self.motor.calcular(self.comedia, usuario), 0)
        lista = self.motor.recomendar(usuario)
        self.assertEqual(len(lista), 5)
        self.assertEqual(lista[0].nota, max(f.nota for f in self.catalogo.filmes))
        self.assertIn(self.motor.surpreender(usuario), self.catalogo.filmes)

    def test_zero_tambem_e_nota(self):
        self.assertEqual(self.motor.calcular(self.comedia, Usuario(nota=0)), 100)

    def test_limites_inclusivos(self):
        perfil = Usuario(duracao=85, nota=self.comedia.nota, obrigatorios=("duracao", "nota"))
        self.assertIn(self.comedia, self.catalogo.filtrar(perfil))
        self.assertNotIn(self.chaplin, self.catalogo.filtrar(perfil))

    def test_exigencias_acumuladas(self):
        perfil = replace(self.perfil, obrigatorios=("duracao", "idioma", "generos", "humor"))
        self.assertEqual(self.motor.recomendar(perfil), [self.comedia])
        self.assertEqual(self.motor.surpreender(perfil), self.comedia)

    def test_popularidade_desempata(self):
        perfil = Usuario(generos=("Comédia",), popularidade="Menos conhecidos")
        par = Recomendador(Catalogo([self.chaplin, self.catalogo.buscar("Shrek")[0]]))
        self.assertEqual(par.recomendar(perfil)[0], self.chaplin)
        self.assertEqual(par.calcular(self.chaplin, perfil), 100)
        populares = replace(perfil, popularidade="Populares", obrigatorios=("popularidade",))
        self.assertEqual(par.recomendar(populares)[0].titulo, "Shrek")
        self.assertEqual(len(par.recomendar(populares)), 1)

    def test_popularidade_sozinha(self):
        perfil = Usuario(popularidade="Populares")
        self.assertTrue(all(f.popularidade >= 5000 for f in self.motor.recomendar(perfil)))
        self.assertGreaterEqual(self.motor.surpreender(perfil).popularidade, 5000)

    def test_sem_resultados(self):
        impossivel = Usuario(duracao=1, obrigatorios=("duracao",))
        self.assertEqual(self.motor.recomendar(impossivel), [])
        self.assertIsNone(self.motor.surpreender(impossivel))

    def test_sorteio_com_pontos(self):
        perfil = Usuario(idioma="Árabe")
        # Só há um filme em árabe. Os outros quatro têm zero e não entram no sorteio.
        self.assertEqual(self.motor.surpreender(perfil).idioma, "Árabe")
        self.assertIsNone(self.motor.surpreender(Usuario(nota=10)))

    def test_ordem_e_faixa_de_pontos(self):
        lista = self.motor.recomendar(self.perfil, limite=100)
        pontos = [self.motor.calcular(f, self.perfil) for f in lista]
        self.assertTrue(all(0 <= valor <= 100 for valor in pontos))
        self.assertEqual(pontos, sorted(pontos, reverse=True))
        self.assertTrue(all(f.duracao <= 90 for f in lista))
