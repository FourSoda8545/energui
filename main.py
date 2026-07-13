#!/usr/bin/env python3

"""
energui
Autor: Aldo Rojas

Punto de entrada principal del programa.
"""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent

sys.path.append(str(ROOT / "src"))

from cfgMgr import CfgMgr
from logMgr import LogMgr
from dashView import DashView


APP_NAME = "Energui"
APP_VER = "0.1.0"


def initApp():

    cfg = CfgMgr(ROOT)

    log = LogMgr(ROOT)

    log.info(f"{APP_NAME} {APP_VER} iniciado")

    dash = DashView(cfg, log)

    dash.run()


def main():

    try:

        initApp()

    except KeyboardInterrupt:

        print("\nHasta luego.")

    except Exception as err:

        print("\nError crítico:")
        print(err)


if __name__ == "__main__":

    main()



