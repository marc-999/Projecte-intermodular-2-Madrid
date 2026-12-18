 <div align="center">

<img src="../../assets/banner_fase2.svg" alt="Projecte Intermodular · Fase 2" width="100%">

# PROJECTE INTERMODULAR

### Fase 2 · Servicio DNS y réplica de zonas entre sedes

**Enric Soler i Godes** · 2º ASIX
**Grupo Madrid**

</div>

<img src="../../assets/divider.svg" width="100%" alt="">

## Índice

- [Práctica 6. Despliegue del servicio DNS y réplica de zonas](#práctica-6-despliegue-del-servicio-dns-y-réplica-de-zonas)
  - [6.1 Planificación del servicio DNS](#61-planificación-del-servicio-dns)
  - [6.2 IP fija en Ubuntu Server](#62-ip-fija-en-ubuntu-server)
  - [6.3 Instalación de BIND9](#63-instalación-de-bind9)
  - [6.4 Configuración del servidor primario](#64-configuración-del-servidor-primario)
  - [6.5 Comprobación y arranque de la zona](#65-comprobación-y-arranque-de-la-zona)
  - [6.6 Delegación desde la zona padre](#66-delegación-desde-la-zona-padre)
  - [6.7 Consultas desde el cliente](#67-consultas-desde-el-cliente)
  - [6.8 Servidor secundario en Oviedo](#68-servidor-secundario-en-oviedo)
  - [6.9 Restricción de las transferencias de zona](#69-restricción-de-las-transferencias-de-zona)
  - [6.10 Réplica de un cambio en la zona](#610-réplica-de-un-cambio-en-la-zona)
  - [6.11 Zonas de las otras sedes](#611-zonas-de-las-otras-sedes)
  - [6.12 Prueba de caída del primario](#612-prueba-de-caída-del-primario)
  - [6.13 Diagnóstico y resolución de incidencias](#613-diagnóstico-y-resolución-de-incidencias)

<img src="../../assets/divider.svg" width="100%" alt="">

# Práctica 6. Despliegue del servicio DNS y réplica de zonas

Con la red de la sede ya conectada, en esta práctica se monta el servicio **DNS** de Madrid. La máquina virtual Ubuntu Server será el servidor **primario** de la zona `madrid.pi.com`, y el servidor de Oviedo guardará una copia como **secundario**, de modo que los nombres se sigan resolviendo aunque el nuestro se caiga.

### 6.1 Planificación del servicio DNS

**Servidores**

| Servidor | Función | Nombre DNS | IP |
|:--|:--|:--|:--|
| **ubuntuSRV** (`srv-ubuntu`) | Primario de `madrid.pi.com` | `ns1.madrid.pi.com` | 10.2.10.10/24 |
| **Oviedo** (`srv-oviedo`) | Secundario de las zonas de las sedes | `ns2.madrid.pi.com` | 192.168.1.100 |

**Registros de la zona**

| Nombre | Tipo | Valor | Uso |
|:--|:-:|:--|:--|
| `@` | NS | `ns1.madrid.pi.com` y `ns2.madrid.pi.com` | Servidores DNS de la zona |
| `ns1` | A | 10.2.10.10 | Ubuntu Server (primario) |
| `ns2` | A | 192.168.1.100 | Servidor de Oviedo (secundario) |
| `@` | MX 10 | `mail.madrid.pi.com` | Servidor de correo del dominio |
| `mail` | A | 10.2.10.99 | IP del servidor de correo |
| `proxmox` | A | 10.2.10.1 | Host Proxmox |
| `ws2025` | A | 10.2.10.11 | Windows Server 2025 |
| `switch` | A | 10.2.10.254 | Switch Cisco (puerta de enlace de la VLAN 210) |
| `mint` | A | 10.2.99.10 | Cliente Linux Mint |
| `prueba` | A | 10.2.10.50 | Registro para probar la réplica |
| `intranet` | CNAME | `ns1.madrid.pi.com` | Alias de `ns1` |

**Esquema del servicio**

Las líneas continuas son la conexión de red y las discontinuas, la réplica de la zona:

```mermaid
flowchart TB
    C["Linux Mint<br/>cliente de pruebas"]
    U["ubuntuSRV<br/>10.2.10.10<br/>ns1 · DNS primario"]
    SW["Switch Cisco 3560 (capa 3)"]
    R["Router Cisco"]
    O["srv-oviedo<br/>192.168.1.100<br/>ns2 · DNS secundario"]
    C --- SW
    U --- SW
    SW --- R
    R --- O
    U -.->|"1. Aviso de cambio (NOTIFY)<br/>2. Copia de la zona (AXFR)"| O
    classDef sw fill:#A6112E,stroke:#5E0718,color:#fff
    class SW sw
```

**Jerarquía DNS**

El nombre `madrid.pi.com` cuelga de la zona padre `pi.com`. La zona padre no guarda los registros de Madrid, solo dice qué servidores son los responsables (delegación). Así es el camino de una consulta desde el cliente:

> [!IMPORTANT]
> **PENDIENTE:** completar la IP del servidor de la zona padre y del resolvedor de pruebas cuando estén confirmadas, y borrar este aviso.

```mermaid
flowchart TB
    P["Zona padre · pi.com<br/>servidor: IP_PADRE"]
    Z["Zona madrid.pi.com"]
    NS1["ns1 · 10.2.10.10<br/>primario (ubuntuSRV)"]
    NS2["ns2 · 192.168.1.100<br/>secundario (Oviedo)"]
    C["Cliente Linux Mint<br/>10.2.99.10"]
    R["Resolvedor de pruebas<br/>IP_RESOLVEDOR"]
    P -->|"Delegación: NS + A de apoyo"| Z
    Z --- NS1
    Z --- NS2
    C -->|"1. Pregunta"| R
    R -->|"2. ¿Quién lleva madrid.pi.com?"| P
    R -->|"3. Pregunta el nombre"| NS1
```

### 6.2 IP fija en Ubuntu Server

Un servidor DNS tiene que estar siempre en la misma dirección, así que **ubuntuSRV** deja de recibir la IP por DHCP y pasa a tener la **10.2.10.10**, fuera del rango que reparte el Windows Server (.100 – .200). En el archivo de Netplan se desactiva `dhcp4` y se indican la IP, la puerta de enlace (10.2.10.254) y los DNS del centro (10.239.3.7 y 10.239.3.8).

<p align="center"><img src="Imagenes/p1_01_netplan_ubuntusrv.jpg" alt="Configuración de Netplan en Ubuntu Server" width="600"><br><sub><em>Figura 1. Configuración de Netplan en Ubuntu Server</em></sub></p>

Se aplican los cambios y se comprueba con `ip a` que la interfaz `ens18` ya tiene la 10.2.10.10/24.

```
$ sudo netplan apply
$ ip a
```

<p align="center"><img src="Imagenes/p1_02_ip_a_ubuntusrv.jpg" alt="ip a en Ubuntu Server con la IP fija" width="700"><br><sub><em>Figura 2. ip a en Ubuntu Server con la IP fija</em></sub></p>

### 6.3 Instalación de BIND9

Se instala **BIND9**, el servidor DNS, junto con sus utilidades: `bind9-utils` (comprobación de la configuración) y `bind9-dnsutils` (`dig` y `nslookup`).

```
$ sudo apt install bind9 bind9-utils bind9-dnsutils
```

<p align="center"><img src="Imagenes/p1_03_instalar_bind9.jpg" alt="Instalación de BIND9" width="700"><br><sub><em>Figura 3. Instalación de BIND9</em></sub></p>

Con `systemctl status bind9` se ve que el servicio está activo (`active (running)`) y habilitado para arrancar con el sistema (`enabled`).

```
$ systemctl status bind9
```

<p align="center"><img src="Imagenes/p1_04_estado_bind9.jpg" alt="Estado del servicio BIND9" width="700"><br><sub><em>Figura 4. Estado del servicio BIND9</em></sub></p>

### 6.4 Configuración del servidor primario

**Opciones generales.** En `/etc/bind/named.conf.options` se define cómo se comporta el servidor:

| Opción | Valor | Motivo |
|:--|:--|:--|
| `recursion` | `no` | Solo responde de su propia zona, no busca nombres de Internet para los clientes |
| `allow-transfer` | `none` | Por defecto nadie puede copiar las zonas; se permite después solo a Oviedo |
| `listen-on` | `any` | Escucha en todas las direcciones IPv4 del servidor |
| `listen-on-v6` | `none` | No se usa IPv6 |
| `dnssec-validation` | `auto` | Valor por defecto |

```
$ sudo nano /etc/bind/named.conf.options
```

<p align="center"><img src="Imagenes/p1_05_named_conf_options.jpg" alt="Opciones generales de BIND9" width="600"><br><sub><em>Figura 5. Opciones generales de BIND9</em></sub></p>

**Declaración de la zona.** En `/etc/bind/named.conf.local` se declara `madrid.pi.com` como zona **primaria** y se indica el archivo con sus registros. Con `allow-transfer` solo se deja copiar la zona a Oviedo (192.168.1.100), y con `also-notify` se le avisa cada vez que hay un cambio.

```
$ sudo nano /etc/bind/named.conf.local
```

<p align="center"><img src="Imagenes/p1_06_named_conf_local.jpg" alt="Declaración de la zona madrid.pi.com" width="600"><br><sub><em>Figura 6. Declaración de la zona madrid.pi.com</em></sub></p>

**Archivo de zona.** En `/etc/bind/db.madrid.pi.com` se escriben los registros planificados en el apartado 6.1. El registro SOA contiene los datos que usa el secundario para saber cuándo tiene que actualizarse:

| Campo | Valor | Significado |
|:--|:--|:--|
| Serie | 2026121101 | Versión de la zona: fecha y número de cambio del día. Hay que subirla en cada cambio |
| Refresh | 300 s | Cada 5 minutos el secundario pregunta si hay una versión nueva |
| Retry | 120 s | Si el primario no contesta, vuelve a probar a los 2 minutos |
| Expire | 604800 s | Sin contacto con el primario, el secundario sigue respondiendo 7 días |
| TTL negativo | 3600 s | Tiempo que se recuerda que un nombre no existe |

```
$ sudo nano /etc/bind/db.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_07_zona_madrid.jpg" alt="Archivo de la zona madrid.pi.com" width="600"><br><sub><em>Figura 7. Archivo de la zona madrid.pi.com</em></sub></p>

### 6.5 Comprobación y arranque de la zona

Antes de reiniciar el servicio se revisa la sintaxis. `named-checkconf` no muestra nada, que significa que no hay errores, y `named-checkzone` carga la zona con la serie 2026121101 y devuelve `OK`. Después se reinicia `named` y se pregunta al servidor por el registro SOA: responde `NOERROR` con la marca `aa` (*authoritative answer*), es decir, contesta como responsable de la zona.

```
$ sudo named-checkconf
$ sudo named-checkzone madrid.pi.com /etc/bind/db.madrid.pi.com
$ sudo systemctl restart named
$ sudo systemctl status named
$ dig @10.2.10.10 madrid.pi.com SOA
```

<p align="center"><img src="Imagenes/p1_08_comprobacion_zona.jpg" alt="Comprobación de la zona y consulta del registro SOA" width="700"><br><sub><em>Figura 8. Comprobación de la zona y consulta del registro SOA</em></sub></p>

### 6.6 Delegación desde la zona padre

> [!IMPORTANT]
> **PENDIENTE:** este apartado se completa cuando esté hecha la delegación en el servidor de `pi.com`. Hay que cambiar `IP_PADRE` y `IP_RESOLVEDOR`, poner las capturas y borrar este aviso.

Para que cualquier equipo pueda llegar a `madrid.pi.com` sin preguntar directamente a nuestro servidor, la zona padre `pi.com` tiene que delegar en él. En el archivo de la zona padre se añaden dos registros NS, que dicen qué servidores llevan la zona, y dos registros A de apoyo (*glue*), que dan la IP de esos servidores. Sin los registros A, el resolvedor sabría el nombre `ns1.madrid.pi.com` pero no podría preguntarle, porque su IP está dentro de la misma zona que intenta resolver.

```
madrid       IN  NS  ns1.madrid.pi.com.
madrid       IN  NS  ns2.madrid.pi.com.
ns1.madrid   IN  A   10.2.10.10
ns2.madrid   IN  A   192.168.1.100
```

Se pregunta al servidor padre por la zona de Madrid. No responde con autoridad (no aparece el flag `aa`), sino que devuelve una **referencia**: en la sección AUTHORITY los NS de `madrid.pi.com` y en la sección ADDITIONAL sus IP.

```
$ dig @IP_PADRE madrid.pi.com NS +norecurse
```

<p align="center"><img src="Imagenes/p1_25_consulta_padre.jpg" alt="Referencia del servidor padre hacia madrid.pi.com" width="700"><br><sub><em>Figura 9. Referencia del servidor padre hacia madrid.pi.com</em></sub></p>

Después, desde el cliente se resuelve un nombre de la sede a través del resolvedor de pruebas, que sigue la delegación hasta nuestro servidor y devuelve la IP correcta.

```
$ dig @IP_RESOLVEDOR ws2025.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_26_resolucion_delegacion.jpg" alt="Resolución desde el cliente a través de la delegación" width="700"><br><sub><em>Figura 10. Resolución desde el cliente a través de la delegación</em></sub></p>

| Prueba | Cliente | Servidor consultado | Valor esperado | Resultado |
|:--|:--|:--|:--|:--|
| `madrid.pi.com` NS | Linux Mint (10.2.99.10) | IP_PADRE | Referencia a `ns1` y `ns2` con sus IP | PENDIENTE |
| `ws2025.madrid.pi.com` A | Linux Mint (10.2.99.10) | IP_RESOLVEDOR | 10.2.10.11 | PENDIENTE |

### 6.7 Consultas desde el cliente

Desde el cliente físico Linux Mint (`madrid-All-Series`, 10.2.99.10) se comprueba cada tipo de registro con `dig` y `nslookup`, indicando siempre nuestro servidor (10.2.10.10). En todas las pruebas el valor obtenido coincide con el que se esperaba según el archivo de zona:

| Nombre consultado | Tipo | Servidor consultado | Herramienta | Valor esperado | Valor obtenido |
|:--|:-:|:--|:--|:--|:--|
| `ns1.madrid.pi.com` | A | 10.2.10.10 | `dig` | 10.2.10.10 | 10.2.10.10 ✅ |
| `proxmox.madrid.pi.com` | A | 10.2.10.10 | `dig` y `nslookup` | 10.2.10.1 | 10.2.10.1 ✅ |
| `ws2025.madrid.pi.com` | A | 10.2.10.10 | `dig` y `nslookup` | 10.2.10.11 | 10.2.10.11 ✅ |
| `intranet.madrid.pi.com` | CNAME | 10.2.10.10 | `dig` y `nslookup` | `ns1.madrid.pi.com` → 10.2.10.10 | `ns1.madrid.pi.com` → 10.2.10.10 ✅ |
| `madrid.pi.com` | MX | 10.2.10.10 | `dig` y `nslookup` | 10 `mail.madrid.pi.com` → 10.2.10.99 | 10 `mail.madrid.pi.com` → 10.2.10.99 ✅ |

**Servidor de nombres**

```
$ dig @10.2.10.10 ns1.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_09_dig_ns1.jpg" alt="Consulta de ns1 desde el cliente" width="600"><br><sub><em>Figura 11. Consulta de ns1 desde el cliente</em></sub></p>

**Registros A**

```
$ dig @10.2.10.10 proxmox.madrid.pi.com A
$ nslookup proxmox.madrid.pi.com 10.2.10.10
```

<p align="center"><img src="Imagenes/p1_10_consulta_proxmox.jpg" alt="Consulta de proxmox con dig y nslookup" width="600"><br><sub><em>Figura 12. Consulta de proxmox con dig y nslookup</em></sub></p>

```
$ dig @10.2.10.10 ws2025.madrid.pi.com A
$ nslookup ws2025.madrid.pi.com 10.2.10.10
```

<p align="center"><img src="Imagenes/p1_11_consulta_ws2025.jpg" alt="Consulta de ws2025 con dig y nslookup" width="600"><br><sub><em>Figura 13. Consulta de ws2025 con dig y nslookup</em></sub></p>

**Registro CNAME.** Al preguntar por `intranet`, el servidor devuelve dos respuestas: que es un alias de `ns1` y la IP de `ns1`.

```
$ dig @10.2.10.10 intranet.madrid.pi.com
$ nslookup intranet.madrid.pi.com 10.2.10.10
```

<p align="center"><img src="Imagenes/p1_12_consulta_intranet.jpg" alt="Consulta del alias intranet" width="600"><br><sub><em>Figura 14. Consulta del alias intranet</em></sub></p>

**Registro MX.** El correo del dominio va a `mail.madrid.pi.com`, con prioridad 10. `dig` añade además la IP de ese servidor en la sección adicional.

```
$ dig @10.2.10.10 madrid.pi.com MX
$ nslookup -type=MX madrid.pi.com 10.2.10.10
```

<p align="center"><img src="Imagenes/p1_13_consulta_mx.jpg" alt="Consulta del registro MX" width="600"><br><sub><em>Figura 15. Consulta del registro MX</em></sub></p>

### 6.8 Servidor secundario en Oviedo

Primero se comprueba que hay conexión entre los dos servidores. El `ping` a 192.168.1.100 responde sin pérdida de paquetes y con un TTL de 62, dos menos que los 64 con los que salen los paquetes de un Linux, porque atraviesan el router y el switch de capa 3. Después se entra por SSH con el usuario `oviedo`.

```
$ ping 192.168.1.100
$ ssh oviedo@192.168.1.100
```

<p align="center"><img src="Imagenes/p1_14_ping_ssh_oviedo.jpg" alt="Ping y conexión SSH al servidor de Oviedo" width="700"><br><sub><em>Figura 16. Ping y conexión SSH al servidor de Oviedo</em></sub></p>

En su `/etc/bind/named.conf.local` se añade `madrid.pi.com` como zona **secundaria**: su primario es 10.2.10.10 y la copia se guarda en `/var/cache/bind/db.madrid.pi.com`. En el mismo archivo están las zonas de Bilbao y Valencia, escritas con `slave` y `masters`, que son los nombres antiguos de `secondary` y `primaries`.

```
zone "madrid.pi.com" {
    type secondary;
    primaries { 10.2.10.10; };
    file "/var/cache/bind/db.madrid.pi.com";
};
```

<p align="center"><img src="Imagenes/p1_15_secundario_oviedo.jpg" alt="Zonas secundarias en el servidor de Oviedo" width="600"><br><sub><em>Figura 17. Zonas secundarias en el servidor de Oviedo</em></sub></p>

### 6.9 Restricción de las transferencias de zona

Una transferencia de zona (AXFR) entrega todos los nombres e IP de la sede de una sola vez, por eso solo se le permite a Oviedo. Para comprobarlo se pide desde el cliente y el servidor la rechaza con `Transfer failed`.

```
$ dig @10.2.10.10 madrid.pi.com AXFR
```

<p align="center"><img src="Imagenes/p1_16_axfr_denegado.jpg" alt="Transferencia de zona rechazada al cliente" width="600"><br><sub><em>Figura 18. Transferencia de zona rechazada al cliente</em></sub></p>

### 6.10 Réplica de un cambio en la zona

Para probar la réplica se hace un cambio en el primario: el registro `prueba` pasa de la 10.2.10.50 a la **10.2.10.51** y la serie sube de 2026121101 a **2026121102**. Si no se sube la serie, el secundario cree que ya tiene la última versión y no copia nada.

```
$ sudo nano /etc/bind/db.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_17_zona_nueva_serie.jpg" alt="Cambio del registro prueba y de la serie" width="600"><br><sub><em>Figura 19. Cambio del registro prueba y de la serie</em></sub></p>

Se recarga la configuración sin parar el servicio.

```
$ sudo systemctl reload named
```

<p align="center"><img src="Imagenes/p1_18_reload_named.jpg" alt="Recarga del servicio named" width="600"><br><sub><em>Figura 20. Recarga del servicio named</em></sub></p>

Se pregunta el SOA a los dos servidores y ambos devuelven la serie 2026121102. Además, Oviedo ya responde que `prueba` es la 10.2.10.51, así que el cambio se ha copiado sin tocar nada en el secundario. En su respuesta aparece el flag `aa` (*authoritative answer*): aunque no es el primario, Oviedo responde como autoridad de la zona porque tiene una copia completa.

| Servidor | Serie antes del cambio | Serie después del cambio | `prueba.madrid.pi.com` |
|:--|:-:|:-:|:--|
| 10.2.10.10 (primario) | 2026121101 | 2026121102 | 10.2.10.51 |
| 192.168.1.100 (secundario) | 2026121101 | 2026121102 | 10.2.10.51 (flag `aa`) |

```
$ dig @10.2.10.10 madrid.pi.com SOA +short
$ dig @192.168.1.100 madrid.pi.com SOA +short
$ dig @192.168.1.100 prueba.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_19_replica_soa.jpg" alt="Misma serie en los dos servidores y registro replicado" width="700"><br><sub><em>Figura 21. Misma serie en los dos servidores y registro replicado</em></sub></p>

El registro del primario muestra todo el proceso (las horas están en UTC, una menos que en España):

```
$ sudo journalctl -u named | grep -i transfer
```

<p align="center"><img src="Imagenes/p1_20_registro_transferencias.jpg" alt="Transferencias en el registro de named" width="820"><br><sub><em>Figura 22. Transferencias en el registro de named</em></sub></p>

| Hora (UTC) | Origen | Qué pasa |
|:-:|:--|:--|
| 08:56:06 | 192.168.1.100 | Oviedo descarga la zona completa (AXFR), serie 2026121101 |
| 08:57:06 – 08:57:46 | 10.2.10.200 y 10.2.10.10 | Cuatro peticiones AXFR denegadas (`denied`), porque no vienen de Oviedo |
| 09:00:00 | 192.168.1.100 | Oviedo vuelve a descargar la zona completa, serie 2026121101 |
| 09:00:19 | 192.168.1.100 | Oviedo se actualiza a la serie 2026121102 |

En la última, Oviedo pide solo los cambios (IXFR), pero el primario no guarda un historial de la zona y se la envía entera (`falling back to AXFR`). La actualización llega a los 19 segundos de la copia anterior, sin esperar a los 300 del *refresh*, gracias al aviso que envía el primario.

### 6.11 Zonas de las otras sedes

El servidor de Oviedo es también el secundario de las demás sedes. Se le pregunta el SOA de cada una para ver cuáles tiene ya configuradas:

```
$ dig @192.168.1.100 valencia.pi.com SOA +short
$ dig @192.168.1.100 madrid.pi.com SOA +short
$ dig @192.168.1.100 sevilla.pi.com SOA +short
$ dig @192.168.1.100 bilbao.pi.com SOA +short
```

<p align="center"><img src="Imagenes/p1_21_zonas_otras_sedes.jpg" alt="Consulta del SOA de todas las sedes en Oviedo" width="700"><br><sub><em>Figura 23. Consulta del SOA de todas las sedes en Oviedo</em></sub></p>

**Tabla conjunta de validación**

> [!IMPORTANT]
> **PENDIENTE:** pedir a cada grupo la serie de su primario, consultar en Oviedo un registro de cada zona (`dig @192.168.1.100 <nombre>.<zona>`) y repetir la consulta de Sevilla cuando esté configurada. Después, borrar este aviso.

| Zona | Primario | Serie en el primario | Serie en el secundario | Registro comprobado y resultado |
|:--|:--|:-:|:-:|:--|
| `valencia.pi.com` | 10.1.10.2 | PENDIENTE | 2026121103 | PENDIENTE |
| `madrid.pi.com` | 10.2.10.10 | 2026121102 | 2026121102 | `prueba.madrid.pi.com` → 10.2.10.51 ✅ |
| `sevilla.pi.com` | PENDIENTE | PENDIENTE | Sin respuesta | Zona todavía no configurada en Oviedo |
| `bilbao.pi.com` | 10.4.20.20 | PENDIENTE | 2026121102 | PENDIENTE |

### 6.12 Prueba de caída del primario

Por último se comprueba para qué sirve tener un secundario. Se para `named` en Ubuntu Server y se pregunta por `prueba.madrid.pi.com` a los dos servidores:

| Paso | Servidor consultado | Resultado |
|:--|:--|:--|
| Primario parado | 10.2.10.10 | `connection refused`, no responde |
| Primario parado | 192.168.1.100 | Responde 10.2.10.51 |
| Primario arrancado de nuevo | 10.2.10.10 | Vuelve a responder 10.2.10.51 |

```
$ sudo systemctl stop named
$ dig @10.2.10.10 prueba.madrid.pi.com
$ dig @192.168.1.100 prueba.madrid.pi.com
$ sudo systemctl start named
$ dig @10.2.10.10 prueba.madrid.pi.com
```

<p align="center"><img src="Imagenes/p1_22_caida_primario.jpg" alt="Consultas con el primario parado y después de arrancarlo" width="700"><br><sub><em>Figura 24. Consultas con el primario parado y después de arrancarlo</em></sub></p>

Con el primario caído, los nombres de la sede se siguen resolviendo desde Oviedo, que contesta con el flag `aa`, es decir, como autoridad de la zona. Al arrancar otra vez `named`, el primario vuelve a responder con normalidad.

### 6.13 Diagnóstico y resolución de incidencias

Durante la práctica han aparecido estas incidencias:

| Incidencia | Causa | Solución |
|:--|:--|:--|
| `dig ns1.madrid.pi.com` devuelve 10.20.10.10 en lugar de 10.2.10.10 | No contesta nuestro DNS, sino el propio cliente (127.0.0.53, con TTL 0), que tiene una entrada local con la IP mal escrita | Se pregunta directamente al servidor con `@10.2.10.10`, que da la IP correcta (figura 11) |
| Oviedo responde `REFUSED` al preguntarle por `madrid.pi.com` | El secundario todavía no tenía cargada la zona | Tras la transferencia de las 09:00:00 ya responde con la misma serie que el primario (figura 21) |
| `FORMERR` y `resolver priming query complete: failure` al arrancar `named` | BIND intenta contactar con los servidores raíz de Internet y no recibe una respuesta válida | No afecta al servicio: con `recursion no` el servidor solo responde de su propia zona |
| `WARNING: recursion requested but not available` en las consultas | `dig` pide recursión por defecto y el servidor la tiene desactivada | No es un error, es el resultado esperado de `recursion no` |

<p align="center"><img src="Imagenes/p1_23_dig_resolvedor_local.jpg" alt="Respuesta del resolvedor local del cliente" width="600"><br><sub><em>Figura 25. Respuesta del resolvedor local del cliente (127.0.0.53)</em></sub></p>

<p align="center"><img src="Imagenes/p1_24_soa_refused.jpg" alt="Oviedo rechaza la consulta antes de tener la zona" width="600"><br><sub><em>Figura 26. Oviedo rechaza la consulta antes de tener la zona</em></sub></p>

<p align="right"><a href="#índice">⬆️ Volver al índice</a></p>

<img src="../../assets/divider.svg" width="100%" alt="">

<img src="../../assets/footer.svg" width="100%" alt="">

