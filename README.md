# Energui

Administrador de rendimiento y energía para Linux.

---

## Descripción

Energui es una aplicación desarrollada en Python para monitorear y administrar el rendimiento del sistema desde una interfaz de terminal moderna.

Su objetivo es reunir en una sola herramienta información sobre CPU, memoria, almacenamiento, batería, temperatura y perfiles de energía.

El proyecto está orientado principalmente a distribuciones basadas en Debian, especialmente Kali Linux.

---

## Características

- Dashboard en tiempo real.
- Monitoreo de CPU.
- Monitoreo de RAM.
- Monitoreo de Disco.
- Monitoreo de Red.
- Temperaturas.
- Frecuencia del procesador.
- Gestión de perfiles de energía.
- Diagnóstico automático.
- Registro de eventos.
- Configuración persistente.

---

## Tecnologías

- Python 3
- Textual
- psutil
- systemd
- TLP
- Thermald

---

## Instalación

```bash
git clone https://github.com/USUARIO/energui.git

cd energui

chmod +x setup.sh

./setup.sh
```

---

## Ejecución

```bash
source .venv/bin/activate

python main.py
```

---

## Estructura

```
energui/

assets/

config/

logs/

src/

tests/

main.py

setup.sh
```

---

## Estado

Versión inicial en desarrollo.

---

## Licencia

MIT License
