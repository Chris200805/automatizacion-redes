# Práctica 6 — Más scripts en Python para la automatización de redes

**Repositorio:** automatizacion-redes  
**Integrantes:** Christian Noe Esparza Meza, Samuel Ceniceros Dorantes y Cesar Alexander Fuentes García

## Objetivo

Desarrollar tres scripts independientes en Python para automatizar tareas de configuración, consulta y verificación de conectividad en dispositivos de red mediante Telnet, utilizando topologías simuladas en GNS3.

## Herramientas utilizadas

- Python 3.12 y los módulos `telnetlib` y `getpass`.
- Visual Studio Code, para desarrollar y ejecutar los scripts.
- GNS3, para construir las topologías de red.
- Oracle VirtualBox y MikroTik CHR (RouterOS 7.22.1), para simular los routers.
- Switches Ethernet y VPCS, para representar las redes LAN.
- Git y GitHub, para versionar y documentar la práctica.

## Preparación del entorno

Se configuró un adaptador de red solo-anfitrión (Host-only) en VirtualBox para comunicar la computadora Windows con los routers. La dirección de administración de Windows fue `192.168.56.1/24`. En cada router se habilitó el servicio Telnet, restringiendo el acceso a esa dirección.

El siguiente comando de PowerShell permite comprobar el acceso al servicio, sustituyendo la dirección por la del router correspondiente:

```powershell
Test-NetConnection 192.168.56.11 -Port 23
```

Se utilizó Python 3.12 porque es la última versión que incluye `telnetlib` en la biblioteca estándar. Los scripts solicitan la contraseña de forma interactiva con `getpass`, sin almacenarla en el código. Cada comando incluye un marcador de finalización para sincronizar la recepción de las respuestas de RouterOS.

> Telnet se utilizó exclusivamente en el entorno aislado de laboratorio para cumplir con la práctica. En redes de producción se recomienda utilizar SSH, ya que Telnet no cifra las comunicaciones.

## Estructura de los scripts

| Topología | Archivo | Función principal |
| --- | --- | --- |
| 1 | [topologia_1_routers.py](../../src/practica_06/topologia_1_routers.py) | Configurar un router y comprobar la conexión con otro router. |
| 2 | [topologia_2_lan.py](../../src/practica_06/topologia_2_lan.py) | Configurar la interfaz de una LAN y verificar la comunicación con una PC. |
| 3 | [topologia_3_dos_redes.py](../../src/practica_06/topologia_3_dos_redes.py) | Configurar dos LAN, consultar las rutas y verificar conectividad entre redes. |

## Topología 1 — Comunicación entre dos routers

### Descripción

Se utilizaron dos routers MikroTik conectados entre sí. El script estableció una sesión Telnet con R1 desde Windows, cambió su nombre, habilitó la interfaz del enlace, asignó una dirección IP y consultó el estado del dispositivo. R2 se preparó previamente para responder al ping.

```text
Windows ── Host-only ── R1 ── R2
                         10.0.0.0/30
```

### Direccionamiento

| Dispositivo | Interfaz | Dirección IP |
| --- | --- | --- |
| Windows | Host-only | 192.168.56.1/24 |
| R1 | ether2 (administración) | 192.168.56.11/24 |
| R1 | ether3 | 10.0.0.1/30 |
| R2 | ether2 | 10.0.0.2/30 |

### Ejecución

Desde la raíz del repositorio:

```powershell
py -3.12 src\practica_06\topologia_1_routers.py
```

El programa automatiza las siguientes tareas:

1. Iniciar sesión en R1 mediante Telnet.
2. Configurar la identidad del dispositivo y habilitar `ether3`.
3. Asignar la IP del enlace sin duplicarla si ya existe.
4. Consultar las interfaces y las direcciones IP.
5. Comprobar la conectividad con R2 mediante ping.

### Evidencias

**Topología construida en GNS3**

![Topología 1 en GNS3](topologia-1/topologia-1/01-topologia.png)

**Script**

![Script de la topología 1](topologia-1/topologia-1/02-codigo.png)

**Código ejecutado**

![Ejecucion del código](topologia-1/topologia-1/03-ejecucion.png)

**Prueba de conectividad entre routers**

![Ping entre ellos](topologia-1/topologia-1/04-conexion.png)

### Resultado

Se comprobó la comunicación entre R1 y R2, así como la configuración de las interfaces mediante los comandos enviados desde Python.

## Topología 2 — Red LAN con router, switch y PC

### Descripción

Se construyó una LAN integrada por un router MikroTik, un switch Ethernet y una computadora VPCS. El script configuró la interfaz LAN del router y comprobó la comunicación con la computadora.

```text
Windows ── Host-only ── R-LAN ── Switch1 ── PC1
                            LAN: 192.168.20.0/24
```

### Direccionamiento

