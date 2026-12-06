# Práctica 07-08 | Gestión de datos, API REST y pruebas unitarias

**Asignatura:** Automatización de Infraestructura Digital I  
**Proyecto:** automatizacion-redes

## Objetivo

Organizar la información de los dispositivos de red, representarla mediante formatos estandarizados, desarrollar funciones en Python para consultar y validar los datos, y comprobar su funcionamiento con pruebas unitarias. También se propone el diseño de una API REST que servirá como base para las siguientes prácticas.

## 1. Recuperación de información de los dispositivos

Se recuperaron las direcciones IP de administración de los routers MikroTik utilizando los scripts de las tres topologías de la práctica 06. Como no se pudo abrir la topología de GNS3 debido a un problema con la instantánea de VirtualBox, se dejó el estado de los dispositivos como **No verificado**. Esto permite trabajar con el inventario sin afirmar que los equipos están conectados.

| ID | Nombre | Tipo | Dirección IP | Estado |
|---:|---|---|---|---|
| 1 | MikroTik-R1 | Router | 192.168.56.11 | No verificado |
| 2 | MikroTik-R2 | Router | 192.168.56.12 | No verificado |
| 3 | MikroTik-R3 | Router | 192.168.56.13 | No verificado |

![Recuperación de direcciones IP](evidencias/01-recuperacion-ip.png)

## 2. Organización de datos en JSON

El archivo [`data/dispositivos.json`](../../data/dispositivos.json) contiene un arreglo de objetos. Cada objeto representa un dispositivo con un identificador único, su nombre, tipo, IP y estado.

Ejemplo de un registro:

```json
{
  "id": 1,
  "nombre": "MikroTik-R1",
  "tipo": "Router",
  "ip": "192.168.56.11",
  "estado": "No verificado"
}
```

Para comprobar la sintaxis del archivo, se ejecutó desde la raíz del repositorio:

```bash
python -m json.tool data/dispositivos.json
```

![Registro y validación del archivo JSON](evidencias/02-inventario-json.png)

## 3. Funciones desarrolladas en Python

Se creó el archivo [`src/gestion_datos.py`](../../src/gestion_datos.py) con las funciones que permiten gestionar los registros del inventario.

| Función | Recibe | Proceso | Devuelve |
|---|---|---|---|
| `cargar_dispositivos(ruta)` | Ruta del archivo JSON | Abre el archivo y convierte su contenido a estructuras de Python | Los datos cargados |
| `buscar_dispositivo(dispositivos, identificador)` | Lista de dispositivos e ID | Recorre los registros para encontrar el identificador solicitado | El dispositivo encontrado o `None` |
| `validar_dispositivo(dispositivo)` | Diccionario con los datos del dispositivo | Comprueba que nombre, tipo, IP y estado existan, sean cadenas y no estén vacíos | `True` o `False` |

La validación actual revisa la presencia y el tipo de los campos obligatorios; todavía no verifica la sintaxis de una dirección IP, su conectividad ni la unicidad del ID.

![Funciones de gestión de datos](evidencias/03-gestion-datos.png)

### Prueba de consulta

Se creó [`src/prueba_gestion.py`](../../src/prueba_gestion.py) para leer el inventario y buscar el dispositivo cuyo ID es 1.

```bash
python src/prueba_gestion.py
```

Resultado:

```python
{'id': 1, 'nombre': 'MikroTik-R1', 'tipo': 'Router', 'ip': '192.168.56.11', 'estado': 'No verificado'}
```

![Script de prueba de consulta](evidencias/04-prueba-gestion.png)

## 4. Pruebas unitarias

Se utilizó el módulo `unittest`, incluido en Python, para comprobar el comportamiento de las funciones de forma independiente. El archivo [`tests/test_gestion_datos.py`](../../tests/test_gestion_datos.py) prepara datos de prueba mediante `setUp()` y utiliza un archivo temporal para verificar la lectura de JSON sin modificar el inventario original.

