from lvtester.device import LVTester

device = LVTester()
commands = [
    "*IDN?",
    "VOLT 48",
    "VOLT?",
    "VOLT 99",
    "VOLT abc",
    "HALLO",
    "VOLT",
    "",
    "VOLT -1",
    "VOLT 60",
    "VOLT nan",
    "OUTP MAYBE",
    "OUTP OFF",
]
for command in commands:
    print(command, "-->", device.handle(command))

print("\n\nOutput: ", device.output_on)
