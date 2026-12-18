# Bitácora Semanal del Grupo

*Secretario encargado:* Ismael Cerveró *(Suplente: Amin Boutighmass)*

---

## Semana 1

* **(a) Objetivo general del grupo:**
  * Crear el grupo de proyecto.
  * Asignar los roles de cada miembro del equipo.
  * Crear el README del proyecto.
* **(b) Qué hemos podido conseguir:**
  * Hemos conseguido con éxito todos los objetivos anteriores: el grupo de proyecto está creado, los roles están asignados y el README está creado.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Nada, porque hemos conseguido todos los objetivos marcados.

---

## Semana 2

* **(a) Objetivo general del grupo:**
  * Instalar el cliente de Ubuntu en el ordenador.
  * Instalar y configurar Putty para abrir los puertos del switch y conectarlo por telnet.
  * Realizar la configuración del switch.
  * Comprobar que los cambios se han guardado correctamente y que es posible conectarse al switch sin necesidad de Putty.
* **(b) Qué hemos podido conseguir:**
  * Hemos instalado el cliente de Ubuntu en el ordenador.
  * Hemos instalado y configurado Putty.
  * Hemos configurado el switch y hemos comprobado que la conexión por telnet funciona correctamente.
  * Hemos logrado todos los objetivos planteados para esta sesión.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * No hemos podido dar por acabada del todo la configuración del switch porque no teníamos el cable SERIAL.

---

## Semana 3

* **(a) Objetivo general del grupo:**
  * Asignar los nombres correspondientes a las VLAN.
  * Configurar las interfaces del switch Cisco en modo acceso y asignarles su VLAN correspondiente.
  * Repetir el proceso con el resto de VLAN.
  * Verificar la configuración con el comando `show vlan brief` y corregir los posibles errores.
* **(b) Qué hemos podido conseguir:**
  * Hemos asignado los nombres a las VLAN y configurado las interfaces en modo acceso con su VLAN (por ejemplo, la interfaz GigabitEthernet 0/12 en la VLAN 210).
  * Hemos repetido el proceso con todas las VLAN.
  * Tras detectar algunos errores con `show vlan brief`, los hemos corregido y hemos verificado de nuevo la configuración.
  * Hemos conseguido todos los objetivos.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Nada, hemos logrado todo y no nos ha faltado nada.

---

## Semana 4

* **(a) Objetivo general del grupo:**
  * Corregir los errores generales de configuración detectados en las interfaces y reasignarlas a sus correspondientes VLANs.
  * Configurar los direccionamientos IP y los parámetros de red necesarios para permitir la comunicación entre el servidor y el cliente.
  * Verificar la conectividad abriendo la interfaz web de Proxmox desde el navegador del cliente.
* **(b) Qué hemos podido conseguir:**
  * Solucionamos los errores de configuración previos y reasignamos con éxito las interfaces a las VLANs designadas.
  * Establecimos y validamos la configuración de red IP, logrando la conectividad directa entre el cliente y el servidor.
  * Accedimos satisfactoriamente a la consola de administración de Proxmox mediante el navegador web del cliente.
  * Cumplimos con la totalidad de los objetivos planificados para la sesión.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Ninguno. Se completaron todas las tareas asignadas dentro del tiempo previsto.

---

## Semana 5

* **(a) Objetivo general del grupo:**
  * Desplegar y configurar una máquina virtual de Ubuntu Server sobre el entorno de virtualización Proxmox.
  * Desplegar y configurar una máquina virtual con el sistema operativo Linux Mint en Proxmox.
  * Instalar un sistema Ubuntu Server de forma nativa en un equipo cliente físico.
  * Instalar un sistema Linux Mint de forma nativa en otro equipo cliente físico.
* **(b) Qué hemos podido conseguir:**
  * Creamos y configuramos con éxito las dos máquinas virtuales (Ubuntu Server y Linux Mint) dentro del hipervisor Proxmox.
  * Realizamos la instalación y puesta a punto de Ubuntu Server en el equipo cliente designado.
  * Completamos la instalación de Linux Mint en el segundo equipo cliente.
  * Alcanzamos todos los objetivos marcados para la sesión de trabajo.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Ninguno. Todas las tareas de despliegue e instalación de sistemas operativos se completaron según lo previsto.

---