### Primera ejecución: cinco pruebas

| Prueba | Comportamiento comprobado |
|---|---|
| `test_buscar_dispositivo_existente` | Encuentra el dispositivo solicitado. |
| `test_buscar_dispositivo_inexistente` | Devuelve `None` cuando el ID no existe. |
| `test_cargar_dispositivos` | Lee correctamente el archivo JSON temporal. |
| `test_validar_dispositivo_correcto` | Acepta un registro completo. |
| `test_validar_dispositivo_incompleto` | Rechaza un registro al que le falta un campo. |

![Ejecución de las cinco pruebas iniciales](evidencias/05-cinco-pruebas.png)

### Ampliación: tres pruebas adicionales

| Prueba | Comportamiento comprobado |
|---|---|
| `test_validar_nombre_vacio` | Rechaza un nombre vacío. |
| `test_validar_ip_vacia` | Rechaza una dirección IP vacía. |
| `test_validar_tipo_incorrecto` | Rechaza un campo obligatorio que no es texto. |

### Ejecución y resultados

Desde la carpeta principal del repositorio se ejecutó el siguiente comando:

```bash
python -m unittest discover -s tests -v
```

En la primera ejecución se obtuvieron cinco pruebas exitosas. Después de agregar las tres pruebas adicionales, se obtuvieron ocho pruebas exitosas en total.

```text
Ran 8 tests in 0.007s

OK
```

**Resultado final:** 8 de 8 pruebas aprobadas. Las pruebas validan las funciones de Python, no el estado real de conectividad de los routers.

![Resultado de las ocho pruebas unitarias](evidencias/06-ocho-pruebas.png)

## 5. Comparación de JSON, YAML y XML

Se representó el dispositivo MikroTik-R1 en los tres formatos para comparar su estructura y facilidad de lectura.

| Formato | Estructura | Ventajas | Uso común |
|---|---|---|---|
| JSON | Objetos, arreglos y pares clave-valor | Compacto, fácil de procesar y compatible con Python | Intercambio de datos en API web |
| YAML | Claves, valores e indentación | Fácil de leer y editar manualmente | Archivos de configuración |
| XML | Elementos delimitados por etiquetas | Estructura explícita, admite atributos y documentos jerárquicos | Intercambio de datos y documentos estructurados |

### JSON

![Representación en JSON](evidencias/07-formato-json.png)

### YAML

![Representación en YAML](evidencias/08-formato-yaml.png)

### XML

![Representación en XML](evidencias/09-formato-xml.png)

Para este proyecto se eligió JSON porque permite representar el inventario de manera clara, es compatible con el módulo `json` de Python y facilita el intercambio de datos con la futura API REST.

## 6. Fundamentos de API REST

| Concepto | Explicación |
|---|---|
| API | Interfaz de programación de aplicaciones que permite comunicarse e intercambiar información entre sistemas. |
| Función de una API | Permite que un programa acceda a datos o funciones de otro sistema de forma organizada. |
| REST | Transferencia de Estado Representacional; estilo de arquitectura que organiza la comunicación alrededor de recursos mediante una interfaz uniforme y solicitudes independientes. |
| Recurso | Elemento de información administrado por el sistema, como el registro de un dispositivo. |
| Endpoint | Punto de acceso de una API, identificado en HTTP por su ruta y método. |
| HTTP | Protocolo que establece cómo se intercambian solicitudes y respuestas entre clientes y servidores. |
| Solicitud HTTP | Mensaje que envía el cliente para pedir una operación. |
| Respuesta HTTP | Mensaje del servidor con el resultado de la operación, código de estado y, cuando corresponde, datos. |
| Códigos de estado HTTP | Valores numéricos que indican el resultado de una petición, por ejemplo 200, 201, 400 o 404. |

### Métodos HTTP

