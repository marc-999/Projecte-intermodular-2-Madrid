## Bitácora Personal: Javi Ferri (Semana 1)

**Fecha:** [2026-09-18]

- **a. Objetivo del día:**
  - Colaborar en la creación y puesta en marcha del grupo de proyecto.
  - Asumir el rol de Técnico 2 y participar activamente en la elaboración del archivo README.

- **b. Qué se ha hecho:**
  - He participado en la configuración inicial del equipo de trabajo.
  - Se han asignado los roles del grupo, estableciendo mis funciones como Técnico 2.
  - He colaborado en la redacción y creación del README del proyecto.

- **c. Qué se ha podido conseguir:**
  - El grupo de proyecto se ha formado correctamente.
  - Los roles están definidos, quedando asignado mi rol de Técnico 2.
  - El archivo README se ha redactado y creado con éxito.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se cumplieron todas las metas planificadas para esta sesión.

---

## Bitácora Personal: Javi Ferri (Semana 2)

**Fecha:** [2026-09-25]

- **a. Objetivo del día:**
  - Ayudar en la instalación del cliente de Ubuntu en el ordenador.
  - Participar en la instalación y configuración de Putty para la apertura de puertos del switch y su conexión por telnet.
  - Colaborar en la ejecución de la configuración del switch.
  - Verificar que los cambios se guarden de forma correcta y comprobar la conectividad con el switch sin la necesidad de Putty.

- **b. Qué se ha hecho:**
  - He colaborado en la instalación del cliente de Ubuntu.
  - He ayudado en el proceso de instalación y configuración de Putty para abrir los puertos del switch y conectar por telnet.
  - He tomado parte en las tareas técnicas de configuración del switch.

- **c. Qué se ha podido conseguir:**
  - El cliente de Ubuntu está instalado en el equipo.
  - Putty se ha instalado y configurado de manera adecuada.
  - Se ha configurado el switch y verificado el funcionamiento de la conexión por telnet.

- **d. Qué NO se ha podido conseguir y por qué:**
  - No se ha podido concluir por completo la configuración del switch debido a la ausencia del cable SERIAL necesario en el taller.

---

## Bitácora Personal: Javi Ferri (Semana 3)

**Fecha:** [2026-10-23]

- **a. Objetivo del día:**
  - Colaborar en la asignación de los nombres correspondientes a cada VLAN.
  - Participar en la configuración de las interfaces del switch Cisco en modo acceso, asignándoles su respectiva VLAN.
  - Apoyar en la repetición del proceso para el resto de VLAN del proyecto.
  - Ayudar a verificar la configuración mediante el comando `show vlan brief` para detectar y solventar posibles errores.

- **b. Qué se ha hecho:**
  - He colaborado en la asignación de nombres a las VLAN y en la configuración de las interfaces en modo acceso (por ejemplo, ayudando en la interfaz GigabitEthernet 0/12 para la VLAN 210).
  - He participado en la aplicación de este procedimiento para el resto de las VLAN.
  - He colaborado en la revisión del comando `show vlan brief`, localizando errores y ayudando a corregirlos.

- **c. Qué se ha podido conseguir:**
  - Las VLAN y sus interfaces en modo acceso han quedado configuradas correctamente.
  - Se ha comprobado y validado la configuración tras solucionar las incidencias detectadas con `show vlan brief`.
  - Se han alcanzado todos los objetivos técnicos marcados para la sesión.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, se ha logrado finalizar todo el trabajo técnico previsto sin inconvenientes.

---

## Bitácora Personal: Javi Ferri (Semana 4)

**Fecha:** [2026-11-06]

- **a. Objetivo del día:**
  - Colaborar en la comprobación de conectividad entre el cliente y el servidor mediante `ping`.
  - Participar en el acceso a la interfaz web de Proxmox, la carga de la imagen ISO y la creación de la máquina virtual Ubuntu Server.
  - Ayudar en el particionado del servidor según el enunciado (Tarea 1) y en la instalación del cliente Linux Mint.
  - Colaborar en las comprobaciones del almacenamiento de ambos equipos.

- **b. Qué se ha hecho:**
  - He colaborado en la comprobación de conectividad con `ping` entre el cliente y el servidor.
  - He participado en el acceso a Proxmox desde el navegador y en la carga de la ISO en el almacenamiento del nodo.
  - He ayudado a crear la máquina virtual Ubuntu Server (arranque UEFI, 2 núcleos, 4096 MiB de memoria) y a repartir los discos: `/boot/efi` y `/boot` en el primero, `/` en el segundo, `/home` en el tercero y swap en el cuarto.
  - He colaborado en la configuración del nombre del servidor y del usuario.
  - He participado en las comprobaciones desde la terminal (`ls /sys`, `df -h` y el contenido de `/etc/fstab`).
  - He ayudado a crear la máquina virtual del cliente Linux Mint con sus tres discos, a particionarla y a crear el usuario, y he repetido las comprobaciones con `lsblk` y `/etc/fstab`.

