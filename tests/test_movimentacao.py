"""Testes isolados do callback, sem iniciar o servidor Dash."""
import ast
import unittest
from pathlib import Path
from types import SimpleNamespace


def carregar_callback(trigger):
    arquivo = Path(__file__).resolve().parents[1] / "APONTAMENTO-DE-PRODUTOS.py"
    arvore = ast.parse(arquivo.read_text(encoding="utf-8-sig"))
    funcao = next(n for n in arvore.body if isinstance(n, ast.FunctionDef) and n.name == "update_grid")
    funcao.decorator_list = []
    modulo = ast.Module(body=[funcao], type_ignores=[])
    registros = []

    def componente(*args, **kwargs):
        return args

    escopo = {
        "ctx": SimpleNamespace(triggered_id=trigger),
        "dash": SimpleNamespace(no_update=None),
        "dbc": SimpleNamespace(Card=componente, CardHeader=componente, CardBody=componente),
        "html": SimpleNamespace(H4=componente),
        "sectors": ["Origem", "Destino"],
        "salvar_historico": lambda *args: registros.append(args),
        "generate_grid": lambda state: state,
        "calcular_metricas": lambda state: (2, 1, 1, "50%"),
    }
    exec(compile(modulo, str(arquivo), "exec"), escopo)
    return escopo["update_grid"], registros


class TestMovimentacao(unittest.TestCase):
    def test_codigo_com_hifen_e_zeros(self):
        callback, registros = carregar_callback({"index": "0-001-02"})
        state = [["001-02", "003"], []]
        resultado = callback(None, None, None, 0, state, None)
        self.assertEqual(resultado[1], [["003"], ["001-02"]])
        self.assertEqual(registros, [("001-02", "Origem", "Destino")])
        self.assertEqual(state, [["001-02", "003"], []])

    def test_busca_vazia_apos_enter(self):
        callback, registros = carregar_callback("input-search")
        state = [["001"], []]
        resultado = callback(None, None, None, 1, state, None)
        self.assertEqual(resultado[0], state)
        self.assertFalse(registros)

    def test_indices_invalidos_nao_movimentam(self):
        for index in ("99-001", "x-001", None):
            with self.subTest(index=index):
                callback, registros = carregar_callback({"index": index})
                state = [["001"], []]
                self.assertEqual(callback(None, None, None, 0, state, "")[1], state)
                self.assertFalse(registros)


if __name__ == "__main__":
    unittest.main()