## Semana 6
* **(a) Objetivo general del grupo:**
  * Elaborar el documento de planificación de la infraestructura (recursos de la máquina virtual, esquema de discos y volúmenes, esquema de red y justificación del nombre del servidor y del dominio).
  * Crear en Proxmox la máquina virtual `WS2025-ASIXXX` (UEFI, 2 vCPU, 8 GB de RAM y cuatro discos: 60 GB, 50 GB, 50 GB y 20 GB) e instalar Windows Server 2025 en modo UEFI/GPT.
  * Configurar el almacenamiento (volúmenes D: recursos compartidos, E: datos departamentales y F: copias de seguridad) y el TCP/IP del servidor (IP estática, máscara, puerta de enlace y DNS), verificando la conectividad con `ipconfig /all` y `ping`.
  * Instalar el rol de servidor DHCP, autorizarlo en Active Directory (si forma parte del dominio), crear y activar el ámbito con sus opciones (puerta de enlace, DNS y nombre de dominio) y asignar una IP fija por reserva DHCP a un equipo cliente físico.
  * Desplegar un servidor DHCP fraudulento (*rogue DHCP*) en una máquina física con Ubuntu Server, con una configuración errónea controlada, y comprobar que sin protección un cliente puede recibir su oferta.
  * Activar DHCP Snooping en el switch Cisco, con el puerto del servidor Windows como *trusted* y el resto de puertos como *untrusted*, y verificarlo con `show ip dhcp snooping` y `show ip dhcp snooping binding`.
  * Documentar la topología (máquinas y puertos), recoger las capturas necesarias y actualizar la documentación del proyecto y el repositorio.
* **(b) Qué hemos podido conseguir:**
  * Hemos elaborado el documento de planificación, instalado Windows Server 2025 en modo UEFI/GPT, configurado los discos secundarios (D:, E: y F:) y establecido el TCP/IP del servidor, verificando la conectividad.
  * Hemos instalado y autorizado el rol DHCP, creado y activado el ámbito con sus opciones y asignado una IP fija por reserva al cliente físico.
  * Hemos desplegado el servidor DHCP fraudulento en Ubuntu Server y configurado DHCP Snooping en el switch Cisco, verificando que se bloquean sus respuestas y que los clientes reciben la configuración correcta de Windows Server.
  * Hemos conseguido todos los objetivos.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Nada, hemos logrado todos los objetivos marcados.

---

## Semana 7
* **(a) Objetivo general del grupo:**
  * Analizar la red actual y documentar su estado antes de los cambios (interfaces y rutas del switch, configuración IP de los equipos y prueba de que no hay salida a Internet).
  * Configurar el enrutamiento en el switch Cisco de capa 3: `ip routing`, interfaz `Vlan210` como puerta de enlace (10.2.10.254), puerto enrutado hacia el router y ruta por defecto.
  * Comprobar en el router la ruta de vuelta hacia la red del grupo y el NAT.
  * Añadir la puerta de enlace a los equipos con IP estática (Windows Server y host Proxmox).
  * Configurar el servidor DHCP con las opciones 003 (enrutador), 006 (DNS) y 015 (dominio), y reservas de IP para los servidores.
  * Deshabilitar el servidor DHCP fraudulento del Ubuntu Server físico y pasarlo a DHCP.
  * Verificar la conectividad local, la salida a Internet y la resolución DNS en todos los equipos, y documentar las incidencias.
  * Actualizar el documento de la Fase 1, el README y las bitácoras, y hacer el commit de la entrega.
* **(b) Qué hemos podido conseguir:**
  * Analizamos la red y documentamos el camino de salida a Internet: el switch de capa 3 como puerta de enlace de las VLAN, el router y la red del centro.
  * Añadimos en el router las rutas estáticas hacia las cuatro redes de la sede y comprobamos el enlace con el switch y la ruta de vuelta.
  * Configuramos la puerta de enlace y los DNS del centro en Proxmox y en Windows Server.
  * Configuramos el servidor DHCP con los ámbitos de las VLAN 210 y 299, el `ip helper-address` en el switch y la reserva 10.2.99.10 para el cliente físico.
  * Comprobamos que los clientes reciben su IP del Windows Server y que Proxmox sale a Internet y resuelve nombres.
  * Documentamos las incidencias con su solución y completamos el documento de la Fase 1 con la Práctica 5.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Nos queda pendiente documentar la salida a Internet desde el resto de equipos, porque solo recogimos la prueba hecha desde Proxmox.
  * No hicimos reservas DHCP para los servidores: Windows Server tiene la IP fija porque es el propio servidor DHCP, y la de Proxmox se configuró a mano.
  * No configuramos la opción 015 (dominio), porque el campo se dejó vacío al crear los ámbitos.