- **c. Qué se ha podido conseguir:**
  - Conectividad correcta entre cliente y servidor.
  - Acceso a Proxmox por navegador y carga de la ISO completada.
  - Servidor Ubuntu instalado con las particiones planificadas, que se confirman con `df -h` y `/etc/fstab`.
  - Cliente Linux Mint instalado y particionado, con sus comprobaciones realizadas.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Javi Ferri (Semana 5)

**Fecha:** [2026-11-13]

- **a. Objetivo del día:**
  - Colaborar en la planificación inicial de la Práctica 4 (Windows Server 2025), antes de instalar el sistema operativo.
  - Participar en la definición de los recursos de la máquina virtual, el esquema de discos y volúmenes y la configuración de red del servidor.
  - Ayudar a elegir el nombre del servidor y del dominio.

- **b. Qué se ha hecho:**
  - He colaborado en la definición de las características de la máquina virtual: arranque UEFI, 2 vCPU, 8 GB de RAM, cuatro discos (60, 50, 50 y 20 GB) y adaptador de red en modo puente.
  - He participado en el esquema de discos y volúmenes: C: para el sistema, D: para los recursos compartidos, E: para los datos departamentales y F: para las copias de seguridad.
  - He ayudado a definir la red del servidor (VLAN 210, IP estática 10.2.10.11 y DNS 8.8.8.8) y el reparto de direcciones para el futuro ámbito DHCP.
  - He colaborado en la elección del nombre del servidor (`WS2025-ASIX02`) y del dominio (`madrid.local`).
  - He participado en el esquema de la topología, con las máquinas y los puertos del switch: Proxmox en el 11, Linux Mint en el 12 y Ubuntu Server en el 15.

- **c. Qué se ha podido conseguir:**
  - Planificación técnica de la infraestructura completada antes de empezar la instalación.
  - Esquema de la topología definido, con las máquinas y los puertos del switch.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Javi Ferri (Semana 6)

**Fecha:** [2026-11-27]

- **a. Objetivo del día:**
  - Colaborar en la instalación de Windows Server 2025 en modo UEFI/GPT y en la configuración de sus discos y de su red.
  - Participar en la instalación y configuración del servicio DHCP.
  - Ayudar en el despliegue del servidor DHCP fraudulento en Ubuntu Server y en la configuración de DHCP Snooping en el switch Cisco.

- **b. Qué se ha hecho:**
  - He colaborado en la instalación de Windows Server 2025 (arranque UEFI, tabla GPT y particiones EFI y MSR) y en el cambio del nombre del equipo a `WS2025-ASIX02`.
  - He participado en la creación de los volúmenes NTFS D: (Corporatiu), E: (Departaments) y F: (Backup) desde Administración de discos.
  - He ayudado a configurar la red del servidor (IP estática 10.2.10.11 y DNS 8.8.8.8) y a comprobar la conectividad con `ping` al host Proxmox y al cliente Linux Mint.
  - He participado en la instalación del rol Servidor DHCP, en la creación del ámbito (10.2.10.100 - 10.2.10.200) y en la reserva de IP para el cliente físico.
  - He colaborado en la configuración del servidor DHCP fraudulento en Ubuntu Server (`isc-dhcp-server`, con rango, puerta de enlace y dominio erróneos a propósito).
  - He ayudado a configurar DHCP Snooping por Telnet en el switch Cisco (activación global y en la VLAN 210, y `GigabitEthernet 0/11` como única interfaz *trusted*) y a verificarlo con `show ip dhcp snooping` y `show ip dhcp snooping statistics`.
  - He participado en las pruebas desde los clientes antes y después de activar la protección.

- **c. Qué se ha podido conseguir:**
  - Windows Server 2025 instalado y operativo en UEFI/GPT, con el nombre `WS2025-ASIX02`.
  - Discos configurados y accesibles (D:, E: y F:).
  - Servicio DHCP funcionando, con los clientes recibiendo su IP automáticamente.
  - Servidor DHCP fraudulento bloqueado: tras activar DHCP Snooping, el cliente recibe la configuración del Windows Server.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Javi Ferri (Semana 7)

**Fecha:** [2026-12-04]

- **a. Objetivo del día:**
  - Añadir la puerta de enlace al Windows Server y al host Proxmox.
  - Configurar en el servidor DHCP las opciones de ámbito y las reservas de los servidores.
  - Deshabilitar el servidor DHCP fraudulento del Ubuntu Server físico y pasarlo a DHCP.
  - Renovar la configuración IP de los clientes y comprobar su acceso a Internet.

- **b. Qué se ha hecho:**
  - _Pendiente de completar al terminar la sesión._

- **c. Qué se ha podido conseguir:**
  - _Pendiente de completar al terminar la sesión._

- **d. Qué NO se ha podido conseguir y por qué:**
  - _Pendiente de completar al terminar la sesión._
