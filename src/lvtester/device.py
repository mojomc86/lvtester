import re


class LVTester:
    MAX_VOLTAGE = 60.0
    MAX_CURRENT = 20.0
    NUMBER = re.compile(r"-?[0-9]+(\.[0-9]+)?")

    def __init__(self) -> None:
        self.voltage = 0.0
        self.current_limit = 0.0
        self.output_on = False

    def _parse_float(self, raw: str) -> float | None:
        if not self.NUMBER.fullmatch(raw):
            return None
        return float(raw)

    def _check_limits(self, value: float, max_value: float) -> float | None:
        if not 0 <= value <= max_value:
            return None
        return value

    def _set_voltage(self, raw: str) -> str:
        value = self._parse_float(raw)
        if value is None:
            return "ERR VALUE"
        voltage = self._check_limits(value, self.MAX_VOLTAGE)
        if voltage is None:
            return "ERR RANGE"
        self.voltage = voltage
        return "OK"

    def _set_output(self, raw: str) -> str:
        if raw.upper() not in ["ON", "OFF"]:
            return "ERR UNKNOWN"
        else:
            self.output_on = raw.upper() == "ON"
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
