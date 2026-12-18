## Bitácora Personal: Amin (Semana 1)

**Fecha:** [2026-09-18]

- **a. Objetivo del día:**
  - Colaborar en la constitución y organización inicial del grupo de proyecto.
  - Asumir el rol de segundo secretario y participar en la elaboración y documentación del archivo README.

- **b. Qué se ha hecho:**
  - He participado en la creación del grupo de trabajo y en la organización general.
  - Se han asignado los roles del equipo, estableciendo mis responsabilidades como segundo secretario.
  - He colaborado activamente en la redacción y creación del README del proyecto.

- **c. Qué se ha podido conseguir:**
  - El grupo de proyecto se ha creado con éxito.
  - Los roles están definidos y asignados, quedando formalizada mi posición como segundo secretario.
  - El archivo README se ha redactado y publicado de forma correcta.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, puesto que se han completado todas las metas marcadas para esta sesión inicial.

---

## Bitácora Personal: Amin (Semana 2)

**Fecha:** [2026-09-25]

- **a. Objetivo del día:**
  - Apoyar en la instalación del cliente de Ubuntu en el ordenador.
  - Colaborar en la instalación y configuración de Putty para abrir los puertos del switch y establecer la conexión por telnet.
  - Ayudar en el registro y la documentación de los pasos de la configuración del switch.
  - Verificar que los cambios se guarden correctamente y comprobar la conectividad con el switch sin la ayuda de Putty.

- **b. Qué se ha hecho:**
  - He colaborado en el proceso de instalación del cliente de Ubuntu.
  - He participado en la configuración de Putty para la apertura de puertos y la conexión por telnet.
  - He tomado notas y apoyado en la documentación técnica de la configuración del switch.

- **c. Qué se ha podido conseguir:**
  - El cliente de Ubuntu se ha instalado correctamente en el equipo.
  - Putty se encuentra instalado y configurado para las conexiones.
  - Se ha configurado el switch y se ha comprobado el correcto funcionamiento del acceso por telnet.

- **d. Qué NO se ha podido conseguir y por qué:**
  - No se ha podido finalizar por completo la configuración del switch debido a la falta del cable SERIAL necesario durante la práctica.

---

## Bitácora Personal: Amin (Semana 3)

**Fecha:** [2026-10-23]

- **a. Objetivo del día:**
  - Documentar la asignación de los nombres correspondientes a cada VLAN.
  - Colaborar en la configuración de las interfaces del switch Cisco en modo acceso y registrar sus VLAN asignadas.
  - Apoyar en la repetición del proceso técnico para el resto de VLAN.
  - Registrar los resultados de la comprobación realizada con el comando `show vlan brief` y documentar la corrección de errores.

- **b. Qué se ha hecho:**
  - He colaborado en la asignación de nombres a las VLAN y en la configuración de las interfaces en modo acceso (por ejemplo, registrando la interfaz GigabitEthernet 0/12 en la VLAN 210).
  - He participado en la aplicación de este procedimiento para el resto de las VLAN.
  - He documentado la revisión efectuada con el comando `show vlan brief`, así como las incidencias detectadas y subsanadas.

- **c. Qué se ha podido conseguir:**
  - Las VLAN y sus interfaces de acceso han quedado configuradas correctamente.
  - Se ha verificado y registrado la configuración tras solucionar los errores detectados con `show vlan brief`.
  - Se han alcanzado todos los objetivos previstos para esta sesión.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, se ha logrado completar todo el trabajo previsto y su respectiva documentación sin bloqueos.

---

## Bitácora Personal: Amin (Semana 4)

**Fecha:** [2026-11-06]

- **a. Objetivo del día:**
  - Apoyar en la documentación de la comprobación de conectividad entre el cliente y el servidor mediante `ping`.
  - Registrar el acceso a la interfaz web de Proxmox, la carga de la imagen ISO y la creación de la máquina virtual Ubuntu Server.
  - Ayudar a documentar el esquema de red y el particionado del servidor según el enunciado (Tarea 1).
  - Colaborar en el registro de la instalación del cliente Linux Mint y de las comprobaciones de almacenamiento.

