#
#
#
"""
        |>
            |> Registro de eventos de Energui.
        |>
"""
#
#
#
from pathlib import Path
from datetime import datetime
#
#
#
class LogMgr:   #   Inicializa el gestor de registro de eventos.
#
#
    def __init__(self, root):   #   Inicializa el gestor de registro de eventos.

        self.root = Path(root)

        self.logDir = self.root / "logs"

        self.logFile = self.logDir / "energui.log"

        self.logDir.mkdir(
            parents=True,
            exist_ok=True
        )
#
#
    def write(self, level, msg):    #    Entrada en el log.

        """
        Escribe una entrada en el log.
        """

        now = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        line = f"[{now}] [{level}] {msg}\n"

        with open(
            self.logFile,
            "a",
            encoding="utf-8"
        ) as file:

            file.write(line)
#
#
    def info(self, msg):   #   Entrada de información en el log.

        self.write(
            "INFO",
            msg
        )
#
#
    def warn(self, msg):    #   Entrada de advertencia en el log.

        self.write(
            "WARN",
            msg
        )
#
#
    def error(self, msg):   #   Entrada de error en el log.

        self.write(
            "ERROR",
            msg
        )
#
#
    def debug(self, msg):   #   Entrada de depuración en el log.
#
#
        self.write(
            "DEBUG",
            msg
        )
# holiwiss
#
        def read(self, lines=100):  #   Lee las últimas líneas del registro.
            
            if not self.logFile.exists():
                
                return []
            
            with open(
                
                self.logFile,
                "r",
                encoding="utf-8"
                
                ) as file:
                
                data = file.readlines()
                
                return data[-lines:]
#
#
        def clear(self):    #    Elimina el contenido del registro.
            
            """
            Elimina el contenido del registro.
            """
        
            if not self.logFile.exists():
            
                return
            
            with open(
                
                self.logFile,
                        
                "w",
                
                encoding="utf-8"
                
                ) as file:
                
                file.write("")
                
                pass
#
#
#




