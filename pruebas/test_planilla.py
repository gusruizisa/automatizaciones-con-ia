import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from openpyxl import load_workbook

RAIZ = Path(__file__).parent.parent
SCRIPT = RAIZ / "skills/analizar-mercado/scripts/planilla_combos.py"
EJEMPLO = json.loads((RAIZ / "ejemplo/combos.json").read_text(encoding="utf-8"))


def armar(datos, carpeta):
    entrada, salida = Path(carpeta) / "combos.json", Path(carpeta) / "salida.xlsx"
    entrada.write_text(json.dumps(datos), encoding="utf-8")
    r = subprocess.run([sys.executable, "-X", "utf8", str(SCRIPT), str(entrada), str(salida)], capture_output=True, text=True, encoding="utf-8")
    return r, salida


class Planilla(unittest.TestCase):
    def test_hojas_y_un_renglon_por_producto_de_cada_combo(self):
        with tempfile.TemporaryDirectory() as c:
            r, salida = armar(EJEMPLO, c)
            self.assertEqual(r.returncode, 0, r.stderr)
            libro = load_workbook(salida)
            self.assertEqual(libro.sheetnames, ["Resultado", "Precio del combo", "Precios", "Detalle"])
            self.assertEqual(libro["Detalle"].max_row - 1, sum(len(k["items"]) for k in EJEMPLO["combos"]))
            libro.close()

    def test_un_costo_que_falta_queda_vacio_y_no_en_cero(self):
        with tempfile.TemporaryDirectory() as c:
            _, salida = armar(EJEMPLO, c)
            libro = load_workbook(salida)
            fila = next(f for f in libro["Precios"].iter_rows(min_row=5) if f[0].value == "A5")
            self.assertIsNone(fila[2].value)
            libro.close()

    def test_un_producto_que_no_esta_en_la_lista_frena(self):
        with tempfile.TemporaryDirectory() as c:
            datos = json.loads(json.dumps(EJEMPLO))
            datos["combos"][0]["items"].append(["ZZ", 1])
            r, salida = armar(datos, c)
            self.assertNotEqual(r.returncode, 0)
            self.assertIn("ZZ", r.stderr)
            self.assertFalse(salida.exists())


if __name__ == "__main__":
    unittest.main()