- **b. Qué se ha hecho:**
  - He apoyado en la documentación de la verificación de conectividad con `ping` entre el cliente y el servidor.
  - He registrado el acceso a Proxmox desde el navegador y la carga de la ISO en el almacenamiento del nodo.
  - He tomado notas de la creación de la máquina virtual Ubuntu Server (arranque UEFI, 2 núcleos, 4096 MiB de memoria) y del reparto de los discos: `/boot/efi` y `/boot` en el primero, `/` en el segundo, `/home` en el tercero y swap en el cuarto.
  - He ayudado a documentar las comprobaciones desde la terminal (`ls /sys`, `df -h` y el contenido de `/etc/fstab`).
  - He colaborado en el registro de la creación de la máquina virtual del cliente Linux Mint, de su particionado y de las comprobaciones con `lsblk` y `/etc/fstab`.
  - He ayudado a revisar las tablas del esquema de red (dispositivos, VLAN y puertos del switch).

- **c. Qué se ha podido conseguir:**
  - Conectividad entre cliente y servidor documentada.
  - Acceso a Proxmox y carga de la ISO registrados paso a paso.
  - Instalación y verificación del almacenamiento de Ubuntu Server y Linux Mint documentadas.
  - Documentación del esquema de red y del particionado revisada.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Amin (Semana 5)

**Fecha:** [2026-11-13]

- **a. Objetivo del día:**
  - Apoyar en la documentación de la planificación inicial de la Práctica 4 (Windows Server 2025).
  - Colaborar en el registro de las características de la máquina virtual, el esquema de discos y volúmenes y la configuración de red.
  - Ayudar a documentar el esquema de la topología.

- **b. Qué se ha hecho:**
  - He apoyado en la redacción de la tabla con las características de la máquina virtual: arranque UEFI, 2 vCPU, 8 GB de RAM, cuatro discos (60, 50, 50 y 20 GB) y adaptador de red en modo puente.
  - He colaborado en el registro del esquema de discos y volúmenes: C: para el sistema, D: para los recursos compartidos, E: para los datos departamentales y F: para las copias de seguridad.
  - He ayudado a documentar la configuración de red del servidor (VLAN 210, IP estática 10.2.10.11 y DNS 8.8.8.8) y la justificación del nombre del servidor (`WS2025-ASIX02`) y del dominio (`madrid.local`).
  - He tomado notas del esquema de la topología, con las máquinas y los puertos del switch: Proxmox en el 11, Linux Mint en el 12 y Ubuntu Server en el 15.

- **c. Qué se ha podido conseguir:**
  - Planificación de la infraestructura documentada con las evidencias que pide el enunciado.
  - Esquema de la topología registrado, con las máquinas y los puertos del switch.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Amin (Semana 6)

**Fecha:** [2026-11-27]

- **a. Objetivo del día:**
  - Apoyar en la documentación de la instalación de Windows Server 2025, de sus discos y de su red.
  - Colaborar en el registro de la configuración del servicio DHCP.
  - Ayudar a documentar el servidor DHCP fraudulento en Ubuntu Server y la configuración de DHCP Snooping, con las pruebas antes y después.
  - Apoyar al secretario en la preparación de la entrega de la práctica.

- **b. Qué se ha hecho:**
  - He apoyado en la documentación de la instalación de Windows Server 2025 (arranque UEFI, tabla GPT y particiones EFI y MSR) y del cambio del nombre del equipo a `WS2025-ASIX02`.
  - He colaborado en el registro de la creación de los volúmenes D: (Corporatiu), E: (Departaments) y F: (Backup).
  - He ayudado a documentar la configuración TCP/IP del servidor y las pruebas de conectividad con `ping`.
  - He tomado notas de la instalación del rol DHCP, del ámbito (10.2.10.100 - 10.2.10.200) y de la reserva de IP para el cliente físico.
  - He colaborado en el registro del servidor DHCP fraudulento en Ubuntu Server y de las pruebas en las que los clientes recibían sus direcciones.
  - He ayudado a documentar la configuración de DHCP Snooping (VLAN 210 y `GigabitEthernet 0/11` como única interfaz *trusted*) y las salidas de `show ip dhcp snooping` y `show ip dhcp snooping statistics`.
  - He apoyado al secretario en la revisión del documento de la Fase 1 y del README antes de la entrega.

