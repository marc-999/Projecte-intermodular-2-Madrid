## Bitácora Personal: Ismael Cervero (Semana 1)

**Fecha:** [2026-09-18]

- **a. Objetivo del día:**
  - Participar en la creación y organización del grupo de proyecto.
  - Asumir el rol de secretario primero y encargarme de documentar los acuerdos y la estructura inicial del README.

- **b. Qué se ha hecho:**
  - He colaborado en la constitución oficial del grupo de proyecto.
  - Se han asignado los roles del equipo, quedando establecido mi cargo como secretario primero.
  - He participado activamente en la redacción, documentación y creación del archivo README del proyecto.

- **c. Qué se ha podido conseguir:**
  - El grupo de proyecto se ha creado con éxito.
  - Los roles están definidos y asignados, formalizando mi posición de secretario primero.
  - El archivo README se ha redactado y publicado correctamente.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se cumplieron todas las metas planificadas para esta sesión de puesta en marcha.

---

## Bitácora Personal: Ismael Cervero (Semana 2)

**Fecha:** [2026-09-25]

- **a. Objetivo del día:**
  - Colaborar en la instalación del cliente de Ubuntu en el ordenador.
  - Apoyar en la instalación y configuración de Putty para la apertura de puertos del switch y su conexión por telnet.
  - Registrar y documentar el proceso de configuración del switch.
  - Verificar que los cambios se guarden adecuadamente y comprobar la conectividad con el switch sin depender de Putty.

- **b. Qué se ha hecho:**
  - He colaborado en el despliegue e instalación del cliente de Ubuntu.
  - He participado en la configuración de Putty para la apertura de puertos y la conexión por telnet.
  - He tomado notas y documentado los pasos seguidos durante la configuración del switch.

- **c. Qué se ha podido conseguir:**
  - Instalación del cliente de Ubuntu completada en el equipo.
  - Putty instalado y configurado correctamente para las conexiones.
  - Configuración del switch realizada y comprobación de que el acceso por telnet opera de forma correcta.

- **d. Qué NO se ha podido conseguir y por qué:**
  - No se ha podido rematar del todo la configuración del switch debido a la falta del cable SERIAL necesario durante la práctica.

---

## Bitácora Personal: Ismael Cervero (Semana 3)

**Fecha:** [2026-10-23]

- **a. Objetivo del día:**
  - Documentar la asignación de nombres correspondientes a cada una de las VLAN.
  - Colaborar en la configuración de las interfaces del switch Cisco en modo acceso y el registro de sus VLAN asignadas.
  - Apoyar en la repetición del proceso para el resto de las VLAN.
  - Registrar los resultados de la verificación con el comando `show vlan brief` y documentar las correcciones de errores.

- **b. Qué se ha hecho:**
  - He colaborado en la asignación de nombres a las VLAN y en la configuración de las interfaces en modo acceso (por ejemplo, el registro de la interfaz GigabitEthernet 0/12 en la VLAN 210).
  - He participado en la aplicación del proceso para el conjunto de las VLAN.
  - He documentado la revisión realizada mediante el comando `show vlan brief`, así como las incidencias detectadas y subsanadas.

- **c. Qué se ha podido conseguir:**
  - Las VLAN y sus interfaces de acceso se han configurado satisfactoriamente.
  - Se ha verificado y registrado la configuración limpia tras solventar los errores detectados con `show vlan brief`.
  - Se han alcanzado todos los objetivos previstos para esta sesión.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, se ha logrado completar todo el trabajo previsto y documentarlo sin bloqueos.

---

## Bitácora Personal: Ismael Cervero (Semana 4)

**Fecha:** [2026-11-06]

- **a. Objetivo del día:**
  - Documentar la comprobación de conectividad entre el cliente y el servidor mediante `ping`.
  - Registrar el acceso a la interfaz web de Proxmox, la carga de la imagen ISO y la creación de la máquina virtual Ubuntu Server.
  - Documentar el esquema de red (dispositivos, VLAN y puertos del switch) y la planificación del particionado según el enunciado (Tarea 1).
  - Colaborar en la instalación del cliente Linux Mint y registrar las comprobaciones de almacenamiento de ambos equipos.

- **b. Qué se ha hecho:**
  - He documentado la verificación de conectividad con `ping` entre el cliente y el servidor.
  - He redactado el esquema de red, recogiendo en tablas los dispositivos, las VLAN y la asignación de los puertos del switch.
  - He registrado el acceso a Proxmox desde el navegador y la carga de la ISO en el almacenamiento del nodo.
  - He tomado notas de la creación de la máquina virtual Ubuntu Server (arranque UEFI, 2 núcleos, 4096 MiB de memoria) y de la tabla de particionado del servidor: `/boot/efi` y `/boot` en el primer disco, `/` en el segundo, `/home` en el tercero y swap en el cuarto.
  - He documentado la configuración del nombre del servidor y del usuario, y las comprobaciones desde la terminal (`ls /sys`, `df -h` y el contenido de `/etc/fstab`).
  - He colaborado en la creación de la máquina virtual del cliente Linux Mint y he registrado su particionado, la creación del usuario y las comprobaciones (`lsblk` y `/etc/fstab`).
  - He participado en la redacción final de la documentación de la práctica.

