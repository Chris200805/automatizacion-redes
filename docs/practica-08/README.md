
# Práctica 9-10 — Desarrollo de una API REST con Flask

## Integrantes

- Christian Noe Esparza Meza
- Samuel Ceniceros Dorantes
- Cesar Alexander Fuentes García

## Objetivo

Desarrollar una API REST utilizando Python y Flask para administrar dispositivos de red mediante operaciones CRUD, utilizando archivos JSON para el almacenamiento persistente de información.

## Tecnologías utilizadas

- Python 3.12
- Flask
- JSON
- Visual Studio Code
- cURL
- Unittest
- Git y GitHub

## Estructura de archivos

| Archivo | Descripción |
|---|---|
| `src/api/app.py` | Aplicación principal de la API REST. |
| `data/dispositivos.json` | Almacenamiento de dispositivos de red. |
| `src/gestion_datos.py` | Funciones de gestión y validación de datos. |
| `tests/test_gestion_datos.py` | Pruebas unitarias. |
| `requirements.txt` | Dependencias del proyecto. |

## Instalación de dependencias

Desde la raíz del repositorio:

```bash
python -m venv .venv
```

Activar el entorno virtual desde CMD:

```cmd
.venv\Scripts\activate.bat
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución de la API

```bash
python src/api/app.py
```

La API se encuentra disponible localmente en:

http://127.0.0.1:5000/

## Endpoints

| Método | Endpoint | Función |
|---|---|---|
| GET | `/` | Verificar el funcionamiento de la API. |
| GET | `/api/dispositivos` | Consultar todos los dispositivos. |
| GET | `/api/dispositivos/<id>` | Consultar un dispositivo específico. |
| POST | `/api/dispositivos` | Registrar un nuevo dispositivo. |
| PUT | `/api/dispositivos/<id>` | Actualizar un dispositivo existente. |
| DELETE | `/api/dispositivos/<id>` | Eliminar un dispositivo. |

## Operaciones CRUD

- **Create:** Registrar dispositivos.
- **Read:** Consultar información almacenada.
- **Update:** Modificar los datos de un dispositivo.
- **Delete:** Eliminar dispositivos existentes.

## Ejemplo de solicitud POST

```json
{
    "nombre": "MikroTik-R4-Prueba",
    "tipo": "Router",
    "ip": "192.168.56.14",
    "estado": "Activo"
}
```

## Códigos de respuesta HTTP

| Código | Descripción |
|---|---|
| 200 | Operación realizada correctamente. |
| 201 | Dispositivo registrado correctamente. |
| 400 | Datos inválidos o incompletos. |
| 404 | Dispositivo no encontrado. |

## Pruebas unitarias

Para verificar el funcionamiento de las funciones de gestión de datos:

```bash
python -m unittest discover -s tests -v
```

Resultados obtenidos:

- Pruebas ejecutadas: 8.
- Pruebas exitosas: 8.
- Errores: 0.

## Evidencias

Las capturas muestran la instalación de Flask, ejecución de la API, consultas GET, registro POST, actualización PUT, eliminación DELETE y ejecución de las pruebas unitarias.

[Consultar evidencias de la práctica](./evidencias/)

## Conclusión

Durante esta práctica se desarrolló una API REST que permite administrar dispositivos de red de manera centralizada mediante solicitudes HTTP. Se comprobó el funcionamiento de las operaciones CRUD, la validación de datos y el almacenamiento persistente mediante JSON. Los conocimientos adquiridos permiten comprender cómo integrar servicios web con herramientas de automatización de redes.
