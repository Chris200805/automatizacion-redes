
import json
import sys
from pathlib import Path
from flask import Flask, jsonify, request

RAIZ = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(RAIZ))

from src.gestion_datos import (
    cargar_dispositivos as leer_json,
    buscar_dispositivo,
    validar_dispositivo
)

app = Flask(__name__)

RUTA_DATOS = RAIZ / "data" / "dispositivos.json"


def cargar_dispositivos():
    return leer_json(RUTA_DATOS)


def guardar_dispositivos(dispositivos):
    with RUTA_DATOS.open("w", encoding="utf-8") as archivo:
        json.dump(dispositivos, archivo, indent=4, ensure_ascii=False)
        archivo.write("\n")


@app.route("/", methods=["GET"])
def inicio():
    return jsonify({
        "mensaje": "API de automatizacion de redes",
        "estado": "Funcionando"
    })


@app.route("/api/dispositivos", methods=["GET"])
def obtener_dispositivos():
    dispositivos = cargar_dispositivos()
    return jsonify(dispositivos), 200


@app.route("/api/dispositivos/<int:id>", methods=["GET"])
def obtener_dispositivo(id):
    dispositivos = cargar_dispositivos()
    dispositivo = buscar_dispositivo(dispositivos, id)

    if dispositivo is not None:
        return jsonify(dispositivo), 200

    return jsonify({
        "error": "Dispositivo no encontrado"
    }), 404


@app.route("/api/dispositivos", methods=["POST"])
def agregar_dispositivo():
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Se requiere un objeto JSON valido"
        }), 400

    if not validar_dispositivo(datos):
        return jsonify({
            "error": "Los campos obligatorios son invalidos o incompletos"
        }), 400

    dispositivos = cargar_dispositivos()

    nuevo = {
        campo: datos[campo]
        for campo in ["nombre", "tipo", "ip", "estado"]
    }

    nuevo["id"] = max(
        [d["id"] for d in dispositivos],
        default=0
    ) + 1

    dispositivos.append(nuevo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo registrado correctamente",
        "dispositivo": nuevo
    }), 201


@app.route("/api/dispositivos/<int:id>", methods=["PUT"])
def actualizar_dispositivo(id):
    datos = request.get_json(silent=True)

    if not isinstance(datos, dict):
        return jsonify({
            "error": "Se requiere un objeto JSON valido"
        }), 400

    if not validar_dispositivo(datos):
        return jsonify({
            "error": "Los campos obligatorios son invalidos o incompletos"
        }), 400

    dispositivos = cargar_dispositivos()
    dispositivo = buscar_dispositivo(dispositivos, id)

    if dispositivo is None:
        return jsonify({
            "error": "Dispositivo no encontrado"
        }), 404

    for campo in ["nombre", "tipo", "ip", "estado"]:
        dispositivo[campo] = datos[campo]

    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo actualizado correctamente",
        "dispositivo": dispositivo
    }), 200


@app.route("/api/dispositivos/<int:id>", methods=["DELETE"])
def eliminar_dispositivo(id):
    dispositivos = cargar_dispositivos()
    dispositivo = buscar_dispositivo(dispositivos, id)

    if dispositivo is None:
        return jsonify({
            "error": "Dispositivo no encontrado"
        }), 404

    dispositivos.remove(dispositivo)
    guardar_dispositivos(dispositivos)

    return jsonify({
        "mensaje": "Dispositivo eliminado correctamente"
    }), 200

@app.before_request
def comprobar_json():
    if request.method in ("POST", "PUT") and request.url_rule is not None:
        datos = request.get_json(silent=True)

        if not isinstance(datos, dict):
            return jsonify({
                "error": "JSON invalido",
                "mensaje": "El cuerpo debe contener un objeto JSON valido"
            }), 400


@app.errorhandler(405)
def metodo_no_permitido(error):
    respuesta = jsonify({
        "error": "Metodo no permitido",
        "mensaje": "El metodo HTTP no esta permitido en este endpoint"
    })
    respuesta.status_code = 405
    respuesta.headers["Allow"] = ", ".join(error.valid_methods or [])
    return respuesta

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