- **c. Qué se ha podido conseguir:**
  - Conectividad correcta entre cliente y servidor, debidamente documentada.
  - Acceso a Proxmox por navegador y carga de la ISO registrados paso a paso.
  - Servidor Ubuntu instalado con las particiones planificadas, y verificación documentada con `df -h` y `/etc/fstab`.
  - Cliente Linux Mint instalado y particionado, con sus comprobaciones registradas.
  - Documentación del esquema de red y del particionado completada y revisada.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Ismael Cervero (Semana 5)

**Fecha:** [2026-11-13]

- **a. Objetivo del día:**
  - Documentar la planificación inicial de la Práctica 4 (despliegue de servicios con Windows Server 2025), antes de instalar el sistema operativo.
  - Registrar las características de la máquina virtual, el esquema de discos y volúmenes y la configuración de red del servidor.
  - Redactar la justificación del nombre del servidor y del dominio.
  - Documentar el esquema de la topología, con las máquinas y los puertos del switch Cisco.

- **b. Qué se ha hecho:**
  - He leído el enunciado y anotado las tareas y las evidencias que pide cada una, para organizar la documentación de la práctica.
  - He redactado la tabla con las características de la máquina virtual: arranque UEFI, 2 vCPU, 8 GB de RAM, cuatro discos (60, 50, 50 y 20 GB) y adaptador de red en modo puente.
  - He documentado el esquema de discos y volúmenes: C: para el sistema, D: para los recursos compartidos, E: para los datos departamentales y F: para las copias de seguridad.
  - He registrado la configuración de red del servidor (VLAN 210, IP estática 10.2.10.11 y DNS 8.8.8.8) y el reparto de direcciones para el futuro ámbito DHCP.
  - He redactado la justificación del nombre del servidor (`WS2025-ASIX02`) y del dominio (`madrid.local`).
  - He documentado el esquema de la topología: Proxmox con la máquina virtual Windows Server en el puerto 11, Linux Mint en el 12 y Ubuntu Server en el 15.
  - He anotado las comprobaciones previas a la instalación (UEFI, discos, RAM, conectividad e ISO).

- **c. Qué se ha podido conseguir:**
  - Documento de planificación completado, con las cuatro evidencias que pide el enunciado.
  - Esquema de la topología documentado, con las máquinas y los puertos del switch.
  - Estructura de la documentación de la práctica preparada para ir añadiendo el resto de tareas.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Ismael Cervero (Semana 6)

**Fecha:** [2026-11-27]

- **a. Objetivo del día:**
  - Documentar la instalación de Windows Server 2025, la configuración de sus discos y de su red.
  - Registrar la instalación y configuración del servicio DHCP.
  - Documentar la simulación del servidor DHCP fraudulento y su bloqueo con DHCP Snooping, con las pruebas antes y después.
  - Preparar la entrega de la práctica: documento de la Fase 1, README y repositorio.

- **b. Qué se ha hecho:**
  - He documentado la instalación de Windows Server 2025 (arranque UEFI, tabla GPT y particiones EFI y MSR) y el cambio del nombre del equipo a `WS2025-ASIX02`.
  - He registrado la creación de los volúmenes D: (Corporatiu), E: (Departaments) y F: (Backup), con los criterios usados: un disco por función, GPT y NTFS.
  - He documentado la configuración TCP/IP del servidor y las pruebas de conectividad con `ping` y `ipconfig /all`.
  - He registrado la instalación del rol DHCP, la creación del ámbito (10.2.10.100 - 10.2.10.200) y la reserva de IP para el cliente físico.
  - He documentado la configuración del servidor DHCP fraudulento en Ubuntu Server y las pruebas en las que los clientes recibían sus direcciones.
  - He registrado la configuración de DHCP Snooping (VLAN 210 y `GigabitEthernet 0/11` como única *trusted*) y la salida de `show ip dhcp snooping` y `show ip dhcp snooping statistics`.
  - He añadido notas en la documentación en las capturas que muestran la configuración anterior (IP 10.2.10.4 y rango antiguo del ámbito).
  - He preparado la entrega: actualización del documento de la Fase 1 y del README, y el commit en el repositorio con el nombre de la práctica.

