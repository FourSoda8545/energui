"""
Gestiona la configuración persistente de Energui.
"""

from pathlib import Path
import json


class CfgMgr:

    def __init__(self, root):

        self.root = Path(root)

        self.cfgDir = self.root / "config"

        self.cfgFile = self.cfgDir / "config.json"

        self.cfg = {}

        if self.cfgFile.exists():
            
            self.load()
        
        else:
            
            self.reset()


    def load(self):

        """
        Cargar la configuración desde disco.
        """

        if not self.cfgFile.exists():

            self.save()

            return

        with open(
            self.cfgFile,
            "r",
            encoding="utf-8"
        ) as file:

            self.cfg = json.load(file)


    def save(self):

        """
        Guarda la configuración actual.
        """

        self.cfgDir.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(
            self.cfgFile,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                self.cfg,
                file,
                indent=4,
                sort_keys=True,
                ensure_ascii=False
            )


    def get(self, key, default=None):

        """
        Obtiene un valor.
        """

        return self.cfg.get(key, default)


    def set(self, key, value):

        """
        Actualiza un valor.
        """

        self.cfg[key] = value


    def reset(self):

        """
        Restaura la configuración predeterminada.
        """

        self.cfg = {

            "refreshRate": 1,

            "theme": "dark",

            "profile": "balanced",

            "showTemp": True,

            "showBattery": True,

            "showNet": True,

            "logLevel": "info"
        }

        self.save()