| Dispositivo | Interfaz | Dirección IP | Puerta de enlace |
| --- | --- | --- | --- |
| R-LAN | ether2 (administración) | 192.168.56.12/24 | — |
| R-LAN | ether3 | 192.168.20.1/24 | — |
| PC1 | Ethernet0 | 192.168.20.10/24 | 192.168.20.1 |

### Ejecución

```powershell
py -3.12 src\practica_06\topologia_2_lan.py
```

Las tareas automatizadas fueron el cambio de nombre del router, la habilitación de la interfaz LAN, la asignación de la dirección IP, la consulta de las interfaces y el ping hacia PC1.

La configuración de PC1 se realizó mediante la consola de VPCS:

```text
ip 192.168.20.10 255.255.255.0 192.168.20.1
save
ping 192.168.20.1
```

### Evidencias

**Topología construida en GNS3**

![Topología 2 en GNS3](topologia-2/topologia-2/01-topologia.png)

**Script**

![Script](topologia-2/topologia-2/02-script.png)

**Ejecución del script**

![Ejecución del script de la topología 2](topologia-2/topologia-2/03-ejecucion.png)

### Resultado

El router recibió respuestas de PC1. En la primera prueba se recibieron tres de cuatro paquetes; posteriormente se verificó nuevamente la conectividad. La configuración de una LAN pudo realizarse desde un script sin introducir manualmente cada comando en el router.

## Topología 3 — Comunicación entre dos redes LAN

### Descripción

Se conectaron dos redes LAN independientes a un router MikroTik, utilizando un switch y una VPCS por cada red. El script configuró las dos interfaces, consultó la tabla de rutas y verificó la conectividad con ambos equipos.

```text
PC1 ── Switch1 ── R-LAN ── Switch2 ── PC2
  LAN 1            │          LAN 2
192.168.30.0/24    │       192.168.40.0/24
                Host-only
                   │
                Windows
```

### Direccionamiento

| Dispositivo | Interfaz | Dirección IP | Puerta de enlace |
| --- | --- | --- | --- |
| R-LAN | ether2 (administración) | 192.168.56.13/24 | — |
| R-LAN | ether3 | 192.168.30.1/24 | — |
| R-LAN | ether4 | 192.168.40.1/24 | — |
| PC1 | Ethernet0 | 192.168.30.10/24 | 192.168.30.1 |
| PC2 | Ethernet0 | 192.168.40.10/24 | 192.168.40.1 |

### Ejecución

```powershell
py -3.12 src\practica_06\topologia_3_dos_redes.py
```

El script automatiza la configuración de ambas interfaces y consulta la tabla de enrutamiento mediante `/ip route print`. RouterOS genera las rutas de las redes directamente conectadas al asignar las direcciones IP, por lo que no fue necesario crear rutas estáticas adicionales para estas dos LAN.

Para comprobar el enrutamiento entre las redes, se realizaron las pruebas desde las VPCS:

```text
# Desde PC1
ping 192.168.40.10

# Desde PC2
ping 192.168.30.10
```

### Evidencias

**Topología construida en GNS3**

![Topología 3 en GNS3](topologia-3/topologia-3/01-topologia.png)

**Script**

![Ejecución del script de la topología 3](topologia-3/topologia-3/02-script.png)

**Ejecución del script**

![Ejecución del script de la topología 3](topologia-3/topologia-3/03-ejecucion.png)


### Resultado

Se comprobó el funcionamiento del enrutamiento entre las dos redes LAN y el acceso a ellas a través del router. La automatización permitió configurar sus interfaces y consultar la información necesaria para verificar su funcionamiento.

## Problemas presentados y soluciones

| Problema | Solución |
| --- | --- |
| La GNS3 VM no contaba con aceleración KVM. | Se utilizaron máquinas MikroTik CHR directamente en VirtualBox. |
| Windows no podía comunicarse con el router. | Se configuró el adaptador Host-only y se asignó la IP de administración a la interfaz correcta. |
| La sesión Telnet se detenía al iniciar sesión. | Se estableció una contraseña en RouterOS para evitar la solicitud de cambio durante la ejecución. |
| Las respuestas de los comandos aparecían desfasadas. | Se agregó un marcador de finalización en cada comando para sincronizar el script. |

## Conclusión del equipo

Durante esta práctica aprendimos a utilizar Python para automatizar la configuración y administración de dispositivos de red. La conexión mediante Telnet nos permitió enviar comandos a los routers, asignar direcciones IP y consultar sus interfaces sin realizar todo el proceso de manera manual. También comprendimos la importancia de verificar las conexiones y el direccionamiento antes de ejecutar un script. Al trabajar con GNS3, MikroTik y VirtualBox, pudimos resolver problemas de conectividad y comprobar el funcionamiento de redes con distintas configuraciones. Consideramos que la automatización facilita las tareas repetitivas, disminuye los errores de configuración y nos prepara para administrar redes más grandes en futuros proyectos.