- **c. Qué se ha podido conseguir:**
  - Documentación de la Práctica 4 completada, con todas las tareas, capturas y justificaciones.
  - Documento general de la Fase 1 en PDF preparado y enlazado desde el README.
  - Práctica lista para la entrega.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Ismael Cervero (Semana 7)

**Fecha:** [2026-12-04]

- **a. Objetivo del día:**
  - Documentar el análisis inicial de la red y el plan de direccionamiento.
  - Registrar la configuración del switch, del router y del servidor DHCP, con sus capturas.
  - Documentar las pruebas de conectividad y DNS de cada equipo y las incidencias encontradas.
  - Preparar la entrega: documento de la Fase 1, README, bitácoras y commit con el nombre de la práctica.

- **b. Qué se ha hecho:**
  - He documentado el análisis de la red, con las tablas de dispositivos y de asignación de IP y el esquema del camino de salida a Internet.
  - He registrado las rutas estáticas del router, la salida de `show ip route` y el `ping` del switch al router.
  - He documentado la puerta de enlace y los DNS de Proxmox y de Windows Server.
  - He registrado la configuración del DHCP: los ámbitos de las VLAN 210 y 299, la exclusión 10.2.10.105 - 10.2.10.110, el `ip helper-address`, la reserva del cliente físico y las concesiones.
  - He documentado la prueba de conectividad y DNS desde Proxmox (`ping` a la puerta de enlace y `curl` a una web).
  - He redactado la tabla de incidencias, con la causa y la solución de cada una.
  - He preparado la entrega con la Práctica 5 añadida al documento de la Fase 1 y al PDF general.

- **c. Qué se ha podido conseguir:**
  - Documentación de la Práctica 5 completada, con sus capturas, tablas y esquema.
  - Documento de la Fase 1 y PDF general actualizados con las Prácticas 2, 3, 4 y 5.
  - Incidencias de la práctica registradas con su solución.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Queda pendiente documentar las pruebas de conectividad y DNS del resto de equipos, porque solo se recogió la de Proxmox.

---

## Bitácora Personal: Ismael Cervero (Semana 8)

**Fecha:** [2026-12-11]

- **a. Objetivo del día:**
  - Documentar la planificación del servicio DNS: servidores, registros y esquema.
  - Registrar la configuración del primario y del secundario, con sus capturas.
  - Documentar las pruebas de resolución, de réplica y de caída del primario, y las incidencias encontradas.

- **b. Qué se ha hecho:**
  - He documentado la planificación, con la tabla de servidores, los registros de la zona y el esquema del servicio.
  - He registrado la IP fija de Ubuntu Server, la instalación de BIND9 y los archivos `named.conf.options`, `named.conf.local` y `db.madrid.pi.com`.
  - He documentado los valores del registro SOA (serie, *refresh*, *retry*, *expire* y TTL negativo) y para qué sirve cada uno.
  - He registrado la configuración del secundario en Oviedo y las transferencias que aparecen en el registro de `named`.
  - He documentado la prueba de caída del primario y el estado de las zonas de las otras sedes.
  - He anotado las incidencias, con la causa y la solución de cada una.

- **c. Qué se ha podido conseguir:**
  - Configuración del primario y del secundario registrada con sus capturas.
  - Pruebas de resolución, réplica y caída del primario documentadas.
  - Incidencias de la práctica registradas con su solución.

- **d. Qué NO se ha podido conseguir y por qué:**
  - Nada, ya que se han resuelto con éxito todos los objetivos planificados para la sesión.

---

## Bitácora Personal: Ismael Cervero (Semana 9)

**Fecha:** [2026-12-18]

- **a. Objetivo del día:**
  - Revisar la documentación de la Práctica 6 con la rúbrica y corregir lo que falte.
  - Completar la tabla conjunta de las cuatro zonas.
  - Actualizar el README y la bitácora semanal.

- **b. Qué se ha hecho:**
  - He cambiado el nombre de la práctica de DNS a Práctica 6 y he renumerado los apartados y las figuras.
  - He ampliado la tabla de consultas desde el cliente con el servidor consultado, la herramienta, el valor esperado y el valor obtenido.
  - He añadido en el documento el flag `aa` de las respuestas de Oviedo, con una tabla de la serie antes y después del cambio.
  - He completado la tabla conjunta con la serie de cada zona en Oviedo y un registro comprobado de cada sede.
  - He actualizado el estado de la práctica en el README y he escrito la Semana 9 en la bitácora semanal.

- **c. Qué se ha podido conseguir:**
  - Documentación de la Práctica 6 corregida y lista para entregar.
  - Tabla conjunta con las cuatro zonas replicadas en Oviedo.

- **d. Qué NO se ha podido conseguir y por qué:**
  - No se ha podido documentar la delegación desde `pi.com`, porque esa zona no existe en ningún servidor del laboratorio.
