

---

## Semana 7
* **(a) Objetivo general del grupo:**
  * Dar salida a Internet a todos los equipos de la infraestructura.
  * Configurar el switch de capa 3 y el router, y actualizar el DHCP con puerta de enlace y DNS.
* **(b) Qué hemos podido conseguir:**
  * Rutas de vuelta en el router y enlace con el switch funcionando (172.16.2.0).
  * Puerta de enlace en Proxmox y Windows Server, con los DNS del centro (10.239.3.7 y 10.239.3.8).
  * Ámbitos DHCP de las VLAN 210 y 299, la reserva del cliente físico y la retransmisión DHCP en el switch.
  * Proxmox ya navega: ping a la puerta de enlace y acceso a marca.es.
* **(c) Qué NO hemos podido conseguir y por qué:**
  * Nos faltan las capturas de las pruebas de Internet desde el resto de equipos; las haremos la próxima sesión.
