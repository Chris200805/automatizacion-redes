
import json
import tempfile
import unittest
from pathlib import Path

from src.gestion_datos import (
    cargar_dispositivos,
    buscar_dispositivo,
    validar_dispositivo
)


class TestGestionDatos(unittest.TestCase):

    def setUp(self):
        self.dispositivos = [
            {
                "id": 1,
                "nombre": "MikroTik-R1",
                "tipo": "Router",
                "ip": "192.168.56.11",
                "estado": "Activo"
            },
            {
                "id": 2,
                "nombre": "MikroTik-R2",
                "tipo": "Router",
                "ip": "192.168.56.12",
                "estado": "Activo"
            }
        ]

    def test_buscar_dispositivo_existente(self):
        resultado = buscar_dispositivo(self.dispositivos, 1)
        self.assertEqual(resultado["nombre"], "MikroTik-R1")

    def test_buscar_dispositivo_inexistente(self):
        resultado = buscar_dispositivo(self.dispositivos, 99)
        self.assertIsNone(resultado)

    def test_validar_dispositivo_correcto(self):
        self.assertTrue(validar_dispositivo(self.dispositivos[0]))

    def test_validar_dispositivo_incompleto(self):
        dispositivo = self.dispositivos[0].copy()
        del dispositivo["estado"]
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_cargar_dispositivos(self):
        with tempfile.TemporaryDirectory() as carpeta:
            ruta = Path(carpeta) / "datos.json"

            with ruta.open("w", encoding="utf-8") as archivo:
                json.dump(self.dispositivos, archivo)

            resultado = cargar_dispositivos(ruta)
            self.assertEqual(len(resultado), 2)
            self.assertEqual(resultado[0]["nombre"], "MikroTik-R1")
            
    def test_validar_nombre_vacio(self):
        dispositivo = self.dispositivos[0].copy()
        dispositivo["nombre"] = ""
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_ip_vacia(self):
        dispositivo = self.dispositivos[0].copy()
        dispositivo["ip"] = ""
        self.assertFalse(validar_dispositivo(dispositivo))

    def test_validar_tipo_incorrecto(self):
        dispositivo = self.dispositivos[0].copy()
        dispositivo["tipo"] = 123
        self.assertFalse(validar_dispositivo(dispositivo))



if __name__ == "__main__":
    unittest.main()
