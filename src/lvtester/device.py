class LVTester:
    MAX_VOLTAGE = 60.0
    MAX_CURRENT = 20.0

    def __init__(self) -> None:
        self.voltage = 0.0
        self.current_limit = 0.0
        self.output_on = False

    def _check_limits(self, raw: str, max_value: float) -> tuple[float | None, str]:
        try:
            value = float(raw)
        except ValueError:
            return None, "ERR VALUE"
        if not 0 <= value <= max_value:
            return None, "ERR RANGE"
        else:
            return value, "OK"

    def _set_voltage(self, raw: str) -> str:
        value, err_state = self._check_limits(raw, self.MAX_VOLTAGE)
        if value is not None:
            self.voltage = value
        return err_state

    def _set_output(self, raw:str) -> str:
        if raw.upper() not in ["ON","OFF"]:
            return "ERR UNKNOWN"
        else:
            self.output_on = True if raw.upper() == "ON" else False
            return "OK"     

    def _set_current_limit(self, limit: str) -> str:
        value, err_state = self._check_limits(limit, self.MAX_CURRENT)
        if value is not None:
            self.current_limit = value
        return err_state
    
    def handle(self, line: str) -> str:
        parts = line.strip().split()

        if parts == ["*IDN?"]:
            return "BATSIM,V1"
        if parts == ["VOLT?"]:
            return str(self.voltage)
        if len(parts) == 2 and parts[0] == "VOLT":
            return self._set_voltage(parts[1])
        if len(parts) == 2 and parts[0] == "CURR:LIM":
            return self._set_current_limit(parts[1])
        if len(parts) == 2 and parts[0] == "OUTP":
            return self._set_output(parts[1])
        return "ERR UNKNOWN"