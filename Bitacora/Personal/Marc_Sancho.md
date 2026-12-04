## Bitácora Personal: Marc Sancho (Semana 1)

**Fecha:** [2026-09-18]

- **a. Objetivo del día:**
  - Participar en la creación y organización del grupo de proyecto.
  - Asumir el rol de Técnico 1 y colaborar en la creación del archivo README.

- **b. Qué se ha hecho:**
  - He colaborado en la formación y estructuración inicial del grupo de proyecto.
  - Se han asignado los roles técnicos correspondientes, estableciendo mis responsabilidades como Técnico 1.
  - He participado activamente en la redacción y creación del README del proyecto.

- **c. Qué se ha podido conseguir:**
  - El grupo de proyecto se ha establecido correctamente.
  - Los roles están definidos y mi rol de Técnico 1 ha quedado asignado.
  - El archivo README se ha creado con éxito.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, se han completado todas las metas establecidas para esta sesión sin contratiempos.

---

## Bitácora Personal: Marc Sancho (Semana 2)

**Fecha:** [2026-09-25]

- **a. Objetivo del día:**
  - Realizar la instalación del cliente de Ubuntu en el ordenador.
  - Instalar y configurar Putty para la apertura de puertos del switch y establecer la conexión por telnet.
  - Llevar a cabo la configuración técnica del switch.
  - Comprobar que los cambios se guarden de manera correcta y verificar la posibilidad de conectarse al switch sin Putty.

- **b. Qué se ha hecho:**
  - He ejecutado la instalación del cliente de Ubuntu en el ordenador.
  - He llevado a cabo la instalación y configuración de Putty para abrir los puertos del switch y conectarme por telnet.
  - He participado directamente en la configuración técnica del switch.

- **c. Qué se ha podido conseguir:**
  - El cliente de Ubuntu está instalado en el ordenador.
  - Putty se ha instalado y configurado de forma correcta.
  - Se ha configurado el switch y se ha comprobado el funcionamiento de la conexión por telnet.

- **d. Qué NO se ha podido conseguir y por qué:**
  - No se ha podido completar por completo la configuración del switch debido a la falta del cable SERIAL necesario en el taller.

---

## Bitácora Personal: Marc Sancho (Semana 3)

**Fecha:** [2026-10-23]

- **a. Objetivo del día:**
  - Asignar los nombres correspondientes a cada una de las VLAN.
  - Configurar las interfaces del switch Cisco en modo acceso y asignarles su VLAN correspondiente.
  - Repetir el procedimiento técnico con el resto de las VLAN.
  - Validar la configuración ejecutando el comando `show vlan brief` para detectar y corregir posibles fallos.

- **b. Qué se ha hecho:**
  - He asignado los nombres técnicos a las VLAN y configurado las interfaces en modo acceso (por ejemplo, la interfaz GigabitEthernet 0/12 en la VLAN 210).
  - He aplicado este mismo proceso de configuración al resto de las VLAN.
  - He comprobado la configuración con el comando `show vlan brief`, localizando y corrigiendo los errores surgidos durante el proceso.

- **c. Qué se ha podido conseguir:**
  - Las VLAN y sus respectivas interfaces de acceso se han configurado satisfactoriamente.
  - Se ha verificado y validado la configuración tras solucionar las incidencias detectadas con `show vlan brief`.
  - Se han alcanzado todos los objetivos técnicos previstos para esta sesión.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, se ha logrado finalizar todo el trabajo técnico planeado sin bloqueos.

---

## Bitácora Personal: Marc Sancho (Semana 4)

**Fecha:** [2026-11-06]

- **a. Objetivo del día:**
  - Realizar la comprobación de conectividad entre el cliente y el servidor mediante `ping`.
  - Acceder a la interfaz web de Proxmox, cargar la imagen ISO y crear la máquina virtual Ubuntu Server.
  - Llevar a cabo el particionado del servidor según el enunciado (Tarea 1) y la instalación del cliente Linux Mint.
  - Comprobar el almacenamiento de ambos equipos desde la terminal.

- **b. Qué se ha hecho:**
  - He realizado la comprobación de conectividad con `ping` entre el cliente y el servidor.
  - He accedido a Proxmox desde el navegador y he cargado la ISO en el almacenamiento del nodo.
  - He creado la máquina virtual Ubuntu Server (arranque UEFI, 2 núcleos, 4096 MiB de memoria) y he repartido los discos durante la instalación: `/boot/efi` y `/boot` en el primero, `/` en el segundo, `/home` en el tercero y swap en el cuarto.
  - He configurado el nombre del servidor y el usuario.
  - He ejecutado las comprobaciones desde la terminal (`ls /sys`, `df -h` y el contenido de `/etc/fstab`).
  - He creado la máquina virtual del cliente Linux Mint con sus tres discos, he hecho su particionado y he creado el usuario, y he repetido las comprobaciones con `lsblk` y `/etc/fstab`.

