#!/usr/bin/env python3
"""Testes de verificar.py e gedcom.py: python3 testes.py"""
import unittest

from gedcom import exportar, linha, vivos
from verificar import ano, datas, elos


def p(nome, nivel="documentado", **k):
    return {"nome": nome, "nivel": nivel, **k}


def arvore(pessoas, **k):
    return {"raiz": "eu", "pessoas": pessoas, "livros": {}, "registos": [], **k}


class Testes(unittest.TestCase):
    def test_ano(self):
        self.assertEqual(ano("Fonte Má, cerca de 1870"), (1870, True))
        self.assertEqual(ano("3 mar. 1888"), (1888, False))
        self.assertIsNone(ano(""))

    def test_datas(self):
        P = {"eu": p("Eu", n="1900", mae="m", pai="p"), "m": p("Mãe", n="1890"),
             "p": p("Pai", n="1870", f="1899")}
        a = datas(P)
        self.assertEqual(len(a), 1)  # a mãe com 10 anos; o pai morreu na gravidez, pode ser
        self.assertIn("Mãe: teria 10 anos", a[0])
        P["p"]["f"] = "1898"
        self.assertEqual(len(datas(P)), 2)

    def test_elos_nao_contam_quem_tem_outro_caminho(self):
        P = {"eu": p("Eu", pai="p", mae="m"), "p": p("Pai", "hipotese", pai="a"),
             "m": p("Mãe", pai="b"), "a": p("A", pai="x"), "b": p("B", pai="x"), "x": p("X")}
        self.assertEqual(elos(P, "eu"), [(1, "p")])  # só A; a X chega-se pela mãe

    def test_vivos(self):
        P = {"eu": p("Eu", pai="p"), "p": p("Pai", pai="a"), "a": p("Avô", n="1850"),
             "s": p("Sem datas", pai="t"), "t": p("T", f="1990"),
             "v": p("Velho", pai="w", n="1880"), "w": p("Pai do velho")}
        self.assertEqual(vivos(P), {"eu", "p", "s"})

    def test_gedcom_nao_mostra_vivos_nem_hipoteses(self):
        P = {"eu": p("Zulmira Segredo", n="1990", nota="morada", pai="p"),
             "p": p("Pai Morto", n="1900", f="1980", pai="h"),
             "h": p("Hipotético", "hipotese", n="1870", pai="hh"), "hh": p("Atrás", n="1840")}
        d = arvore(P, livros={"L": {"titulo": "Livro"}}, registos=[
            {"titulo": "Batismo de Zulmira", "livro": "L", "ref": "1", "pessoas": ["eu", "p"]}])
        t, n, v, h = exportar(d)
        self.assertEqual((n, v, h), (2, 1, 2))
        for x in ("Zulmira", "Segredo", "1990", "morada", "Hipot", "Atrás"):
            self.assertNotIn(x, t)
        self.assertIn("Zulmira", exportar(d, com_vivos=True)[0])
        self.assertEqual(exportar(d, com_hipoteses=True)[1], 4)

    def test_familias_batem_nos_dois_sentidos(self):
        P = {"eu": p("Eu", pai="p", mae="m"), "p": p("P", n="1850"), "m": p("M", n="1850")}
        t = exportar(arvore(P))[0]
        for x in ("1 FAMC @F1@", "1 HUSB @I2@", "1 WIFE @I3@", "1 CHIL @I1@"):
            self.assertEqual(t.count(x), 1)
        self.assertEqual(t.count("1 FAMS @F1@"), 2)

    def test_texto_comprido_volta_igual(self):
        texto = "palavra e outra  coisa @ aqui " * 30 + "fim\nsegundo parágrafo"
        L = linha(1, "NOTE", texto)
        self.assertTrue(all(len(x) <= 200 for x in L))
        volta = ""
        for k, x in enumerate(L):
            _, t, *resto = x.split(" ", 2)
            volta += ("\n" if t == "CONT" else "") + (resto[0] if resto else "")
        self.assertEqual(volta.replace("@@", "@"), texto)


if __name__ == "__main__":
    unittest.main()
