<div align="center">

<img src="../../assets/banner_fase1.svg" alt="Projecte Intermodular · Fase 1" width="100%">

# PROJECTE INTERMODULAR

### Fase 1 · Despliegue de infraestructura de red, virtualización y conectividad

**Enric Soler i Godes** · 2º ASIX
**Grupo Madrid**

</div>

<img src="../../assets/divider.svg" width="100%" alt="">

## Índice

- [Práctica 2. Instalación de Proxmox en el servidor y estudio de IPs](#práctica-2-instalación-de-proxmox-en-el-servidor-y-estudio-de-ips)
  - [2.1 Esquema de red](#21-esquema-de-red)
  - [2.2 Instalación del hipervisor Proxmox VE](#22-instalación-del-hipervisor-proxmox-ve)
  - [2.3 Despliegue del cliente Linux](#23-despliegue-del-cliente-linux)
  - [2.4 Acceso y configuración del switch Cisco](#24-acceso-y-configuración-del-switch-cisco)
  - [2.5 Creación y nombrado de las VLAN](#25-creación-y-nombrado-de-las-vlan)
  - [2.6 Asignación de interfaces a las VLAN](#26-asignación-de-interfaces-a-las-vlan)
  - [2.7 Verificación de las VLAN](#27-verificación-de-las-vlan)
- [Práctica 3. Despliegue de equipos](#práctica-3-despliegue-de-equipos)
  - [3.1 Verificación de conectividad](#31-verificación-de-conectividad)
  - [3.2 Acceso a la interfaz web de Proxmox VE](#32-acceso-a-la-interfaz-web-de-proxmox-ve)
  - [3.3 Carga de la imagen ISO](#33-carga-de-la-imagen-iso)
  - [3.4 Planificación y esquema de particionado (Tarea 1)](#34-planificación-y-esquema-de-particionado)
  - [3.5 Despliegue de la máquina virtual Ubuntu Server](#35-despliegue-de-la-máquina-virtual-ubuntu-server)
  - [3.6 Verificación del almacenamiento en Ubuntu Server](#36-verificación-del-almacenamiento-en-ubuntu-server)
  - [3.7 Despliegue de la máquina virtual cliente Linux Mint](#37-despliegue-de-la-máquina-virtual-cliente-linux-mint)
  - [3.8 Verificación del almacenamiento en Linux Mint](#38-verificación-del-almacenamiento-en-linux-mint)
- [Práctica 4. Despliegue de servicios con Windows Server](#práctica-4-despliegue-de-servicios-con-windows-server)
  - [4.1 Planificación de la infraestructura (Tarea 1)](#41-planificación-de-la-infraestructura)
  - [4.2 Instalación de Windows Server 2025 (Tarea 2)](#42-instalación-de-windows-server-2025)
  - [4.3 Configuración del almacenamiento (Tarea 3)](#43-configuración-del-almacenamiento)
  - [4.4 Configuración TCP/IP del servidor (Tarea 4)](#44-configuración-tcpip-del-servidor)
  - [4.5 Instalación y configuración del servicio DHCP (Tarea 5)](#45-instalación-y-configuración-del-servicio-dhcp)
  - [4.6 Esquema de la topología (Tarea 6)](#46-esquema-de-la-topología)
  - [4.7 Servidor DHCP fraudulento en Ubuntu Server (Tarea 6)](#47-servidor-dhcp-fraudulento-en-ubuntu-server)
  - [4.8 Configuración de DHCP Snooping en el switch Cisco (Tarea 6)](#48-configuración-de-dhcp-snooping-en-el-switch-cisco)
  - [4.9 Verificación de DHCP Snooping (Tarea 6)](#49-verificación-de-dhcp-snooping)
  - [4.10 Pruebas desde los clientes (Tarea 6)](#410-pruebas-desde-los-clientes)
- [Práctica 5. Conectividad a Internet de la infraestructura](#práctica-5-conectividad-a-internet-de-la-infraestructura)
  - [5.1 Análisis de la red actual (Tarea 1)](#51-análisis-de-la-red-actual)
  - [5.2 Configuración del enrutamiento (Tarea 2)](#52-configuración-del-enrutamiento)
  - [5.3 Puerta de enlace y DNS de los servidores (Tarea 2)](#53-puerta-de-enlace-y-dns-de-los-servidores)
  - [5.4 Configuración del servidor DHCP (Tarea 3)](#54-configuración-del-servidor-dhcp)
  - [5.5 Verificación de la conectividad (Tarea 4)](#55-verificación-de-la-conectividad)
  - [5.6 Diagnóstico y resolución de incidencias](#56-diagnóstico-y-resolución-de-incidencias)

<img src="../../assets/divider.svg" width="100%" alt="">

# Práctica 2. Instalación de Proxmox en el servidor y estudio de IPs

### 2.1 Esquema de red

Antes de instalar el hipervisor se define el esquema de red del entorno: los dispositivos disponibles, las VLAN configuradas en el switch y la asignación de sus puertos.

**Inventario de dispositivos**

Estos son los dispositivos de los que disponemos y sus características:

| Dispositivo | Tipo | IP | VLAN | Puerto | Estado |
|:--|:--|:--|:-:|:--|:--|
| **Proxmox** | Servidor físico | 10.2.10.1/24 | 210 | 11 | Conectado |
| **Linux Mint** | Cliente físico | 10.2.10.2/24 | 210 | 12 | Conectado |
| **Ubuntu Server** | Servidor físico | 10.2.10.3/24 | 210 | Sin asignar | No conectado aún |
| **Switch Cisco** | Gestión | 10.2.99.1/24 | 299 | Puerto de gestión | Activo |

**Segmentación en VLAN**

Estas son las VLAN que hemos asignado. Cada una dispone de su propio direccionamiento IP /24 y de una pareja de interfaces del switch:

| VLAN | Nombre | Red | Interfaces del switch |
|:-:|:--|:--|:-:|
| **210** | servidor_mad | 10.2.10.0/24 | 11, 12 |
| **220** | comercial_mad | 10.2.20.0/24 | 13, 17 |
| **230** | produccion_mad | 10.2.30.0/24 | 14, 18 |
| **299** | gestion_mad | 10.2.99.0/24 | 16, 19 |

**Asignación de puertos del switch Cisco**

Esta es la distribución final de los puertos 11 a 20 del switch Cisco, con la VLAN a la que pertenece cada uno y el dispositivo conectado en la actualidad:

| Puerto | VLAN | Nombre VLAN | Dispositivo conectado |
|:-:|:-:|:--|:--|
| 11 | 210 | servidor_mad | Servidor Proxmox |
| 12 | 210 | servidor_mad | Cliente Linux Mint |
| 13 | 220 | comercial_mad | *Libre* |
| 14 | 230 | produccion_mad | *Libre* |
| 15 | Sin asignar | - | *Libre* |
| 16 | 299 | gestion_mad | *Libre* |
| 17 | 220 | comercial_mad | *Libre* |
| 18 | 230 | produccion_mad | *Libre* |
| 19 | 299 | gestion_mad | *Libre* |
| 20 | Sin asignar | - | *Libre* |

### 2.2 Instalación del hipervisor Proxmox VE

Se descarga la imagen ISO oficial de Proxmox VE, que será el hipervisor instalado directamente sobre el hardware (*bare metal*) del servidor físico.

<p align="center"><img src="Imagenes/pagina02_imagen1.png" alt="Descarga de la ISO de Proxmox" width="820"><br><sub><em>Figura 1. Descarga de la ISO de Proxmox</em></sub></p>

Para generar el medio de instalación se utiliza **balenaEtcher**, herramienta que escribe la imagen ISO en un dispositivo USB y lo deja configurado como unidad de arranque.

<p align="center"><img src="Imagenes/pagina02_imagen2.png" alt="Descarga de balenaEtcher" width="600"><br><sub><em>Figura 2. Descarga de balenaEtcher</em></sub></p>

Se selecciona la ISO de origen y la unidad USB de destino, y se lanza el proceso de escritura (*flasheo*) del medio.

<p align="center"><img src="Imagenes/pagina03_imagen1.png" alt="Preparación para flashear la ISO" width="700"><br><sub><em>Figura 3. Preparación para flashear la ISO</em></sub></p>

A continuación se arranca el servidor físico desde el USB y se ejecuta el asistente de instalación de Proxmox VE.

<p align="center"><img src="Imagenes/pagina03_imagen2.png" alt="Servidor encendido" width="600"><br><sub><em>Figura 4. Servidor encendido</em></sub></p>

<p align="center"><img src="Imagenes/pagina03_imagen3.png" alt="Instalación de Proxmox" width="600"><br><sub><em>Figura 5. Instalación de Proxmox</em></sub></p>

Durante la instalación se configura la red de gestión del servidor (dirección IP, máscara de subred, puerta de enlace y DNS). Una vez finalizada, se comprueba que los parámetros se han aplicado correctamente.

<p align="center"><img src="Imagenes/pagina04_imagen1.png" alt="Configuración de las IPs del servidor" width="700"><br><sub><em>Figura 6. Configuración de las IPs del servidor</em></sub></p>

### 2.3 Despliegue del cliente Linux

Se despliega el cliente Linux Mint en la estación de trabajo.

> [!WARNING]
> **Nota:** la captura pertenece a pruebas previas con Ubuntu Client, descartado por incompatibilidades técnicas. No se documentó gráficamente la instalación final de Linux Mint.

<p align="center"><img src="Imagenes/pagina05_imagen1.png" alt="Instalación de Ubuntu (pruebas previas)" width="600"><br><sub><em>Figura 7. Instalación de Ubuntu (pruebas previas)</em></sub></p>

### 2.4 Acceso y configuración del switch Cisco

Se instala y configura **PuTTY** como cliente de terminal para acceder al switch Cisco y habilitar el acceso remoto por **Telnet**.

<p align="center"><img src="Imagenes/pagina05_imagen2.png" alt="Instalación de PuTTY" width="600"><br><sub><em>Figura 8. Instalación de PuTTY</em></sub></p>

<p align="center"><img src="Imagenes/pagina05_imagen3.png" alt="Configuración de PuTTY" width="600"><br><sub><em>Figura 9. Configuración de PuTTY</em></sub></p>

Se realiza la configuración inicial del switch (acceso de gestión y parámetros básicos).

<p align="center"><img src="Imagenes/pagina06_imagen1.png" alt="Switch (detalle)" width="199"><br><sub><em>Figura 10. Switch (detalle)</em></sub></p>

<p align="center"><img src="Imagenes/pagina06_imagen2.png" alt="Configuración del switch" width="600"><br><sub><em>Figura 11. Configuración del switch</em></sub></p>

Se verifica que la configuración se ha guardado correctamente y que es posible conectarse al switch por Telnet directamente, sin necesidad de PuTTY.

<p align="center"><img src="Imagenes/pagina06_imagen3.png" alt="Comprobación de la conexión por Telnet" width="484"><br><sub><em>Figura 12. Comprobación de la conexión por Telnet</em></sub></p>

### 2.5 Creación y nombrado de las VLAN

Se crean las VLAN en el switch y se les asigna el nombre correspondiente según su función.

```
Switch(config)# vlan <id>
Switch(config-vlan)# name <nombre>
```

<p align="center"><img src="Imagenes/pagina07_imagen1.png" alt="Nombres de las VLAN" width="700"><br><sub><em>Figura 13. Nombres de las VLAN</em></sub></p>

### 2.6 Asignación de interfaces a las VLAN

Se accede a la interfaz `GigabitEthernet 0/12` del switch Cisco. Una vez dentro, se configura la interfaz en **modo acceso** (`switchport mode access`) y se le asigna la **VLAN 210** (`switchport access vlan 210`), de modo que el puerto pase a transportar únicamente tráfico sin etiquetar de dicha VLAN.

```
Switch(config)# interface GigabitEthernet 0/12
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 210
```

<p align="center"><img src="Imagenes/pagina07_imagen2.png" alt="Configuración de la interfaz Gi0/12" width="820"><br><sub><em>Figura 14. Configuración de la interfaz Gi0/12</em></sub></p>

El mismo procedimiento se repite para el resto de interfaces y VLAN.

<p align="center"><img src="Imagenes/pagina08_imagen1.png" alt="Configuración del resto de VLAN" width="700"><br><sub><em>Figura 15. Configuración del resto de VLAN</em></sub></p>

### 2.7 Verificación de las VLAN

Se ejecuta el comando `show vlan brief` para validar la creación de las VLAN y la asignación de puertos. En la comprobación se detectan algunos errores de configuración (nombres o puertos asignados incorrectamente).

<p align="center"><img src="Imagenes/pagina08_imagen2.png" alt="Resultado de show vlan brief" width="820"><br><sub><em>Figura 16. Resultado de show vlan brief</em></sub></p>

<p align="right"><a href="#índice">⬆️ Volver al índice</a></p>

<img src="../../assets/divider.svg" width="100%" alt="">

# Práctica 3. Despliegue de equipos

Se corrigen los errores detectados y se vuelve a ejecutar `show vlan brief` para confirmar que el estado de las VLAN y la asignación de puertos son los esperados.

<p align="center"><img src="Imagenes/llista_solucionada.png" alt="show vlan brief tras corregir" width="400"><br><sub><em>Figura 17. show vlan brief tras corregir</em></sub></p>

### 3.1 Verificación de conectividad

Verificamos que la configuración de red está correctamente configurada y realizamos un `ping` al servidor para comprobar la conectividad entre cliente y servidor dentro de la VLAN 210.

<p align="center"><img src="Imagenes/config_xarxa.png" alt="Configuración de la red" width="617"><br><sub><em>Figura 18. Configuración de la red</em></sub></p>

<p align="center"><img src="Imagenes/ping.png" alt="Ping entre cliente y servidor" width="390"><br><sub><em>Figura 19. Ping entre cliente y servidor</em></sub></p>

### 3.2 Acceso a la interfaz web de Proxmox VE

Una vez finalizada la configuración de red del servidor, se accede a la consola de administración de Proxmox VE mediante un navegador web, a través del puerto HTTPS **8006** de la IP de gestión del host (`https://10.2.10.1:8006`). La pantalla de inicio de sesión solicita usuario y contraseña, y permite seleccionar el *realm* de autenticación (en este caso **Linux PAM standard authentication**, que valida contra los usuarios del sistema operativo del host) y el idioma de la interfaz.

<p align="center"><img src="Imagenes/paso_01_acceso_web_proxmox.png" alt="Pantalla de inicio de sesión de Proxmox VE" width="340"><br><sub><em>Figura 20. Pantalla de inicio de sesión de Proxmox VE</em></sub></p>

### 3.3 Carga de la imagen ISO

Para poder crear la máquina virtual es necesario disponer del medio de instalación en el almacenamiento del nodo. Se sube la imagen ISO de Ubuntu Server al almacenamiento `local` de Proxmox, de forma que quede disponible como unidad de CD/DVD virtual en el asistente de creación de máquinas. El archivo ocupa **2,73 GiB** y se identifica con el tipo MIME `application/vnd.efi.iso`. Proxmox avisa de que las subidas se almacenan temporalmente en `/var/tmp`, por lo que debe haber espacio libre suficiente en esa ruta antes de iniciar la carga.

<p align="center"><img src="Imagenes/paso_02_carga_iso.png" alt="Carga de la imagen ISO en el almacenamiento de Proxmox" width="444"><br><sub><em>Figura 21. Carga de la imagen ISO en el almacenamiento de Proxmox</em></sub></p>

### 3.4 Planificación y esquema de particionado

Antes de iniciar el instalador se diseña cómo se va a repartir el almacenamiento del servidor. Para cada disco se indica el punto de montaje, el sistema de ficheros y el tamaño:

| Disco | Punto de montaje | Sistema de ficheros | Tamaño | Uso |
|:--|:--|:--|:-:|:--|
| `scsi0` | `/boot/efi` | vfat (FAT32) | 538 MB | Partición de arranque EFI |
| `scsi0` | `/boot` | ext4 | 483 MB | Archivos de arranque del sistema |
| `scsi1` | `/` | ext4 | 20 GB | Sistema operativo |
| `scsi2` | `/home` | ext4 | 30 GB | Carpetas de los usuarios |
| `scsi3` | swap | swap | 10 GB | Memoria de intercambio (extra) |

Se separan `/` y `/home` en discos distintos para que los datos de los usuarios no se vean afectados si hay que reinstalar el sistema.

### 3.5 Despliegue de la máquina virtual Ubuntu Server

Se crea la máquina virtual **ubuntuSRV** en el nodo `madrid` con el asistente de Proxmox. Antes de terminar, la pantalla de confirmación permite revisar sus características principales:

| Parámetro | Valor |
|:--|:--|
| Arranque | UEFI (`ovmf`) |
| Procesador | 2 núcleos |
| Memoria | 4096 MiB |
| Red | Interfaz VirtIO conectada al puente `vmbr0` |
| Discos | Discos SCSI sobre `local-lvm` |
| Imagen de instalación | `ubuntu-26.04.1-live-server-amd64.iso` |

<p align="center"><img src="Imagenes/paso_03_specs_ubuntu_server.png" alt="Características de la máquina virtual Ubuntu Server" width="576"><br><sub><em>Figura 22. Características de la máquina virtual Ubuntu Server</em></sub></p>

Siguiendo el esquema planificado en el apartado 3.4, durante la instalación se configura el almacenamiento de forma manual, asignando cada punto de montaje a su disco.

<p align="center"><img src="Imagenes/paso_04_particiones_ubuntu_server.png" alt="Esquema de particiones del servidor Ubuntu Server" width="600"><br><sub><em>Figura 23. Esquema de particiones del servidor Ubuntu Server</em></sub></p>

Después se indica el nombre del servidor (`srv-ubuntu`), el usuario (`ubuntu`) y su contraseña.

<p align="center"><img src="Imagenes/paso_05_hostname_usuario_ubuntu_server.png" alt="Nombre del servidor, usuario y contraseña" width="405"><br><sub><em>Figura 24. Nombre del servidor, usuario y contraseña</em></sub></p>

### 3.6 Verificación del almacenamiento en Ubuntu Server

Con el sistema ya instalado, se comprueba desde la terminal que todo está como se planificó. Primero se entra en el directorio `/sys` y se muestra su contenido; después se ejecuta `df -h`, que lista las particiones montadas con su tamaño y su punto de montaje.

```
$ cd /sys
$ ls
$ df -h
```

La salida confirma que `/` está en `/dev/sdb1` (20 GB), `/home` en `/dev/sdc1` (30 GB), `/boot` en `/dev/sda2` y `/boot/efi` en `/dev/sda1`.

<p align="center"><img src="Imagenes/paso_06_comandos_ubuntu_server.png" alt="Contenido de /sys y resultado de df -h" width="546"><br><sub><em>Figura 25. Contenido de /sys y resultado de df -h</em></sub></p>

Por último, se abre el archivo `/etc/fstab`, donde el sistema guarda qué particiones debe montar al arrancar. Aparecen las mismas particiones que en la tabla de diseño, identificadas por su UUID.

```
$ sudo nano /etc/fstab
```

<p align="center"><img src="Imagenes/paso_07_fstab_ubuntu_server.png" alt="Contenido del archivo /etc/fstab en Ubuntu Server" width="493"><br><sub><em>Figura 26. Contenido del archivo /etc/fstab en Ubuntu Server</em></sub></p>

### 3.7 Despliegue de la máquina virtual cliente Linux Mint

El cliente se crea también como máquina virtual en Proxmox, a partir de la imagen `linuxmint-22.3-cinnamon-64bit.iso`. En la pestaña **SO** se elige la imagen y se indica que el sistema es de tipo Linux.

<p align="center"><img src="Imagenes/paso_08a_vm_mint_so.png" alt="Asistente de creación de la VM: pestaña SO" width="410"><br><sub><em>Figura 27. Asistente de creación de la VM: pestaña SO</em></sub></p>

En la pestaña **Sistema** se selecciona el arranque UEFI (OVMF) y el controlador VirtIO SCSI single.

<p align="center"><img src="Imagenes/paso_08b_vm_mint_sistema.png" alt="Asistente de creación de la VM: pestaña Sistema" width="306"><br><sub><em>Figura 28. Asistente de creación de la VM: pestaña Sistema</em></sub></p>

En la pestaña **Discos** se crea el primer disco, de 15 GiB. La máquina tiene además dos discos de 30 GiB.

<p align="center"><img src="Imagenes/paso_08c_vm_mint_discos.png" alt="Asistente de creación de la VM: pestaña Discos" width="600"><br><sub><em>Figura 29. Asistente de creación de la VM: pestaña Discos</em></sub></p>

Durante la instalación se prepara el particionado del cliente. En la captura se asigna la partición `/dev/sdc1` a `/home` y se marca para formatearla.

<p align="center"><img src="Imagenes/paso_09_particionado_mint.png" alt="Particionado del disco del cliente Linux Mint" width="700"><br><sub><em>Figura 30. Particionado del disco del cliente Linux Mint</em></sub></p>

Por último, se crea el usuario del equipo (`mintmadrid`) y su contraseña.

<p align="center"><img src="Imagenes/paso_10_usuario_mint.png" alt="Creación del usuario y la contraseña del cliente" width="600"><br><sub><em>Figura 31. Creación del usuario y la contraseña del cliente</em></sub></p>

### 3.8 Verificación del almacenamiento en Linux Mint

Ya instalado el cliente, se repiten las comprobaciones en la terminal: se lista el contenido de `/sys/firmware/efi` y se ejecuta `lsblk`, que muestra los discos y sus particiones.

```
$ ls -l /sys/firmware/efi
$ lsblk -o NAME,FSTYPE,SIZE,MOUNTPOINTS
```

El resultado muestra los tres discos: `sda` (15 GB) con `/boot/efi` y `/boot`, `sdb` (30 GB) con `/` y `sdc` (30 GB) con `/home`.

<p align="center"><img src="Imagenes/paso_11_comandos_mint.png" alt="Contenido de /sys/firmware/efi y resultado de lsblk" width="700"><br><sub><em>Figura 32. Contenido de /sys/firmware/efi y resultado de lsblk</em></sub></p>

Finalmente, se consulta `/etc/fstab` del cliente, que lista las particiones que se montan al arrancar.

```
$ cat /etc/fstab
```

<p align="center"><img src="Imagenes/paso_12_fstab_mint.png" alt="Contenido del archivo /etc/fstab en Linux Mint" width="700"><br><sub><em>Figura 33. Contenido del archivo /etc/fstab en Linux Mint</em></sub></p>

<p align="right"><a href="#índice">⬆️ Volver al índice</a></p>

<img src="../../assets/divider.svg" width="100%" alt="">

# Práctica 4. Despliegue de servicios con Windows Server

En esta práctica se despliega un servidor **Windows Server 2025** como máquina virtual en Proxmox. Será el nuevo servidor central de la sede de Madrid y, además del almacenamiento para datos corporativos, ofrecerá el servicio **DHCP** para que los clientes obtengan su configuración IP de forma automática.

### 4.1 Planificación de la infraestructura

Antes de crear la máquina se planifican los recursos hardware, el almacenamiento, la red y el nombre del servidor.

**Características de la máquina virtual**

| Componente | Configuración |
|:--|:--|
| Sistema operativo | Windows Server 2025 Standard (Evaluation) |
| Firmware | UEFI (`ovmf`) con chipset Q35 |
| Procesador | 1 zócalo, 2 núcleos, tipo `x86-64-v3` |
| Memoria | 8192 MiB (8 GB) |
| Discos | 4 discos virtuales sobre `local-lvm` (60 GB + 50 GB + 50 GB + 20 GB) |
| Red | Adaptador Intel E1000 conectado al puente `vmbr0` (VLAN 210) |
| Imagen de instalación | ISO de Windows Server 2025 en español |

**Esquema de discos y volúmenes**

Cada disco tiene una única función, de modo que el sistema, los datos y las copias de seguridad quedan separados:

| Disco | Tamaño | Estilo | Volumen | Etiqueta | Sistema de ficheros | Uso |
|:-:|:-:|:-:|:-:|:--|:-:|:--|
| Disco 1 | 60 GB | GPT | `C:` | *(sistema)* | NTFS | Sistema operativo (+ particiones EFI, MSR y recuperación) |
| Disco 2 | 50 GB | GPT | `D:` | Corporatiu | NTFS | Recursos compartidos corporativos |
| Disco 3 | 50 GB | GPT | `E:` | Departaments | NTFS | Datos departamentales |
| Disco 0 | 20 GB | GPT | `F:` | Backup | NTFS | Copias de seguridad |


**Esquema de red**

El servidor se integra en la VLAN 210 (`servidor_mad`) junto con el resto de equipos de la sede. Las direcciones por debajo de la .100 se reservan para equipos con IP fija y de la .100 a la .200 se reparten por DHCP:

| Dispositivo | IP | Tipo de asignación |
|:--|:--|:--|
| **Proxmox** (host) | 10.2.10.1/24 | Estática |
| **Linux Mint** (cliente) | 10.2.10.2/24 | Estática |
| **Ubuntu Server** | 10.2.10.3/24 | Estática |
| **Windows Server** | 10.2.10.11/24 | Estática |
| **Clientes DHCP** | 10.2.10.100 – 10.2.10.200 | Dinámica (ámbito DHCP) |

```mermaid
%%{init: {"flowchart": {"subGraphTitleMargin": {"top": 8, "bottom": 36}}}}%%
flowchart TB
    SW["Switch Cisco (VLAN 210 · servidor_mad · 10.2.10.0/24)"]
    subgraph PVE["Proxmox VE · 10.2.10.1<br/>puente vmbr0"]
        direction TB
        U["ubuntuSRV · 10.2.10.3"]
        M["linuxmint (VM)"]
        W["Windows Server · 10.2.10.11<br/>servidor DHCP (.100 – .200)"]
        U ~~~ M ~~~ W
    end
    LM["Linux Mint (cliente)<br/>10.2.10.2"]
    SW ---|Puerto 11| PVE
    SW ---|Puerto 12| LM
    classDef sw fill:#A6112E,stroke:#5E0718,color:#fff
    class SW sw
```

**Nombre del servidor y del dominio**

- **Servidor: `WS2025-ASIX02`.** Sigue el formato que pide la práctica (`WS2025-ASIXXX`): indica el sistema operativo (Windows Server 2025), el ciclo y el número de grupo (el 2, el mismo que se usa en el segundo octeto de todas nuestras redes 10.**2**.x.x). Así el equipo se identifica de un vistazo dentro del laboratorio.
- **Dominio: `madrid.local`.** Hace referencia a la sede del grupo y usa el sufijo `.local`, que no existe en Internet, para que el dominio interno no entre en conflicto con ningún dominio público.

### 4.2 Instalación de Windows Server 2025

Se crea la máquina virtual en el nodo `madrid` con el asistente de Proxmox. En la pestaña **CPU** se asignan 1 zócalo y 2 núcleos, con el tipo de procesador `x86-64-v3`, que expone al invitado las instrucciones modernas que requiere Windows Server 2025.

<p align="center"><img src="Imagenes/paso_13a_vm_windows_cpu.jpg" alt="Asistente de creación de la VM: pestaña CPU" width="600"><br><sub><em>Figura 34. Asistente de creación de la VM: pestaña CPU</em></sub></p>

En la pestaña **Memoria** se asignan 8192 MiB, el mínimo exigido por la práctica. El mínimo de memoria también se fija en 8192 MiB, por lo que el *ballooning* no reducirá nunca la RAM de la máquina por debajo de ese valor.

<p align="center"><img src="Imagenes/paso_13b_vm_windows_memoria.jpg" alt="Asistente de creación de la VM: pestaña Memoria" width="600"><br><sub><em>Figura 35. Asistente de creación de la VM: pestaña Memoria</em></sub></p>

Al arrancar el instalador, en la pantalla de selección de ubicación aparecen los cuatro discos. Se instala el sistema en el **Disco 1** (60 GB). Como la máquina arranca en modo UEFI, el instalador crea automáticamente la tabla GPT con la partición de sistema EFI (200 MB), la partición reservada MSR (16 MB) y la partición principal (59,8 GB). Los otros tres discos se dejan sin asignar para configurarlos después.

<p align="center"><img src="Imagenes/paso_14_particiones_windows.jpg" alt="Particiones creadas durante la instalación" width="600"><br><sub><em>Figura 36. Particiones creadas durante la instalación</em></sub></p>

Al terminar la instalación se establece la contraseña del usuario `Administrador` y aparece la pantalla de inicio de sesión.

<p align="center"><img src="Imagenes/paso_15_inicio_sesion_windows.jpg" alt="Pantalla de inicio de sesión de Windows Server" width="600"><br><sub><em>Figura 37. Pantalla de inicio de sesión de Windows Server</em></sub></p>

Una vez dentro, en **Configuración → Sistema → Información** se comprueba que la edición es **Windows Server 2025 Standard Evaluation** (versión 24H2, compilación 26100.32230), con 8 GB de RAM, procesador virtual QEMU y sistema de 64 bits. El equipo conserva todavía el nombre generado automáticamente (`WIN-E283CN95EQG`), que se cambiará por `WS2025-ASIX02` desde el botón **Cambiar el nombre de este equipo**.

<p align="center"><img src="Imagenes/paso_16_info_sistema_windows.jpg" alt="Información del sistema" width="600"><br><sub><em>Figura 38. Información del sistema</em></sub></p>

### 4.3 Configuración del almacenamiento

Se abre la herramienta **Administración de discos** con el comando `diskmgmt.msc`. Al detectar los discos 0, 2 y 3 sin inicializar, Windows pide inicializarlos; se seleccionan los tres y se elige el estilo **GPT**.

```
C:\> diskmgmt.msc
```

<p align="center"><img src="Imagenes/paso_17_inicializar_discos.jpg" alt="Inicialización de los discos secundarios en GPT" width="600"><br><sub><em>Figura 39. Inicialización de los discos secundarios en GPT</em></sub></p>

Después, sobre el espacio no asignado de cada disco se crea un **volumen simple** con el asistente (botón derecho → *Nuevo volumen simple*), formateado en NTFS, con su letra de unidad y su etiqueta. Al terminar, los tres volúmenes aparecen en la lista en estado *Correcto*: `D:` Corporatiu y `E:` Departaments (49,98 GB cada uno) y `F:` Backup (19,98 GB).

<p align="center"><img src="Imagenes/paso_18_volumenes_creados.jpg" alt="Volúmenes creados en Administración de discos" width="700"><br><sub><em>Figura 40. Volúmenes creados en Administración de discos</em></sub></p>

**Criterios empleados**

- **Un disco por función.** El sistema, los datos y las copias van en discos distintos: si hay que reinstalar Windows, los datos de `D:` y `E:` no se ven afectados, y las copias de `F:` no comparten disco con los datos que protegen.
- **GPT.** Es el estilo que corresponde a un sistema UEFI y se usa en todos los discos para mantener el mismo criterio que en el disco del sistema.
- **Volúmenes simples.** Cada volumen ocupa un disco entero, así que no es necesario usar volúmenes distribuidos ni seccionados.
- **NTFS.** Permite asignar permisos por usuario y grupo (ACL), imprescindible para unas carpetas que se compartirán en red.
- **Letras y etiquetas.** Se respetan las letras de la configuración propuesta (`D:` corporativo, `E:` departamental, `F:` copias) y cada volumen se etiqueta con su uso para identificarlo fácilmente.

### 4.4 Configuración TCP/IP del servidor

En las propiedades de **Protocolo de Internet versión 4 (TCP/IPv4)** del adaptador se elige *Usar la siguiente dirección IP* y se asigna la dirección estática **10.2.10.11**, la máscara de subred y, como servidor DNS preferido, **8.8.8.8**. Un servidor necesita una IP fija para que los clientes lo encuentren siempre en la misma dirección, y más aún si va a ofrecer el servicio DHCP.

> [!WARNING]
> **Nota:** la captura muestra la configuración anterior (10.2.10.4). La IP del servidor se cambió a **10.2.10.11** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/paso_19_ip_estatica_windows.jpg" alt="Configuración IP estática del adaptador" width="400"><br><sub><em>Figura 41. Configuración IP estática del adaptador</em></sub></p>

Para comprobar la conectividad se hace `ping` al host **Proxmox** (10.2.10.1) y al cliente **Linux Mint** (10.2.10.2). Los dos responden sin pérdida de paquetes y con un TTL de 64, valor típico de los sistemas Linux, lo que confirma que el servidor se comunica con el resto de equipos de la VLAN 210.

```
C:\> ping 10.2.10.1
C:\> ping 10.2.10.2
```

> [!WARNING]
> **Nota:** la captura muestra la configuración anterior (10.2.10.4). La IP del servidor se cambió a **10.2.10.11** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/paso_20_ping_windows.jpg" alt="Ping al servidor Proxmox y al cliente Linux Mint" width="400"><br><sub><em>Figura 42. Ping al servidor Proxmox y al cliente Linux Mint</em></sub></p>

Por último, se ejecuta `ipconfig /all`. La salida confirma la configuración aplicada: adaptador Intel PRO/1000 MT, DHCP deshabilitado, dirección IPv4 10.2.10.11 y servidor DNS 8.8.8.8.

```
C:\> ipconfig /all
```

> [!WARNING]
> **Nota:** la captura muestra la configuración anterior (10.2.10.4). La IP del servidor se cambió a **10.2.10.11** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/paso_21_ipconfig_windows.jpg" alt="Resultado de ipconfig /all en Windows Server" width="600"><br><sub><em>Figura 43. Resultado de ipconfig /all en Windows Server</em></sub></p>

### 4.5 Instalación y configuración del servicio DHCP

Desde el **Administrador del servidor** se abre el *Asistente para agregar roles y características* y se marca el rol **Servidor DHCP**. El asistente propone añadir también las herramientas de administración del servidor DHCP, necesarias para gestionarlo, y se aceptan con **Agregar características**.

<p align="center"><img src="Imagenes/paso_22_rol_dhcp.png" alt="Instalación del rol Servidor DHCP" width="600"><br><sub><em>Figura 44. Instalación del rol Servidor DHCP</em></sub></p>

Una vez instalado el rol, en la consola DHCP se crea un nuevo ámbito IPv4 con el *Asistente para ámbito nuevo*. Primero se le da un nombre y una descripción que indica el rango que reparte.

> [!WARNING]
> **Nota:** la captura muestra el rango anterior (10.2.10.5 – 10.2.10.15). El rango se cambió a **10.2.10.100 – 10.2.10.200** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/paso_23a_ambito_nombre.png" alt="Nombre y descripción del ámbito" width="400"><br><sub><em>Figura 45. Nombre y descripción del ámbito</em></sub></p>

A continuación se define el rango de direcciones, de la **10.2.10.100** a la **10.2.10.200**, con la máscara **255.255.255.0** (/24). El rango empieza en la .100 para no solapar con las IP estáticas de Proxmox, Linux Mint, Ubuntu Server y Windows Server (.1, .2, .3 y .11).

> [!WARNING]
> **Nota:** la captura muestra el rango anterior (10.2.10.5 – 10.2.10.15). El rango se cambió a **10.2.10.100 – 10.2.10.200** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/paso_23b_ambito_rango.png" alt="Rango de direcciones del ámbito" width="400"><br><sub><em>Figura 46. Rango de direcciones del ámbito</em></sub></p>

En un **cliente virtual** configurado para obtener la IP automáticamente se ejecuta `ip a`. La salida muestra una dirección dentro del rango 10.2.10.100 – 10.2.10.200, el servidor DHCP que la ha concedido (10.2.10.11) y el resto de opciones recibidas.

```
ip a
```

> [!WARNING]
> **Nota:** la captura muestra la configuración anterior (servidor DHCP 10.2.10.4 y rango 10.2.10.5 – 10.2.10.15). Se cambió a **10.2.10.11** y **10.2.10.100 – 10.2.10.200** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/ip_a_Cliente.png" alt="ip a en el cliente virtual" width="758"><br><sub><em>Figura 47. ip a en el cliente virtual</em></sub></p>

Por último, al **cliente físico** se le asigna siempre la misma dirección mediante una **reserva** en el servidor DHCP, asociada a la dirección MAC de su tarjeta de red. El resultado de `ip a` muestra que el equipo recibe por DHCP la dirección reservada.

```
ip a
```

> [!WARNING]
> **Nota:** la captura muestra la configuración anterior (servidor DHCP 10.2.10.4 y rango 10.2.10.5 – 10.2.10.15). Se cambió a **10.2.10.11** y **10.2.10.100 – 10.2.10.200** para el funcionamiento correcto y no tenemos capturas actualizadas.

<p align="center"><img src="Imagenes/ip_a_Clientefísico.png" alt="ip a en el cliente físico" width="594"><br><sub><em>Figura 48. ip a en el cliente físico</em></sub></p>

### 4.6 Esquema de la topología

Antes de activar DHCP Snooping se define qué máquinas hay en la red y a qué puerto del switch Cisco está conectada cada una. Todas están en la VLAN 210 (`servidor_mad`, 10.2.10.0/24). El servidor Ubuntu Server físico, que hará de servidor DHCP fraudulento, se conecta al puerto 15, que se añade a la VLAN 210.

```
Switch(config)# interface GigabitEthernet 0/15
Switch(config-if)# switchport mode access
Switch(config-if)# switchport access vlan 210
```

**Máquinas y puertos**

| Puerto | VLAN | Dispositivo conectado | IP | Función | DHCP Snooping |
|:-:|:-:|:--|:--|:--|:-:|
| 11 | 210 | **Proxmox** (host) | 10.2.10.1/24 | Hipervisor. Por este puerto sale el tráfico de sus máquinas virtuales | **Trusted** |
| ↳ | 210 | **Windows Server** (VM) | 10.2.10.11/24 | Servidor DHCP legítimo | - |
| ↳ | 210 | **Cliente virtual** (VM) | 10.2.10.100 – 10.2.10.200 | Cliente DHCP | - |
| 12 | 210 | **Linux Mint** (cliente físico) | Reserva DHCP (10.2.10.100 – 10.2.10.200) | Cliente DHCP | Untrusted |
| 15 | 210 | **Ubuntu Server** (físico) | 10.2.10.3/24 | Servidor DHCP fraudulento | Untrusted |

```mermaid
%%{init: {"flowchart": {"subGraphTitleMargin": {"top": 8, "bottom": 36}}}}%%
flowchart TB
    SW["Switch Cisco (VLAN 210 · servidor_mad · 10.2.10.0/24)"]
    subgraph PVE["Proxmox VE · 10.2.10.1<br/>puente vmbr0"]
        direction TB
        W["Windows Server<br/>10.2.10.11 · DHCP"]
        C["Cliente virtual<br/>10.2.10.100 – .200 DHCP"]
        W ~~~ C
    end
    LM["Linux Mint<br/>(cliente físico)<br/>Reserva DHCP<br/>(.100 – .200)"]
    UB["Ubuntu Server<br/>(físico) · 10.2.10.3<br/>DHCP fraudulento"]
    SW ---|"Puerto 11 [TRUSTED]"| PVE
    SW ---|"Puerto 12 [UNTRUSTED]"| LM
    SW ---|"Puerto 15 [UNTRUSTED]"| UB
    classDef sw fill:#A6112E,stroke:#5E0718,color:#fff
    class SW sw
```

El servidor Windows es una máquina virtual dentro de Proxmox, así que sus respuestas DHCP entran al switch por el **puerto 11**. Por eso este es el único puerto que se marca como *trusted*. Los puertos 12 y 15 quedan como *untrusted*: el switch descartará las respuestas DHCP que entren por ellos, como las del Ubuntu Server fraudulento.

### 4.7 Servidor DHCP fraudulento en Ubuntu Server

En el Ubuntu Server físico se instala el servicio **isc-dhcp-server** y se configura un ámbito de pruebas en el archivo `/etc/dhcp/dhcpd.conf`. La configuración es incorrecta a propósito, para comprobar después qué recibe un cliente si este servidor le responde:

| Parámetro | Valor | Comentario |
|:--|:--|:--|
| Red | 10.2.10.0/24 | La misma red que los clientes |
| Rango | 10.2.10.201 – 10.2.10.220 | Fuera del rango del Windows Server, para distinguir quién ha dado la IP |
| Puerta de enlace | 10.2.20.254 | **Errónea**: pertenece a otra red |
| DNS | 8.8.8.8 | - |
| Dominio | `rogue.local` | **Erróneo**: no es nuestro dominio |

```
$ sudo nano /etc/dhcp/dhcpd.conf
$ sudo systemctl restart isc-dhcp-server
```

<p align="center"><img src="Imagenes/paso_24_config_dhcp_rogue.png" alt="Configuración del ámbito DHCP fraudulento en Ubuntu Server" width="400"><br><sub><em>Figura 49. Configuración del ámbito DHCP fraudulento en Ubuntu Server</em></sub></p>

### 4.8 Configuración de DHCP Snooping en el switch Cisco

Se accede al switch por Telnet y se activa DHCP Snooping de forma global y para la VLAN 210. Se desactiva la inserción de la opción 82, ya que el servidor Windows no la necesita y podría rechazar las peticiones. Después se marca como *trusted* únicamente la interfaz `GigabitEthernet 0/11`, que es el puerto del host Proxmox por el que entran las respuestas del Windows Server. El resto de puertos se quedan como *untrusted*, que es el valor por defecto, así que no hay que configurarlos. Por último, se guarda la configuración.

```
Switch(config)# ip dhcp snooping
Switch(config)# ip dhcp snooping vlan 210
Switch(config)# no ip dhcp snooping information option
Switch(config)# interface GigabitEthernet 0/11
Switch(config-if)# ip dhcp snooping trust
Switch(config-if)# end
Switch# write memory
```

<p align="center"><img src="Imagenes/paso_25_config_snooping.png" alt="Activación de DHCP Snooping y puerto trusted" width="400"><br><sub><em>Figura 50. Activación de DHCP Snooping y puerto trusted</em></sub></p>

### 4.9 Verificación de DHCP Snooping

Se ejecuta `show ip dhcp snooping`. La salida confirma que DHCP Snooping está activado y operativo en la VLAN 210, que la opción 82 está desactivada y que la única interfaz *trusted* es `GigabitEthernet0/11`. Como el resto de puertos no aparecen en la lista, son *untrusted*.

```
Switch# show ip dhcp snooping
```

<p align="center"><img src="Imagenes/paso_26_show_dhcp_snooping.png" alt="Resultado de show ip dhcp snooping" width="400"><br><sub><em>Figura 51. Resultado de show ip dhcp snooping</em></sub></p>

Con `show ip dhcp snooping statistics` se ven los paquetes DHCP que ha procesado el switch: 43 reenviados y 12 descartados.

```
Switch# show ip dhcp snooping statistics
```

<p align="center"><img src="Imagenes/paso_27_snooping_statistics.jpg" alt="Resultado de show ip dhcp snooping statistics" width="820"><br><sub><em>Figura 52. Resultado de show ip dhcp snooping statistics</em></sub></p>

### 4.10 Pruebas desde los clientes

**Antes de activar DHCP Snooping**

Con el Ubuntu Server fraudulento encendido y sin protección en el switch, los clientes reciben la configuración del servidor no autorizado. En la máquina virtual **ubuntuSRV** se ejecuta `ip a` y se ve que ha recibido la **10.2.10.202**, del rango del servidor fraudulento.

```
ip a
```

<p align="center"><img src="Imagenes/paso_28a_ip_ubuntusrv_rogue.jpg" alt="ip a en ubuntuSRV: IP del servidor fraudulento" width="400"><br><sub><em>Figura 53. ip a en ubuntuSRV: IP del servidor fraudulento</em></sub></p>

Lo mismo ocurre en la máquina virtual **Linux Mint**, que recibe la **10.2.10.201**.

<p align="center"><img src="Imagenes/paso_28b_ip_mint_rogue.jpg" alt="ip a en Linux Mint: IP del servidor fraudulento" width="400"><br><sub><em>Figura 54. ip a en Linux Mint: IP del servidor fraudulento</em></sub></p>

En el servidor fraudulento, el archivo `/var/lib/dhcp/dhcpd.leases` confirma que ha concedido las dos direcciones: la .201 a `mintmadrid` y la .202 a `srv-ubuntu`, con las mismas MAC que muestran los clientes.

```
$ cat /var/lib/dhcp/dhcpd.leases
```

<p align="center"><img src="Imagenes/paso_28c_leases_rogue.png" alt="Concesiones del servidor DHCP fraudulento" width="400"><br><sub><em>Figura 55. Concesiones del servidor DHCP fraudulento</em></sub></p>

**Después de activar DHCP Snooping**

Una vez activado DHCP Snooping, se vuelve a pedir la IP en los clientes. **ubuntuSRV** recibe ahora la **10.2.10.101**, del rango del Windows Server (.100 – .200), con una concesión de 8 días (691199 s), que es la duración por defecto del DHCP de Windows. Linux Mint todavía muestra la .201 porque la concesión anterior del servidor fraudulento aún no había caducado.

```
ip a
```

<p align="center"><img src="Imagenes/paso_29_ip_clientes_snooping.png" alt="ip a en los clientes tras activar DHCP Snooping" width="600"><br><sub><em>Figura 56. ip a en los clientes tras activar DHCP Snooping</em></sub></p>

El switch descarta las respuestas DHCP que llegan por los puertos *untrusted*, así que el servidor fraudulento ya no puede dar configuración a los clientes, mientras que las respuestas del Windows Server, que entran por el puerto 11 (*trusted*), siguen llegando.

<p align="right"><a href="#índice">⬆️ Volver al índice</a></p>

<img src="../../assets/divider.svg" width="100%" alt="">

# Práctica 5. Conectividad a Internet de la infraestructura

Hasta ahora los equipos de la sede de Madrid se comunicaban entre ellos, pero no tenían salida a Internet. En esta práctica se configura el enrutamiento entre el switch de capa 3 y el router, la puerta de enlace y los DNS de los servidores, y el servidor DHCP para que los clientes reciban todo lo necesario para salir a Internet.

### 5.1 Análisis de la red actual

Antes de tocar nada se revisa cómo está montada la red y por dónde tiene que salir el tráfico. El switch Cisco 3560 (`SW-BIL-3560`) es de capa 3, así que hace de puerta de enlace de cada VLAN y envía el tráfico de Internet al router, que a su vez lo envía a la red del centro.

**Dispositivos de red**

| Dispositivo | Interfaz / red | IP | Función |
|:--|:--|:--|:--|
| **Switch Cisco 3560** | VLAN 210 (`servidor_mad`) | 10.2.10.254/24 | Puerta de enlace de la VLAN 210 |
| | VLAN 299 (`gestion_mad`) | 10.2.99.254/24 | Puerta de enlace de la VLAN 299 |
| | Enlace con el router | 172.16.2.2 | Salida hacia el router |
| **Router Cisco** | Enlace con el switch | 172.16.2.1 | Entrada desde la sede |
| | GigabitEthernet0/2 | 10.2.1.150/24 | Conexión con la red del centro |
| **Red del centro** | - | 10.2.1.254 | Salida a Internet |
| **DNS del centro** | - | 10.239.3.7 y 10.239.3.8 | Resolución de nombres |

**Equipos y asignación de IP**

| Equipo | VLAN | IP | Asignación |
|:--|:-:|:--|:--|
| **Proxmox** (host) | 210 | 10.2.10.1/24 | Estática |
| **Windows Server** | 210 | 10.2.10.11/24 | Estática (es el servidor DHCP) |
| **ubuntuSRV** (`srv-ubuntu`) | 210 | 10.2.10.101 | DHCP |
| **Linux Mint** VM (`mintmadrid`) | 210 | 10.2.10.103 | DHCP |
| **Linux Mint** físico (`madrid-All-Series`) | 299 | 10.2.99.10 | Reserva DHCP |

```mermaid
%%{init: {"flowchart": {"subGraphTitleMargin": {"top": 8, "bottom": 36}}}}%%
flowchart TB
    INET(("Internet"))
    GW["Red del centro<br/>10.2.1.254"]
    R["Router Cisco<br/>Gi0/2 10.2.1.150 · 172.16.2.1"]
    SW["Switch Cisco 3560 (capa 3)<br/>172.16.2.2"]
    V210["VLAN 210 · 10.2.10.0/24<br/>Puerta de enlace 10.2.10.254<br/>Proxmox · Windows Server · VMs"]
    V299["VLAN 299 · 10.2.99.0/24<br/>Puerta de enlace 10.2.99.254<br/>Cliente físico"]
    INET --- GW --- R --- SW
    SW --- V210
    SW --- V299
    classDef sw fill:#A6112E,stroke:#5E0718,color:#fff
    class SW sw
```

El camino de salida es: equipo → su puerta de enlace en el switch → router (172.16.2.1) → 10.2.1.254 → Internet. Para que funcione hacen falta dos cosas: que cada equipo tenga bien puesta su puerta de enlace y sus DNS, y que el router sepa que las redes 10.2.x.0 están detrás del switch, porque si no, no sabe devolver las respuestas.

### 5.2 Configuración del enrutamiento

En el router se añaden rutas estáticas hacia las cuatro redes de la sede (VLAN 210, 220, 230 y 299), todas a través del switch (172.16.2.2).

```
Router(config)# ip route 10.2.10.0 255.255.255.0 172.16.2.2
Router(config)# ip route 10.2.20.0 255.255.255.0 172.16.2.2
Router(config)# ip route 10.2.30.0 255.255.255.0 172.16.2.2
Router(config)# ip route 10.2.99.0 255.255.255.0 172.16.2.2
```

<p align="center"><img src="Imagenes/p5_01_rutas_router.png" alt="Rutas estáticas en el router" width="600"><br><sub><em>Figura 57. Rutas estáticas en el router</em></sub></p>

Con `show ip route` se comprueba la tabla de rutas del router. La ruta por defecto (*gateway of last resort*) es la 10.2.1.254, por donde sale a Internet; la red 10.2.1.0/24 está conectada directamente a la `GigabitEthernet0/2`, y las redes 10.2.10.0, 10.2.20.0, 10.2.30.0 y 10.2.99.0 aparecen como rutas estáticas (`S`) a través de 172.16.2.2.

```
Router# show ip route
```

<p align="center"><img src="Imagenes/p5_02_show_ip_route_router.png" alt="Tabla de rutas del router" width="600"><br><sub><em>Figura 58. Tabla de rutas del router</em></sub></p>

Para comprobar el enlace entre el switch y el router, se entra al switch por Telnet (10.2.99.254) y se hace `ping` al router indicando como origen la IP de la VLAN 299. Así se comprueba no solo que el router responde, sino también que sabe devolver el tráfico a la red interna. Responde 5 de 5.

```
SW-BIL-3560# ping 172.16.2.1 source 10.2.99.254
```

<p align="center"><img src="Imagenes/p5_03_ping_switch_router.png" alt="Ping del switch al router" width="600"><br><sub><em>Figura 59. Ping del switch al router con origen 10.2.99.254</em></sub></p>

### 5.3 Puerta de enlace y DNS de los servidores

Los servidores tienen IP fija, así que la puerta de enlace y los DNS se configuran a mano.

**Proxmox.** En el archivo `/etc/network/interfaces` se añade al puente `vmbr0` la puerta de enlace 10.2.10.254, que es la IP del switch en la VLAN 210.

```
$ nano /etc/network/interfaces
```

<p align="center"><img src="Imagenes/p5_04_interfaces_proxmox.png" alt="Configuración de vmbr0 en Proxmox" width="600"><br><sub><em>Figura 60. Configuración de vmbr0 en Proxmox</em></sub></p>

Después se pone el DNS del centro en `/etc/resolv.conf`, se aplican los cambios con `ifreload -a` y se comprueba con `ip a show vmbr0` que la interfaz sigue con la 10.2.10.1/24.

```
# echo "nameserver 10.239.3.7" > /etc/resolv.conf
# ifreload -a
# ip a show vmbr0
```

<p align="center"><img src="Imagenes/p5_05_dns_proxmox.png" alt="DNS y estado de vmbr0 en Proxmox" width="600"><br><sub><em>Figura 61. DNS y estado de vmbr0 en Proxmox</em></sub></p>

**Windows Server.** En las propiedades de TCP/IPv4 se mantiene la IP 10.2.10.11 con máscara 255.255.255.0, se pone como puerta de enlace la 10.2.10.254 y como DNS los del centro, 10.239.3.7 (preferido) y 10.239.3.8 (alternativo), en lugar del 8.8.8.8 que tenía antes.

<p align="center"><img src="Imagenes/p5_07_ip_windows_server.png" alt="Configuración TCP/IPv4 de Windows Server" width="400"><br><sub><em>Figura 62. Configuración TCP/IPv4 de Windows Server</em></sub></p>

### 5.4 Configuración del servidor DHCP

**Ámbito de la VLAN 210**

Se crea el ámbito para la red 10.2.10.0/24 con el rango 10.2.10.100 – 10.2.10.200 y máscara 255.255.255.0 (/24).

<p align="center"><img src="Imagenes/p5_08_ambito_210_rango.png" alt="Rango del ámbito de la VLAN 210" width="400"><br><sub><em>Figura 63. Rango del ámbito de la VLAN 210</em></sub></p>

Dentro del rango se excluye el intervalo 10.2.10.105 – 10.2.10.110, de modo que el servidor no repartirá esas direcciones.

<p align="center"><img src="Imagenes/p5_09_ambito_210_exclusiones.png" alt="Exclusiones del ámbito de la VLAN 210" width="400"><br><sub><em>Figura 64. Exclusiones del ámbito de la VLAN 210</em></sub></p>

Como servidores DNS se añaden los del centro, 10.239.3.7 y 10.239.3.8, para que los clientes puedan resolver nombres.

<p align="center"><img src="Imagenes/p5_10_ambito_210_dns.png" alt="Servidores DNS del ámbito de la VLAN 210" width="400"><br><sub><em>Figura 65. Servidores DNS del ámbito de la VLAN 210</em></sub></p>

**Retransmisión DHCP hacia la VLAN 299**

El cliente físico está en la VLAN 299, pero el servidor DHCP está en la VLAN 210. Las peticiones DHCP son *broadcast* y no pasan de una VLAN a otra, así que en la interfaz de la VLAN 299 del switch se configura `ip helper-address` con la IP del Windows Server. Así el switch recoge esas peticiones y se las reenvía al servidor.

```
SW-BIL-3560(config)# interface vlan 299
SW-BIL-3560(config-if)# ip helper-address 10.2.10.11
SW-BIL-3560(config-if)# end
```

<p align="center"><img src="Imagenes/p5_11_helper_address.png" alt="ip helper-address en la VLAN 299" width="400"><br><sub><em>Figura 66. ip helper-address en la VLAN 299</em></sub></p>

**Ámbito de la VLAN 299**

Con el primer ámbito ya activo (*DHCP2.0*), se crea un segundo ámbito para la red 10.2.99.0/24 con el rango 10.2.99.2 – 10.2.99.30 y máscara /24.

<p align="center"><img src="Imagenes/p5_13_ambito_299_rango.png" alt="Rango del ámbito de la VLAN 299" width="400"><br><sub><em>Figura 67. Rango del ámbito de la VLAN 299</em></sub></p>

Como puerta de enlace se reparte la 10.2.99.254, la IP del switch en esta VLAN.

<p align="center"><img src="Imagenes/p5_14_ambito_299_puerta_enlace.png" alt="Puerta de enlace del ámbito de la VLAN 299" width="400"><br><sub><em>Figura 68. Puerta de enlace del ámbito de la VLAN 299</em></sub></p>

Y como DNS, igual que en el otro ámbito, la 10.239.3.7 y la 10.239.3.8.

<p align="center"><img src="Imagenes/p5_15_ambito_299_dns.png" alt="Servidores DNS del ámbito de la VLAN 299" width="400"><br><sub><em>Figura 69. Servidores DNS del ámbito de la VLAN 299</em></sub></p>

**Reserva para el cliente físico**

Para que el cliente físico tenga siempre la misma IP, se crea una reserva con la dirección **10.2.99.10** asociada a la MAC de su tarjeta de red (`7824af3cc4ea`).

<p align="center"><img src="Imagenes/p5_12b_reserva_cliente_fisico.png" alt="Reserva para el cliente físico" width="400"><br><sub><em>Figura 70. Reserva para el cliente físico</em></sub></p>

En las concesiones del ámbito de la VLAN 299 aparece la 10.2.99.10 asignada al equipo `madrid-All-Series` como *Reserva (activa)*, con la misma MAC.

<p align="center"><img src="Imagenes/p5_16_concesion_reserva.png" alt="Concesión de la reserva del cliente físico" width="400"><br><sub><em>Figura 71. Concesión de la reserva del cliente físico</em></sub></p>

**Concesiones de la VLAN 210**

En las concesiones del ámbito de la VLAN 210 se ve que los clientes ya han recibido su IP del Windows Server: la 10.2.10.101 para `srv-ubuntu`, la 10.2.10.102 para `madridsrv` y la 10.2.10.103 para `mintmadrid`, además de la 10.2.10.100. Todas caducan el 12/12/2026, es decir, a los 8 días, que es la duración por defecto.

<p align="center"><img src="Imagenes/p5_17_concesiones_210.png" alt="Concesiones del ámbito de la VLAN 210" width="400"><br><sub><em>Figura 72. Concesiones del ámbito de la VLAN 210</em></sub></p>

### 5.5 Verificación de la conectividad

Desde Proxmox se hace `ping` a la puerta de enlace 10.2.10.254, que responde sin pérdida de paquetes. Después se lanza `curl -I http://marca.es`, que devuelve la cabecera `HTTP/1.1 301 Moved Permanently` del servidor web. Esto demuestra dos cosas a la vez: que el DNS resuelve el nombre y que el equipo llega a un servidor de Internet.

```
# ping 10.2.10.254
# curl -I http://marca.es
```

<p align="center"><img src="Imagenes/p5_06_ping_curl_proxmox.png" alt="Ping a la puerta de enlace y acceso web desde Proxmox" width="600"><br><sub><em>Figura 73. Ping a la puerta de enlace y acceso web desde Proxmox</em></sub></p>

### 5.6 Diagnóstico y resolución de incidencias

Durante la práctica han aparecido estas incidencias:

| Incidencia | Causa | Solución |
|:--|:--|:--|
| Proxmox no tenía salida a Internet ni resolvía nombres | `vmbr0` no tenía puerta de enlace y no había DNS configurado | Se añade `gateway 10.2.10.254` en `/etc/network/interfaces` y `nameserver 10.239.3.7` en `/etc/resolv.conf` |
| El router no sabía llegar a las redes de la sede | No tenía rutas hacia las redes 10.2.x.0 | Se añaden rutas estáticas a través del switch (172.16.2.2) |
| Los clientes de la VLAN 299 no llegan al servidor DHCP | Las peticiones DHCP son *broadcast* y no pasan a la VLAN 210 | `ip helper-address 10.2.10.11` en la interfaz VLAN 299 del switch |
| `Invalid input detected` en el router y en el switch | Comandos mal escritos (`ip rout10.2.10.0`, `10.2.99.0.0`, `inteface vlan 299`) | Se vuelven a escribir correctamente |
| `curl: (6) Could not resolve host: http` | Faltaban los dos puntos en la URL (`http//marca.es`), no era un fallo del DNS | Se repite con `http://marca.es` y responde |
| Reserva del cliente físico | En el primer intento la MAC se escribió con dos puntos (`78:24:af:3c:c4:ea`) | Se escribe sin separadores (`7824af3cc4ea`), que es como la guarda Windows |

<p align="center"><img src="Imagenes/p5_12a_reserva_intento.png" alt="Primer intento de la reserva con la MAC separada por dos puntos" width="400"><br><sub><em>Figura 74. Primer intento de la reserva con la MAC separada por dos puntos</em></sub></p>

<p align="right"><a href="#índice">⬆️ Volver al índice</a></p>

<img src="../../assets/divider.svg" width="100%" alt="">

<img src="../../assets/footer.svg" width="100%" alt="">
