#
#
#
#
"""
        |>
            |> Modelos.
        |>
"""
#
#
#
from dataclasses import dataclass
from dataclasses import field
#
#
@dataclass(slots=True)
class CpuInfo:          # └──( CPU
    
	use: float = 0.0
	freq: float = 0.0
	gov: str = ""
	temp: float = 0.0
	cores: int = 0
	threads: int = 0
#
@dataclass
class GpuInfo:          # └──( GPU

    use: float = 0.0
    temp: float = 0.0
    memUse: float = 0.0
    memTotal: float = 0.0
#
@dataclass
class RamInfo:          # └──( RAM
    
    use: int = 0
    used: int = 0
    free: int = 0
    total: int = 0
#
@dataclass
class DiskInfo:         # └──( DISK
    
    use: int = 0
    used: int = 0
    free: int = 0
    total: int = 0
    read: int = 0
    write: int = 0
#
@dataclass
class NetInfo:          # └──( NET
    
    up: int = 0
    down: int = 0
    ip: str = ""
    mac: str = ""
    iface: str = ""
#
@dataclass
class BatteryInfo:      # └──( BATTERY
    
    level: int = 0
    time: str = ""
    status: str = ""
    temp: int = 0
    health: int = 0
    cycles: int = 0
    voltage: float = 0.0
    power: float = 0.0
#
@dataclass
class ServiceInfo:      # └──( SERVICE
    
    cpu: bool = False
    tlp: bool = False
    thermald: bool = False
    bluetooth: bool = False
    disk: bool = False
    powerProfile: bool = False
#
@dataclass
class ProfileInfo:      # └──( PROFILE
        
    name: str = "Balanced"
    gov: str = ""
    maxFreq: int = 0
    minFreq: int = 0
#
#                                |   |                                       | iii|
#                                 | |  =====================================  | | i
#                                  | |                oUwUo                  | |i
#                                 | | | ___________________________________ | | |
#                                    | |                                   | |
#
@dataclass
class SysInfo:      # └──( SYSTEM
    cpu: CpuInfo = field(default_factory=CpuInfo)
    gpu: GpuInfo = field(default_factory=GpuInfo)
    ram: RamInfo = field(default_factory=RamInfo)
    disk: DiskInfo = field(default_factory=DiskInfo)
    net: NetInfo = field(default_factory=NetInfo)
    battery: BatteryInfo = field(default_factory=BatteryInfo)
    service: ServiceInfo = field(default_factory=ServiceInfo)
    profile: ProfileInfo = field(default_factory=ProfileInfo)
#