- **c. Qué se ha podido conseguir:**
  - Documentación de la Práctica 4 completada y revisada.
  - Pruebas de DHCP Snooping registradas, con el resultado antes y después de activar la protección.
  - Práctica lista para la entrega.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Amin (Semana 7)

**Fecha:** [2026-12-04]

- **a. Objetivo del día:**
  - Apoyar al secretario en la documentación del análisis inicial de la red.
  - Colaborar en el registro de la configuración del servidor DHCP (opciones 003, 006 y 015, reservas y exclusión).
  - Ayudar a documentar las pruebas de conectividad y de DNS en los equipos Linux.
  - Apoyar al secretario en la revisión del documento y del README antes de la entrega.

- **b. Qué se ha hecho:**
  - He apoyado al secretario en las tablas del análisis de la red: dispositivos, puertas de enlace y asignación de IP de cada equipo.
  - He colaborado en el registro del ámbito de la VLAN 210 (10.2.10.100 - 10.2.10.200), con la exclusión 10.2.10.105 - 10.2.10.110 y los DNS del centro.
  - He colaborado en el registro del ámbito de la VLAN 299 (10.2.99.2 - 10.2.99.30), con su puerta de enlace y sus DNS.
  - He tomado notas de la reserva del cliente físico (10.2.99.10) y de las concesiones de los dos ámbitos.
  - He ayudado a documentar la prueba de conectividad y DNS desde Proxmox con `ping` y `curl`.
  - He apoyado al secretario en la revisión del documento de la Fase 1 antes de la entrega.

- **c. Qué se ha podido conseguir:**
  - Configuración del servidor DHCP documentada, con los dos ámbitos, la exclusión, la reserva y las concesiones.
  - Prueba de salida a Internet desde Proxmox registrada.
  - Documento de la Fase 1 revisado.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Queda pendiente documentar las pruebas de conectividad y DNS de los demás equipos Linux, porque solo se recogió la de Proxmox.
  - No se ha configurado la opción 015 (nombre de dominio), porque el campo se dejó vacío al crear los ámbitos.

---

## Bitácora Personal: Amin (Semana 8)

**Fecha:** [2026-12-11]

- **a. Objetivo del día:**
  - Apoyar al secretario en la documentación de la planificación del servicio DNS.
  - Colaborar en el registro de las consultas hechas desde el cliente.
  - Ayudar a documentar las pruebas de réplica y de caída del primario.

- **b. Qué se ha hecho:**
  - He apoyado al secretario en las tablas de servidores y de registros de la zona `madrid.pi.com`.
  - He tomado notas de las consultas hechas desde el cliente Linux Mint con `dig` y `nslookup`: registros A, CNAME y MX.
  - He colaborado en el registro de la transferencia de zona rechazada al cliente (`Transfer failed`).
  - He ayudado a documentar el cambio del registro `prueba` (de 10.2.10.50 a 10.2.10.51) y su copia en Oviedo.
  - He ayudado a ordenar las capturas de la práctica.

- **c. Qué se ha podido conseguir:**
  - Consultas de cada tipo de registro documentadas, con su respuesta.
  - Prueba de réplica registrada, con la misma serie en los dos servidores.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Amin (Semana 9)

**Fecha:** [2026-12-18]

- **a. Objetivo del día:**
  - Apoyar al secretario en la revisión de la documentación de la Práctica 6.
  - Recoger y ordenar las capturas de la revisión de la infraestructura.

- **b. Qué se ha hecho:**
  - He ayudado a recoger las capturas de la configuración del switch y del router durante la revisión.
  - He colaborado en la comprobación de que todas las imágenes y enlaces del repositorio funcionan.
  - He preparado las capturas nuevas de la tabla conjunta: la serie de las cuatro zonas en Oviedo y los registros comprobados de cada sede.
  - He apoyado al secretario en la corrección de las tablas de la Práctica 6.

- **c. Qué se ha podido conseguir:**
  - Capturas de la revisión ordenadas.
  - Imágenes nuevas de la tabla conjunta añadidas al documento.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.
