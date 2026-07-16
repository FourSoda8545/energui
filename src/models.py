#
#
#
"""
        |>  Formatea la salida de los datos de la CPU (sistema).
        
            |><|    Modelos auxiliares y funciones de formato.
                
            |<>|    Centraliza la conversión de unidades para mantener una salida
                    consistente en toda la aplicación.
"""
#
#
#
from math import floor
from dataclasses import dataclass
#
#
#
class ByteFmt:

    UNIT = (
        "B",
        "KB",
        "MB",
        "GB",
        "TB"
    )

    @staticmethod
    def fmt(size):

        size = float(size)

        idx = 0

        while size >= 1024 and idx < len(ByteFmt.UNIT) - 1:

            size /= 1024

            idx += 1

        return f"{size:.2f} {ByteFmt.UNIT[idx]}"
#
class TempFmt:

    @staticmethod
    def fmt(temp):

        return f"{temp:.1f} °C"
#
class FreqFmt:

    @staticmethod
    def fmt(freq):

        if freq >= 1000:

            return f"{freq / 1000:.2f} GHz"

        return f"{freq:.0f} MHz"
#
class TimeFmt:

    @staticmethod
    def fmt(sec):

        if sec <= 0:

            return "--"

        hour = floor(sec / 3600)

        minute = floor((sec % 3600) / 60)

        return f"{hour}h {minute}m"
#
class PercentFmt:

    @staticmethod
    def fmt(val):

        return f"{val:.1f} %"
#
#    v1.1.3
#
@dataclass(slots=True)
class MonData:
    """
    Clase base para los datos obtenidos por un monitor.
    """
#

#

#

#