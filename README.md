
# Automatización de Redes

Proyecto integrador de la asignatura Automatización de Infraestructura Digital I, enfocado en la programación, configuración, administración y automatización de dispositivos de red.

## Integrantes

- Christian Noe Esparza Meza
- Samuel Ceniceros Dorantes
- Cesar Alexander Fuentes García

## Planteamiento del problema

La administración manual de dispositivos de red puede generar errores, pérdida de tiempo y dificultades para organizar la información. Este proyecto busca facilitar estas actividades mediante scripts de automatización y una API REST para la gestión centralizada de dispositivos.

## Objetivo general

Desarrollar e integrar un sistema de automatización de redes utilizando Python, infraestructura virtualizada, gestión de datos y servicios web, comprobando su funcionamiento mediante pruebas unitarias y funcionales.

## Prácticas realizadas

| Práctica | Descripción | Documentación |
|---|---|---|
| 06 | Automatización de redes con Python y topologías en GNS3 | [Ver práctica](docs/practica-06/README.md) |
| 07-08 | Gestión de datos, API REST y pruebas unitarias | [Ver práctica](docs/practica-07/README.md) |
| 09-10 | Desarrollo de una API REST con Flask y operaciones CRUD | [Ver práctica](docs/practica-08/README.md) |
| 11-12 | Pruebas, validación con Postman e integración del sistema | [Ver práctica](docs/practica-09/README.md) |

## Estructura del repositorio

```text
automatizacion-redes/
├── data/
│   └── dispositivos.json
├── docs/
│   ├── practica-06/
│   │   ├── topologia-1/
│   │   ├── topologia-2/
│   │   ├── topologia-3/
│   │   └── README.md
│   ├── practica-07/
│   │   ├── evidencias/
│   │   ├── formatos-datos/
│   │   └── README.md
│   ├── practica-08/
│   │   ├── evidencias/
│   │   └── README.md
│   └── practica-09/
│       ├── evidencias/
│       └── README.md
├── src/
│   ├── api/
│   │   └── app.py
│   ├── practica_06/
│   │   ├── topologia_1_routers.py
│   │   ├── topologia_2_lan.py
│   │   └── topologia_3_dos_redes.py
│   ├── gestion_datos.py
│   └── prueba_gestion.py
├── tests/
│   └── test_gestion_datos.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Arquitectura del sistema

```mermaid
flowchart TD
    A[Postman / Cliente HTTP] <-->|Solicitudes HTTP| B[API REST - Flask]
    B <--> C[Gestion de datos]
    C <--> D[Archivo dispositivos.json]
    E[Scripts de automatizacion Python] <-->|Conexion de red| F[RouterOS - GNS3]
    G[Pruebas unitarias] --> C
```

El proyecto se compone de infraestructura simulada, scripts de automatización, almacenamiento de datos y una API REST para administrar los registros de dispositivos.

## Tecnologías utilizadas

- Python
- Flask
- GNS3
- MikroTik RouterOS
- VirtualBox
- JSON, YAML y XML
- API REST
- cURL
- Postman
- Unittest
- Git y GitHub
- Visual Studio Code

## Instalación y configuración

Clonar el repositorio:

```bash
git clone https://github.com/Chris200805/automatizacion-redes.git
cd automatizacion-redes
```

Crear el entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual desde CMD en Windows:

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

Dirección del servidor local:

http://127.0.0.1:5000

## Descripción de los scripts

| Archivo | Función |
|---|---|
| `topologia_1_routers.py` | Automatización de una topología de routers. |
| `topologia_2_lan.py` | Configuración automatizada de una red LAN. |
| `topologia_3_dos_redes.py` | Configuración de una topología con dos redes. |
| `gestion_datos.py` | Carga, búsqueda y validación de dispositivos. |
| `prueba_gestion.py` | Comprobación de las funciones de gestión de datos. |
| `app.py` | Implementación de la API REST mediante Flask. |
| `test_gestion_datos.py` | Pruebas unitarias de las funciones de gestión. |

## Endpoints de la API

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Estado de funcionamiento de la API. |
| GET | `/api/dispositivos` | Consultar todos los dispositivos. |
| GET | `/api/dispositivos/<id>` | Consultar un dispositivo específico. |
| POST | `/api/dispositivos` | Registrar un dispositivo. |
| PUT | `/api/dispositivos/<id>` | Actualizar un dispositivo. |
| DELETE | `/api/dispositivos/<id>` | Eliminar un dispositivo. |

## Manejo de errores HTTP

| Código | Significado |
|---|---|
| 200 | Operación exitosa. |
| 201 | Recurso creado correctamente. |
| 400 | Solicitud inválida o incompleta. |
| 404 | Recurso no encontrado. |
| 405 | Método HTTP no permitido. |

## Pruebas unitarias

Ejecutar:

```bash
python -m unittest discover -s tests -v
```

Las pruebas permiten verificar la carga, búsqueda y validación de los datos de los dispositivos.

## Pruebas funcionales

Se utilizó Postman para comprobar las operaciones CRUD y el manejo de errores de la API REST.

- Consultas generales e individuales.
- Registro de dispositivos.
- Actualización de información.
- Eliminación de registros.
- Validación de campos obligatorios.
- Detección de dispositivos inexistentes.
- Manejo de JSON inválido.
- Detección de métodos HTTP no permitidos.

[Consultar resultados y evidencias de las pruebas](docs/practica-09/README.md)

## Funcionalidades desarrolladas

- Automatización de configuraciones de red.
- Implementación de topologías virtuales.
- Gestión centralizada de información de dispositivos.
- Almacenamiento persistente mediante JSON.
- Desarrollo de servicios web con Flask.
- Implementación de operaciones CRUD.
- Manejo de errores mediante respuestas JSON.
- Validación mediante pruebas unitarias y funcionales.

## Mejoras futuras

- Implementar autenticación y autorización.
- Incorporar una base de datos.
- Desarrollar una interfaz gráfica de administración.
- Implementar monitoreo automático de dispositivos.
- Integrar la API con la configuración directa de los routers.

## Conclusión general

Durante el desarrollo del proyecto integrador se aplicaron conocimientos de programación, infraestructura digital, automatización de redes, gestión de datos y desarrollo de APIs REST. Las prácticas permitieron comprender la importancia de integrar diferentes tecnologías para facilitar la administración de dispositivos y reducir tareas manuales. Asimismo, el uso de pruebas y herramientas de control de versiones permitió mejorar la organización, validación y mantenimiento del software.
