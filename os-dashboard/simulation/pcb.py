import random

class PCB:
    def __init__(self, process):
        self.pid = process.get("pid")
        self.name = process.get("name")
        self.state = random.choice(["Running", "Waiting", "Ready"])
        self.program_counter = random.randint(1000, 5000)
        self.registers = {
            "AX": random.randint(1, 100),
            "BX": random.randint(1, 100),
            "CX": random.randint(1, 100),
        }

    def to_dict(self):
        return {
            "PID": self.pid,
            "Name": self.name,
            "State": self.state,
            "PC": self.program_counter,
            "Registers": self.registers
        }