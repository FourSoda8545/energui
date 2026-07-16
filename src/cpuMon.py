#
#
#
"""     # Monitor del sistema.
        |>
            |>  Monitor de CPU (sistema).
            
                Obtiene información del procesador y actualiza sysInfo
                
                NO:
                · imprimirá
                · hará logs
                · mostrará mensajes
                SOLO:
                · actualizará los datos
        |>
"""
#
#
#
from pathlib import Path
import psutil
#
#
#
class CpuMon:
#
#
    GOV_PATH = Path(
        "/sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"
    )
#
#
    TEMP_PATH = Path(
        "/sys/class/thermal/"
        "thermal_zone0/temp")
#
#
#
def __init__(self):
    
    self.lastFreq = 0
    
    #    self.lastTemp = 0
    #    self.lastUse = 0
#
#
    def update(self, sysInfo):    #   Actualiza toda la información de CPU.

        # · read() obtendrá todos los datos del sistema una sola vez y devuelve un dicc o lil object.
        # · apply() copiará los valores al modelo (SysInfo).
        #  - feutured: se podrá registrar instantaneas completas del sistema sin modificar los monitores y
        #     si alguna fuente de datos cambia [py-cpuinfo o leer directamente desde (/sys),
        #      solo habrá que modificar read() y apply()].

        cpu = sysInfo.cpu
        self.read(cpu)
        self.apply(sysInfo, cpu)
    
        return sysInfo
#
#
#
    def read(self, cpu):
        
    #   Obtiene todos los datos de CPU en un solo paso.
        
        cpu.data = self.read(cpu.sysInfo)

        cpu.use = self.getUse()

        cpu.freq = self.getFreq()

        cpu.gov = self.getGov()

        cpu.temp = self.getTemp()

        cpu.cores = self.getCores()

        cpu.threads = self.getThreads()
#
#
    def getUse(self):   #   Obtiene el uso total del procesador.

        return psutil.cpu_percent()
#
#
    def getFreq(self):  #   Obtiene la frecuencia actual.

        freq = psutil.cpu_freq()

        if freq is None:

            return 0

        return freq.current
#
#
    def getGov(self):   #   Obtiene el governor activo.

        try:

            return self.GOV_PATH.read_text().strip()

        except Exception:

            return "unknown"
#
#
    def getTemp(self):  #   Obtiene la temperatura del procesador.

        """
        Temperatura del procesador.
        """
        
        try:

            sensors = psutil.sensors_temperatures()

            for values in sensors.values():

                if values:

                    return values[0].current

        except Exception:

            pass

        return 0
#
#
    def getCores(self): #   Obtiene el número de núcleos físicos.
        
        """
        Núcleos Físicos.
        """
        
        return psutil.cpu_count(False)
#
#
    def getThreads(self):   #   Obtiene el número de hilos (threads) del procesador.
        
        """
        Hilos Disponibles.
        """
        
        return psutil.cpu_count(True)
    
#

#

    #
    #
    #
        """
        sysInfo["cpu"] = psutil.cpu_percent(    # Actualiza la información del procesador.
            interval=1,
            percpu=True
        )

        sysInfo["freq"] = psutil.cpu_freq()

        sysInfo["temp"] = psutil.sensors_temperatures().get(
            "coretemp",
            []
        )

        sysInfo["uptime"] = datetime.now() - datetime.fromtimestamp(
            psutil.boot_time()
        )        # CPU Usage
        sysInfo.cpu.use = psutil.cpu_percent(interval=1, percpu=True)        # CPU Usage
        sysInfo.cpu.use = psutil.cpu_percent(interval=1, percpu=True)        # CPU Usage
        sysInfo.cpu.use = psutil.cpu_percent(interval=1, percpu=True)        # CPU Usage
        sysInfo.cpu.use = psutil.cpu_percent(interval=1, percpu=True)        # CPU Usage (average)
        sysInfo.cpu.use = psutil.cpu_percent(interval=1)        # CPU Frequency
        sysInfo.cpu.freq = psutil.cpu_freq()        # CPU Temperature
        sysInfo.cpu.temp = psutil.sensors_temperatures().get("coretemp", [])        # System Uptime
        sysInfo.cpu.uptime = datetime.now() - datetime.fromtimestamp(psutil.boot_time())
        """
#
#






#
#
#
        """
    def __init__(self, root):

        self.root = Path(root)

        self.sysInfo = {}

    def update(self):

        
        # Actualiza la información del procesador.
        

        self.sysInfo["cpu"] = psutil.cpu_percent(
            interval=1,
            percpu=True
        )

        self.sysInfo["freq"] = psutil.cpu_freq()

        self.sysInfo["temp"] = psutil.sensors_temperatures().get(
            "coretemp",
            []
        )

        self.sysInfo["uptime"] = datetime.now() - datetime.fromtimestamp(
            psutil.boot_time()
        )
        """
#
#
#
