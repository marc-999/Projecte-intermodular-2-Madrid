<div align="center">

<img src="assets/banner.svg" alt="Projecte Intermodular · Grupo Madrid" width="100%">

<br>
 
![Proxmox VE](https://img.shields.io/badge/Proxmox_VE-E57000?style=for-the-badge&logo=proxmox&logoColor=white)
![Cisco](https://img.shields.io/badge/Cisco-049FD9?style=for-the-badge&logo=cisco&logoColor=white)
![Windows Server](https://img.shields.io/badge/Windows_Server-2025-0078D4?style=for-the-badge)
![Ubuntu Server](https://img.shields.io/badge/Ubuntu_Server-E95420?style=for-the-badge&logo=ubuntu&logoColor=white)
![Linux Mint](https://img.shields.io/badge/Linux_Mint-4C8B1E?style=for-the-badge&logo=linuxmint&logoColor=white)

</div>

<img src="assets/divider.svg" width="100%" alt="">

## <img src="assets/icons/info.svg" width="24" height="24" alt=""> Sobre el proyecto

Proyecto intermodular del grupo Madrid (2º ASIX): diseño, despliegue y documentación de la infraestructura de red y servidores de la sede de Madrid.

<table>
<tr>
<td width="33%" valign="top" align="center">
<img src="assets/icons/card-network.svg" width="56" alt=""><br><br>
<b>Red:</b> switch Cisco de capa 3 segmentado en cuatro VLAN (210, 220, 230 y 299), con acceso de gestión por Telnet y salida a Internet a través del router Cisco.
</td>
<td width="33%" valign="top" align="center">
<img src="assets/icons/card-cloud.svg" width="56" alt=""><br><br>
<b>Virtualización:</b> hipervisor Proxmox VE sobre un servidor físico, con máquinas virtuales Ubuntu Server y Linux Mint.
</td>
<td width="33%" valign="top" align="center">
<img src="assets/icons/card-server.svg" width="56" alt=""><br><br>
<b>Servicios:</b> Windows Server 2025 con almacenamiento en cuatro discos y servicio DHCP para la VLAN 210, que reparte puerta de enlace y DNS.
</td>
</tr>
</table>

## <img src="assets/icons/docs.svg" width="24" height="24" alt=""> Documento general

Documento completo de la Fase 1 en PDF, con las Prácticas 2, 3, 4 y 5

<div align="center">

[![Descargar PDF](https://img.shields.io/badge/Descargar-Documento_general_(PDF)-C62828?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](Documentacio/FASE_1/Projecte_Intermodular_Fase_1.pdf?raw=true)

<sub>Si el botón no funciona, [abre el PDF aquí](Documentacio/FASE_1/Projecte_Intermodular_Fase_1.pdf) y pulsa el botón de descarga.</sub>

</div>

Documento completo de la Fase 2 en PDF, con la Practica 1

<div align="center">

[![Descargar PDF](https://img.shields.io/badge/Descargar-Documento_general_(PDF)-C62828?style=for-the-badge&logo=adobeacrobatreader&logoColor=white)](Documentacio/FASE_2/Projecte_Intermodular_Fase_2.pdf?raw=true)

<sub>Si el botón no funciona, [abre el PDF aquí](Documentacio/FASE_2/Projecte_Intermodular_Fase_2.pdf) y pulsa el botón de descarga.</sub>

</div>

## <img src="assets/icons/docs.svg" width="24" height="24" alt=""> Documentación

| Documento | Qué contiene |
|:--|:--|
| 📘 **[Fase 1](Documentacio/FASE_1/FASE_1.md)** | Prácticas 2, 3, 4 y 5: esquema de red, Proxmox VE, VLAN, máquinas virtuales, Windows Server, DHCP y conectividad a Internet |
| 🗓️ **[Bitácora semanal](Bitacora/Semanal/Bitacora_Semanal.md)** | Objetivos, logros e incidencias del grupo, semana a semana |
| 👤 **[Bitácoras personales](Bitacora/Personal/)** | Registro individual de cada integrante |
| 📁 **[Carpeta de Google Drive](https://drive.google.com/drive/folders/1KXfeQd_wecn5S_aBjsynbgepLF8Dm7n8?usp=drive_link)** | Carpeta compartida con los documentos de trabajo |

## <img src="assets/icons/team.svg" width="24" height="24" alt=""> Equipo

<table>
<tr>
<td align="center" valign="top" width="20%"><img src="assets/icons/avatar-Dani_Llorca.svg" width="64" alt=""><br><b>Daniel Llorca</b><br><sub>Cabeza del proyecto</sub><br><a href="Bitacora/Personal/Dani_Llorca.md">Bitácora de Daniel</a></td>
<td align="center" valign="top" width="20%"><img src="assets/icons/avatar-Ismael_Cervero.svg" width="64" alt=""><br><b>Ismael Cerveró</b><br><sub>Secretario</sub><br><a href="Bitacora/Personal/Ismael_Cervero.md">Bitácora de Ismael</a></td>
<td align="center" valign="top" width="20%"><img src="assets/icons/avatar-Amin_.svg" width="64" alt=""><br><b>Amin Boutighmass</b><br><sub>Secretario suplente</sub><br><a href="Bitacora/Personal/Amin_.md">Bitácora de Amin</a></td>
<td align="center" valign="top" width="20%"><img src="assets/icons/avatar-Marc_Sancho.svg" width="64" alt=""><br><b>Marc Sancho</b><br><sub>Responsable técnico</sub><br><a href="Bitacora/Personal/Marc_Sancho.md">Bitácora de Marc</a></td>
<td align="center" valign="top" width="20%"><img src="assets/icons/avatar-Javi_Ferri.svg" width="64" alt=""><br><b>Javier Ferri</b><br><sub>Responsable técnico suplente</sub><br><a href="Bitacora/Personal/Javi_Ferri.md">Bitácora de Javier</a></td>
</tr>
</table>

## <img src="assets/icons/status.svg" width="24" height="24" alt=""> Estado

<img src="assets/Fase1_progreso.svg" width="460" alt="Fase 1: 4 de 4 prácticas completadas">

- [x] **Práctica 2.** Proxmox VE, switch Cisco y VLAN
- [x] **Práctica 3.** Ubuntu Server y Linux Mint sobre Proxmox
- [x] **Práctica 4.** Windows Server 2025, servicio DHCP y DHCP Snooping
- [x] **Práctica 5.** Conectividad a Internet: enrutamiento en el switch de capa 3, router y DHCP con puerta de enlace y DNS

<img src="assets/Fase2_progreso.svg" width="460" alt="Fase 1: 4 de 4 prácticas completadas">

- [x] **Práctica 1.** DNS y réplica de zonas

## <img src="assets/icons/tools.svg" width="24" height="24" alt=""> Herramientas

| Uso | Herramienta |
|:--|:--|
| Comunicación | ![WhatsApp](https://img.shields.io/badge/WhatsApp-25D366?style=flat-square&logo=whatsapp&logoColor=white) |
| Documentación | ![LibreOffice Writer](https://img.shields.io/badge/LibreOffice_Writer-18A303?style=flat-square&logo=libreoffice&logoColor=white) ![Google Docs](https://img.shields.io/badge/Google_Docs-4285F4?style=flat-square&logo=googledocs&logoColor=white) |
| Repositorios | ![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat-square&logo=github&logoColor=white) ![Google Drive](https://img.shields.io/badge/Google_Drive-1FA463?style=flat-square&logo=googledrive&logoColor=white) |
| Diagramas y mapas | ![Flowchart.io](https://img.shields.io/badge/Flowchart.io-A6112E?style=flat-square) |
| Gestión del proyecto | ![Trello](https://img.shields.io/badge/Trello-0052CC?style=flat-square&logo=trello&logoColor=white) |

<br>

<div align="center">
<img src="assets/footer.svg" width="100%" alt="">
<sub>Projecte Intermodular · Grupo Madrid</sub>
</div>
