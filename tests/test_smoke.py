import tempfile
import unittest
from pathlib import Path
from CasaInteligente import CasaInteligente, LampadaInteligente

class CasaSmokeTests(unittest.TestCase):
    def test_cadastro_persistencia_remocao(self):
        with tempfile.TemporaryDirectory() as tmp:
            arquivo = str(Path(tmp) / "teste.pkl")
            casa = CasaInteligente(arquivo)
            casa.adicionar_dispositivo(1, LampadaInteligente("Sala"))
            self.assertEqual(casa.listar_ids_dispositivos(), [1])
            outra = CasaInteligente(arquivo)
            self.assertEqual(outra.get_dispositivo(1).get_nome(), "Sala")
            outra.remover_dispositivo(1)
            self.assertEqual(CasaInteligente(arquivo).listar_ids_dispositivos(), [])

    def test_id_invalido(self):
        with tempfile.TemporaryDirectory() as tmp:
            casa = CasaInteligente(str(Path(tmp) / "teste.pkl"))
            with self.assertRaises(ValueError):
                casa.adicionar_dispositivo(0, LampadaInteligente("Sala"))

if __name__ == "__main__":
    unittest.main()
