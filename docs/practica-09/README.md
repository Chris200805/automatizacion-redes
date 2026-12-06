
# Práctica 11-12 — Pruebas, validación y presentación del sistema de automatización

## Integrantes

- Christian Noe Esparza Meza
- Samuel Ceniceros Dorantes
- Cesar Alexander Fuentes García

## Objetivo

Integrar y validar el sistema de automatización de redes mediante pruebas funcionales de la API REST con Postman, comprobando las operaciones CRUD y el manejo de errores HTTP.

## Herramientas utilizadas

- Python 3.12
- Flask
- Postman
- JSON
- GNS3
- MikroTik RouterOS
- Visual Studio Code
- Git y GitHub

## Ejecución de la API

Desde la raíz del repositorio, ejecutar:

```bash
python src/api/app.py
```

La API se encuentra disponible en:

http://127.0.0.1:5000

## Endpoints de la API

| Método | Endpoint | Función |
|---|---|---|
| GET | `/` | Verificar el funcionamiento de la API. |
| GET | `/api/dispositivos` | Consultar todos los dispositivos. |
| GET | `/api/dispositivos/<id>` | Consultar un dispositivo específico. |
| POST | `/api/dispositivos` | Registrar un dispositivo. |
| PUT | `/api/dispositivos/<id>` | Actualizar un dispositivo. |
| DELETE | `/api/dispositivos/<id>` | Eliminar un dispositivo. |

## Pruebas realizadas con Postman

Se creó una colección denominada Proyecto Integrador - Automatización de Redes para organizar las solicitudes HTTP y verificar el funcionamiento de la API.

## Resultados de las pruebas

| No. | Prueba | Resultado esperado | Resultado obtenido | Clasificación |
|---|---|---|---|---|
| 1 | Consultar dispositivos | 200 | 200 | Exitosa |
| 2 | Consultar dispositivo existente | 200 | 200 | Exitosa |
| 3 | Registrar dispositivo | 201 | 201 | Exitosa |
| 4 | Actualizar dispositivo | 200 | 200 | Exitosa |
| 5 | Eliminar dispositivo | 200 | 200 | Exitosa |
| 6 | Consultar dispositivo inexistente | 404 | 404 | Exitosa |
| 7 | Registrar datos incompletos | 400 | 400 | Exitosa |
| 8 | Enviar JSON inválido | 400 | 400 | Corregida |
| 9 | Utilizar método no permitido | 405 | 405 | Corregida |
| 10 | Actualizar dispositivo inexistente | 404 | 404 | Exitosa |

## Manejo de errores

Se implementaron mecanismos para detectar solicitudes incorrectas y devolver respuestas comprensibles en formato JSON.

- **400 Bad Request:** Datos inválidos o incompletos.
- **404 Not Found:** Dispositivo inexistente.
- **405 Method Not Allowed:** Método HTTP no permitido.

## Integración del proyecto

El sistema integra los componentes desarrollados durante las prácticas anteriores:

- Infraestructura de red simulada mediante GNS3.
- Scripts de automatización desarrollados con Python.
- Gestión de información mediante archivos JSON.
- API REST desarrollada con Flask.
- Pruebas unitarias con Unittest.
- Validación de endpoints mediante Postman.

## Evidencias

[Consultar capturas de las pruebas realizadas](./evidencias/)

## Mejoras futuras

- Implementar autenticación y autorización.
- Utilizar una base de datos.
- Incorporar una interfaz gráfica para administrar dispositivos.
- Integrar el monitoreo automático de los routers.

## Conclusión

El desarrollo de esta práctica permitió integrar los conocimientos adquiridos durante la asignatura y comprobar el funcionamiento de la API REST mediante pruebas funcionales y de error. El proyecto demuestra cómo la programación, la gestión de información y los servicios web pueden utilizarse para facilitar la automatización y administración de redes.
