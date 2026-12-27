import json
from pathlib import Path

from doorman.euclid import euclidean

THRESHOLD = 0.6


class GuestList:
    def __init__(self, path: Path):
        self.path = path
        self.guests = json.loads(path.read_text()) if path.exists() else {}

    def enroll(self, name: str, descriptor: list[float]) -> None:
        self.guests[name] = descriptor
        self.path.write_text(json.dumps(self.guests))

    def verify(self, name: str, descriptor: list[float]) -> tuple[bool, float]:
        distance = euclidean(self.guests[name], descriptor)
        return distance < THRESHOLD, distance

    def identify(self, descriptor: list[float]) -> tuple[str | None, float]:
        distances = {name: euclidean(saved, descriptor) for name, saved in self.guests.items()}
        closest = min(distances, key=distances.get)
        distance = distances[closest]
        return (closest if distance < THRESHOLD else None), distance