---

## Semana 8
* **(a) Objetivo general del grupo:**
  * Empezar la Fase 2 con el servicio DNS de la sede de Madrid y la réplica de su zona en otra sede.
  * Poner una IP fija a Ubuntu Server e instalar BIND9 como servidor primario de la zona `madrid.pi.com`.
  * Configurar el servidor de Oviedo como secundario de la zona y permitir las transferencias solo a ese servidor.
  * Comprobar la resolución de nombres desde el cliente, la réplica de un cambio y el funcionamiento con el primario parado.
  * Recoger las capturas y las incidencias para el documento de la Fase 2.
* **(b) Qué hemos podido conseguir:**
  * Configuramos Ubuntu Server con la IP fija 10.2.10.10 e instalamos BIND9.
  * Creamos la zona `madrid.pi.com` con sus registros (NS, A, MX y CNAME) y la comprobamos con `named-checkconf` y `named-checkzone`.
  * Resolvimos los nombres de la sede desde el cliente Linux Mint con `dig` y `nslookup`.
  * Configuramos la zona como secundaria en Oviedo (192.168.1.100) y comprobamos que los clientes no pueden descargarla.
  * Cambiamos un registro en el primario y Oviedo lo copió, con la misma serie (2026121102) en los dos servidores.
  * Paramos el primario y comprobamos que Oviedo sigue resolviendo los nombres de la sede.
  * Consultamos en Oviedo las zonas de las otras sedes: Valencia y Bilbao estaban replicadas y Sevilla todavía no estaba configurada.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * En la tabla conjunta no pudimos consultar la serie de los primarios de Sevilla y Bilbao porque sus servidores estaban apagados. Las cuatro zonas sí están replicadas en Oviedo.

---

## Semana 9
* **(a) Objetivo general del grupo:**
  * Revisar el estado de toda la infraestructura de la sede (router, switch, Proxmox, máquinas virtuales y clientes) antes de empezar la Práctica 7.
  * Corregir los fallos de configuración que aparezcan en la revisión.
  * Revisar la documentación de la Práctica 6 con la rúbrica y completar lo que falte, sobre todo la tabla conjunta de las cuatro zonas.
  * Analizar la red de la que colgará la DMZ de la Práctica 7.
* **(b) Qué hemos podido conseguir:**
  * Revisamos la configuración completa del switch, del router, del Proxmox y de los servidores, y anotamos los puertos, las VLAN y las IP reales de la sede.
  * Añadimos la opción 003 (puerta de enlace 10.2.10.254) al ámbito DHCP de la VLAN 210, que no la tenía, y por eso los equipos de esa VLAN no tenían salida a Internet.
  * Pasamos el cliente físico Linux Mint al puerto 16 (VLAN 299) y a DHCP, de modo que ahora recibe la 10.2.99.10 por la reserva. Para ello quitamos los archivos de Netplan que había creado NetworkManager con IP antiguas.
  * Arreglamos los permisos de varios archivos de `/etc` del cliente físico, que impedían resolver nombres con el usuario normal.
  * Renombramos la práctica de DNS como Práctica 6, ampliamos la tabla de consultas y completamos la tabla conjunta: las cuatro zonas están replicadas en Oviedo y responde con autoridad por todas.
  * Comprobamos que ninguno de los servidores DNS del laboratorio tiene la zona padre `pi.com`.
  * Analizamos el router de Internet para la DMZ: la interfaz Gi0/1 (172.16.10.1/24) ya tiene NAT y el grupo de Bilbao ya ha montado su DMZ siguiendo el mismo esquema.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * No hicimos la delegación de `madrid.pi.com`, porque la zona padre `pi.com` no existe en ningún servidor del laboratorio.
  * No empezamos el despliegue de la DMZ en el Proxmox 172.16.10.10, porque la sesión se dedicó a la revisión y a las correcciones.