- **c. Qué se ha podido conseguir:**
  - Conectividad correcta entre cliente y servidor.
  - Acceso a Proxmox por navegador y carga de la ISO completada.
  - Servidor Ubuntu instalado con las particiones planificadas, que se confirman con `df -h` y `/etc/fstab`.
  - Cliente Linux Mint instalado y particionado, con sus comprobaciones realizadas.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Marc Sancho (Semana 5)

**Fecha:** [2026-11-13]

- **a. Objetivo del día:**
  - Realizar la planificación técnica inicial de la Práctica 4 (Windows Server 2025), antes de instalar el sistema operativo.
  - Definir los recursos de la máquina virtual, el esquema de discos y volúmenes y la configuración de red del servidor.
  - Determinar el nombre del servidor y del dominio.

- **b. Qué se ha hecho:**
  - He definido las características de la máquina virtual: arranque UEFI, 2 vCPU, 8 GB de RAM, cuatro discos (60, 50, 50 y 20 GB) y adaptador de red en modo puente.
  - He diseñado el esquema de discos y volúmenes: C: para el sistema, D: para los recursos compartidos, E: para los datos departamentales y F: para las copias de seguridad.
  - He planificado la red del servidor (VLAN 210, IP estática 10.2.10.11 y DNS 8.8.8.8) y el reparto de direcciones para el futuro ámbito DHCP.
  - He propuesto el nombre del servidor (`WS2025-ASIX02`) y del dominio (`madrid.local`).
  - He definido el esquema de la topología, con las máquinas y los puertos del switch: Proxmox en el 11, Linux Mint en el 12 y Ubuntu Server en el 15.

- **c. Qué se ha podido conseguir:**
  - Planificación técnica de la infraestructura completada antes de empezar la instalación.
  - Esquema de la topología definido, con las máquinas y los puertos del switch.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Marc Sancho (Semana 6)

**Fecha:** [2026-11-27]

- **a. Objetivo del día:**
  - Instalar Windows Server 2025 en modo UEFI/GPT y configurar sus discos y su red.
  - Instalar y configurar el servicio DHCP.
  - Desplegar el servidor DHCP fraudulento en Ubuntu Server y configurar DHCP Snooping en el switch Cisco para bloquearlo.

- **b. Qué se ha hecho:**
  - He instalado Windows Server 2025 (arranque UEFI, tabla GPT y particiones EFI y MSR) y he cambiado el nombre del equipo a `WS2025-ASIX02`.
  - He inicializado los discos secundarios en GPT y he creado los volúmenes NTFS D: (Corporatiu), E: (Departaments) y F: (Backup) desde Administración de discos.
  - He configurado la red del servidor (IP estática 10.2.10.11 y DNS 8.8.8.8) y he comprobado la conectividad con `ping` al host Proxmox y al cliente Linux Mint.
  - He instalado el rol Servidor DHCP, he creado el ámbito (10.2.10.100 - 10.2.10.200) y he configurado la reserva de IP para el cliente físico.
  - He instalado y configurado `isc-dhcp-server` en el Ubuntu Server como servidor DHCP fraudulento, con rango, puerta de enlace y dominio erróneos a propósito.
  - He configurado DHCP Snooping por Telnet en el switch Cisco (activación global y en la VLAN 210, y `GigabitEthernet 0/11` como única interfaz *trusted*) y lo he verificado con `show ip dhcp snooping` y `show ip dhcp snooping statistics`.
  - He realizado las pruebas desde los clientes antes y después de activar la protección.

- **c. Qué se ha podido conseguir:**
  - Windows Server 2025 instalado y operativo en UEFI/GPT, con el nombre `WS2025-ASIX02`.
  - Discos configurados y accesibles (D:, E: y F:).
  - Servicio DHCP funcionando, con los clientes recibiendo su IP automáticamente.
  - Servidor DHCP fraudulento bloqueado: tras activar DHCP Snooping, el cliente recibe la configuración del Windows Server.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Marc Sancho (Semana 7)

**Fecha:** [2026-12-04]

- **a. Objetivo del día:**
  - Configurar el enrutamiento en el switch Cisco de capa 3: `ip routing`, interfaz `Vlan210`, puerto hacia el router y ruta por defecto.
  - Comprobar en el router la ruta de vuelta hacia la red del grupo y el NAT.
  - Verificar la tabla de rutas del switch y la salida a Internet con `show ip route`, `ping` y `traceroute`.
  - Diagnosticar y resolver las incidencias de enrutamiento.

- **b. Qué se ha hecho:**
  - _Pendiente de completar al terminar la sesión._

- **c. Qué se ha podido conseguir:**
  - _Pendiente de completar al terminar la sesión._

- **d. Qué NO se ha podido conseguir y por qué:**
  - _Pendiente de completar al terminar la sesión._
