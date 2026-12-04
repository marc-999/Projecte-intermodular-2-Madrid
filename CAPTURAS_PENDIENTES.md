# Capturas pendientes · Práctica 5

Lista de las capturas que faltan en la sección **Práctica 5** de [`Documentacio/FASE_1/FASE_1.md`](Documentacio/FASE_1/FASE_1.md). En el documento, cada hueco está marcado con un recuadro **📸 CAPTURA P5-XX** que indica qué tiene que salir en la imagen.

Cuando tengáis una captura, pasádmela indicando su código (por ejemplo, *P5-07*) y la coloco en su sitio con el nombre de archivo correcto.

| Hecha | Código | Figura | Qué tiene que salir | Archivo |
|:-:|:-:|:-:|:--|:--|
| ⬜ | **P5-01** | Figura 57 | Switch: salida de `show ip interface brief` **antes** de configurar nada (sin interfaz `Vlan210` con IP). | `Documentacio/FASE_1/Imagenes/p5_01_show_ip_int_brief_inicial.png` |
| ⬜ | **P5-02** | Figura 58 | Switch: salida de `show ip route` **antes** de configurar nada (sin *Gateway of last resort*). | `Documentacio/FASE_1/Imagenes/p5_02_show_ip_route_inicial.png` |
| ⬜ | **P5-03** | Figura 59 | Linux Mint (físico): `ip a`, `ip route` (sin línea `default via`) y `ping -c 4 8.8.8.8` fallando. | `Documentacio/FASE_1/Imagenes/p5_03_cliente_sin_internet.png` |
| ⬜ | **P5-04** | Figura 60 | Windows Server: `ipconfig /all` **antes** de los cambios, con la puerta de enlace vacía. | `Documentacio/FASE_1/Imagenes/p5_04_ipconfig_inicial_windows.png` |
| ⬜ | **P5-05** | Figura 61 | Switch: los comandos de configuración anteriores introducidos en la consola (o la parte correspondiente de `show running-config`: `ip routing`, `interface Vlan210`, el puerto del router y la línea `ip route 0.0.0.0 0.0.0.0`). | `Documentacio/FASE_1/Imagenes/p5_05_config_routing_switch.png` |
| ⬜ | **P5-06** | Figura 62 | Switch: `show ip interface brief` **después** de configurar, con `Vlan210` (10.2.10.254) y el puerto del router en *up/up*. | `Documentacio/FASE_1/Imagenes/p5_06_show_ip_int_brief_final.png` |
| ⬜ | **P5-07** | Figura 63 | Switch: `show ip route` **después** de configurar, con la línea `Gateway of last resort is <IP_ROUTER>` y las rutas `C` y `S*`. | `Documentacio/FASE_1/Imagenes/p5_07_show_ip_route_final.png` |
| ⬜ | **P5-08** | Figura 64 | Switch: `ping <IP_ROUTER>` y `ping 8.8.8.8` con respuesta (`!!!!!`). | `Documentacio/FASE_1/Imagenes/p5_08_ping_desde_switch.png` |
| ⬜ | **P5-09** | Figura 65 | Router: `show ip route` con la ruta hacia 10.2.0.0/16 y `show ip nat translations` con traducciones de IP 10.2.10.x (hacedla **después** de lanzar un `ping 8.8.8.8` desde un cliente). Si no tenéis acceso al router, sustituidla por una nota indicando que lo gestiona el profesorado. | `Documentacio/FASE_1/Imagenes/p5_09_router_rutas_nat.png` |
| ⬜ | **P5-10** | Figura 66 | Windows Server: ventana de propiedades de TCP/IPv4 con IP 10.2.10.11, máscara, puerta de enlace 10.2.10.254 y DNS 8.8.8.8. | `Documentacio/FASE_1/Imagenes/p5_10_gateway_windows.png` |
| ⬜ | **P5-11** | Figura 67 | Proxmox: pantalla **Sistema → Red** con `vmbr0` mostrando la IP 10.2.10.1/24 y la puerta de enlace 10.2.10.254 (o `cat /etc/network/interfaces` en la shell del nodo). | `Documentacio/FASE_1/Imagenes/p5_11_gateway_proxmox.png` |
| ⬜ | **P5-12** | Figura 68 | Consola DHCP: **Opciones de ámbito** con las tres opciones (003 Enrutador 10.2.10.254, 006 Servidores DNS 8.8.8.8 y 015 Nombre de dominio DNS madrid.local). | `Documentacio/FASE_1/Imagenes/p5_12_opciones_ambito.png` |
| ⬜ | **P5-13** | Figura 69 | Consola DHCP: carpeta **Reservas** con las dos reservas (IP, nombre y MAC visibles) y, si cabe, **Grupo de direcciones** con el intervalo de exclusión .102 – .109 (si no cabe, haced una segunda captura P5-13b). | `Documentacio/FASE_1/Imagenes/p5_13_reservas_dhcp.png` |
| ⬜ | **P5-14** | Figura 70 | Ubuntu Server (físico): `systemctl status isc-dhcp-server` mostrando *inactive (dead)* y *disabled*, y el archivo netplan con `dhcp4: true`. | `Documentacio/FASE_1/Imagenes/p5_14_rogue_desactivado.png` |
| ⬜ | **P5-15** | Figura 71 | Consola DHCP: **Concesiones de direcciones** con todos los equipos que han pedido IP (reservas y clientes dinámicos). | `Documentacio/FASE_1/Imagenes/p5_15_concesiones_dhcp.png` |
| ⬜ | **P5-16** | Figura 72 | Switch: `show ip dhcp snooping binding` con las nuevas concesiones. | `Documentacio/FASE_1/Imagenes/p5_16_snooping_binding.png` |
| ⬜ | **P5-17** | Figura 73 | Windows Server: `ipconfig /all` (con puerta de enlace 10.2.10.254), `ping 10.2.10.1`, `ping 10.2.10.254`, `ping 8.8.8.8`, `nslookup www.google.es` y `ping www.google.es`. Puede ir en dos capturas (P5-17a y P5-17b) si no cabe. | `Documentacio/FASE_1/Imagenes/p5_17_verificacion_windows.png` |
| ⬜ | **P5-18** | Figura 74 | ubuntuSRV: `ip a` (IP 10.2.10.101), `ip route` (`default via 10.2.10.254`), `ping` a 10.2.10.11, a 10.2.10.254 y a 8.8.8.8, `nslookup www.google.es` y `ping www.google.es`. | `Documentacio/FASE_1/Imagenes/p5_18_verificacion_ubuntusrv.png` |
| ⬜ | **P5-19** | Figura 75 | Linux Mint VM: `ip a` (IP del rango .110 – .200), `ip route` (`default via 10.2.10.254`), `ping` a 10.2.10.11, a 10.2.10.254 y a 8.8.8.8, `nslookup www.google.es` y `ping www.google.es`. | `Documentacio/FASE_1/Imagenes/p5_19_verificacion_mint_vm.png` |
| ⬜ | **P5-20** | Figura 76 | Linux Mint físico: las mismas pruebas (`ip a`, `ip route`, `ping` a 10.2.10.11, 10.2.10.254 y 8.8.8.8, `nslookup` y `ping www.google.es`). | `Documentacio/FASE_1/Imagenes/p5_20_verificacion_mint_fisico.png` |
| ⬜ | **P5-21** | Figura 77 | Ubuntu Server físico: `ip a` (IP reservada 10.2.10.100), `ip route`, `ping` a 10.2.10.11, 10.2.10.254 y 8.8.8.8, `nslookup` y `ping www.google.es`. | `Documentacio/FASE_1/Imagenes/p5_21_verificacion_ubuntu_fisico.png` |
| ⬜ | **P5-22** | Figura 78 | Proxmox (shell del nodo `madrid`): `ip route` (`default via 10.2.10.254`), `ping -c 4 8.8.8.8` y `ping -c 4 www.google.es`. | `Documentacio/FASE_1/Imagenes/p5_22_verificacion_proxmox.png` |
| ⬜ | **P5-23** | Figura 79 | `traceroute 8.8.8.8` desde un cliente Linux (o `tracert 8.8.8.8` desde Windows Server), con 10.2.10.254 como primer salto y el router como segundo. | `Documentacio/FASE_1/Imagenes/p5_23_traceroute.png` |
| ⬜ | **P5-24** | Figura 80 | `sudo apt update` terminando correctamente (líneas `Obj:`/`Des:` de los repositorios y sin errores) en un equipo Linux. | `Documentacio/FASE_1/Imagenes/p5_24_apt_update.png` |
| ⬜ | **P5-25** | Figura 81 | Cliente Linux: `ping -c 2 8.8.8.8` funcionando, `nslookup www.google.es 10.2.10.250` dando *timed out* y `nslookup www.google.es 8.8.8.8` respondiendo. | `Documentacio/FASE_1/Imagenes/p5_25_diagnostico_dns.png` |
| ⬜ | **P5-26…** | Figura 82… | Solo si hay incidencias: captura del error y de la comprobación una vez resuelta | `Documentacio/FASE_1/Imagenes/p5_26_incidencia1_error.png`… |

## Datos que hay que pedir al profesorado

- IP del router en el enlace con el switch (`<IP_ROUTER>`).
- IP del switch y máscara de la red de enlace (`<IP_ENLACE_SWITCH>`, `<MÁSCARA_ENLACE>`).
- Puerto del switch al que va conectado el router (`<PUERTO_ROUTER>`).
- DNS que hay que usar si 8.8.8.8 está bloqueado.
- Si el NAT y la ruta de vuelta del router los configura el grupo o ya están hechos.

## Datos que hay que sacar de los equipos

- MAC del Ubuntu Server físico y de ubuntuSRV (`ip a`), para las reservas DHCP.
- IP que reciben Linux Mint (VM) y Linux Mint (físico), para la tabla de resultados.