| Método | Operación | Aplicación en el proyecto |
|---|---|---|
| GET | Consultar | Obtener uno o todos los dispositivos. |
| POST | Crear | Registrar un dispositivo nuevo. |
| PUT | Actualizar | Reemplazar los datos del dispositivo existente. |
| DELETE | Eliminar | Quitar un dispositivo del inventario. |

## 7. Diseño de la API y endpoints propuestos

El recurso principal será `/api/dispositivos`. La API se encuentra en etapa de diseño; su implementación con Flask corresponde a la práctica 09-10.

| Método | Endpoint | Información recibida | Operación | Respuesta esperada | Código HTTP |
|---|---|---|---|---|---|
| GET | `/api/dispositivos` | Ninguna | Consultar todos los registros | Lista JSON de dispositivos | 200 |
| GET | `/api/dispositivos/{id}` | ID en la ruta | Consultar un dispositivo | Objeto JSON del dispositivo o error | 200, 404 |
| POST | `/api/dispositivos` | Datos del dispositivo en JSON | Registrar un dispositivo con ID único | Dispositivo registrado o error de validación | 201, 400 |
| PUT | `/api/dispositivos/{id}` | ID en la ruta y datos completos en JSON | Actualizar un dispositivo existente | Dispositivo actualizado o error | 200, 400, 404 |
| DELETE | `/api/dispositivos/{id}` | ID en la ruta | Eliminar el registro | Sin contenido si se elimina correctamente | 204, 404 |

> Las operaciones de escritura y los códigos HTTP se proponen para la futura API; no se implementaron en esta práctica.

## 8. Estructura de archivos de esta práctica

```text
automatizacion-redes/
├── data/
│   └── dispositivos.json
├── src/
│   ├── gestion_datos.py
│   └── prueba_gestion.py
├── tests/
│   └── test_gestion_datos.py
└── docs/
    └── practica-07/
        ├── README.md
        ├── formatos-datos/
        │   ├── dispositivos.json
        │   ├── dispositivo.yaml
        │   └── dispositivo.xml
        └── evidencias/
            ├── 01-recuperacion-ip.png
            ├── 02-inventario-json.png
            ├── 03-gestion-datos.png
            ├── 04-prueba-gestion.png
            ├── 05-cinco-pruebas.png
            ├── 06-ocho-pruebas.png
            ├── 07-formato-json.png
            ├── 08-formato-yaml.png
            └── 09-formato-xml.png
```

No se requieren dependencias externas nuevas para las funciones y pruebas de esta práctica, ya que se utilizaron módulos de la biblioteca estándar de Python.

## 9. Conclusiones del equipo

**Christian Noe Esparza Meza:** En esta práctica comprendimos la importancia de organizar los datos de los dispositivos para poder consultarlos y administrarlos sin confusiones. JSON nos permitió almacenar las direcciones IP y características de los routers de forma sencilla. Aprendimos que una API REST es una manera específica de diseñar una API mediante recursos. Aunque tuvimos un inconveniente con la máquina virtual, recuperamos la información de los scripts anteriores y logramos comprobar las funciones de Python.

**Samuel Ceniceros Dorantes:** Las pruebas unitarias nos ayudaron a entender que no basta con comprobar únicamente los casos correctos. También necesitamos verificar lo que sucede cuando faltan datos o se ingresan valores incorrectos. Las ocho pruebas finalizaron correctamente y esto nos da mayor confianza para integrar el código a una aplicación más grande. Utilizar JSON facilitará el intercambio de información con la futura API REST.

**Cesar Alexander Fuentes García:** Esta actividad nos permitió relacionar la programación con la administración de redes. Al comparar JSON, YAML y XML identificamos que cada formato tiene ventajas según su aplicación, aunque JSON resulta adecuado para nuestro inventario. Diseñar los endpoints antes de programarlos nos ayudó a definir cómo se consultará, registrará, actualizará y eliminará información. Con las pruebas unitarias tenemos una base comprobada para continuar con Flask en las siguientes prácticas.
