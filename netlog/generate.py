"""Create SIMULATED Cisco-style syslog lines (no real network data)."""
import random
from datetime import datetime, timedelta

EVENTS = [
    ("LINK", 3, "UPDOWN", "Interface GigabitEthernet0/{n}, changed state to {state}"),
    ("SYS", 5, "CONFIG_I", "Configured from console by admin on vty0"),
    ("SEC_LOGIN", 4, "LOGIN_FAILED", "Login failed from 10.0.{n}.{h}"),
    ("OSPF", 5, "ADJCHG", "Process 1, Nbr 10.0.0.{h} on GigabitEthernet0/{n} changed state"),
]


def generate(path, lines=2000, seed=42):
    rng = random.Random(seed)
    time = datetime(2026, 1, 1)
    with open(path, "w") as f:
        for _ in range(lines):
            time += timedelta(seconds=rng.randint(10, 600))
            router = rng.choice(["R1", "R2", "R3"])
            facility, severity, code, message = rng.choice(EVENTS)
            message = message.format(n=rng.randint(0, 3), h=rng.randint(1, 254),
                                     state=rng.choice(["up", "down"]))
            f.write(f"{time.isoformat()} {router} %{facility}-{severity}-{code}: {message}\n")
        f.write("this line is corrupted on purpose\n")
