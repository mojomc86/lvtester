from lvtester.device import LVTester

device = LVTester()
commands = ["*IDN?", "VOLT 48", "VOLT?","VOLT 99", "VOLT abc", "HALLO", "VOLT", "", "VOLT -1", "VOLT 60", "VOLT nan", "OUTPUT MAYBE"]
for command in commands:
    print(command, "-->", device.handle(command))