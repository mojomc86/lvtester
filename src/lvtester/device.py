class LVTester: 
    MAX_VOLTAGE = 60.0
    MAX_CURRENT = 20.0

    def __init__(self) -> None:
        self.voltage = 0.0
        self.current_linit = 0.0
        self.output_on = False

    def _set_voltage(self, raw: str) -> str:
        try:
            volt = float(raw)
            if 0 < volt < self.MAX_VOLTAGE:
                self.voltage = volt
                return "Voltage set to {} V".format(volt)
            else:
                return "Requested voltage outside Limits --> Set Voltage denied!"

        except ValueError:
                return "ERR VALUE"
            
    def handle(self, line: str) -> str:
        parts = line.strip().split()

        if parts == ["*IDN?"]:
            return "BATSIM,V1"
        if parts == ["VOLT?"]:
            return str(self.voltage)
        if len(parts) == 2 and parts[0] == "VOLT":
            return self._set_voltage(parts[1])
        
        return "ERR UNKNOWN"


