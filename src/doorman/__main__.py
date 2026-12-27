import argparse
import sys
from pathlib import Path

from doorman.euclid import euclidean
from doorman.faces import crop, describe
from doorman.guest_list import THRESHOLD, GuestList


def compare(first: str, second: str) -> int:
    face_a, face_b = crop(first), crop(second)
    pixels = euclidean(face_a.ravel().tolist(), face_b.ravel().tolist())
    distance = euclidean(describe(face_a), describe(face_b))
    print(f"📷 Raw pixels:  {pixels:.0f}")
    print(f"📐 Descriptors: {distance:.4f}")
    print("✅ Same person" if distance < THRESHOLD else "❌ Different people")
    return 0


def enroll(guests: GuestList, name: str, photo: str) -> int:
    guests.enroll(name, describe(crop(photo)))
    print(f"📝 {name} is on the list")
    return 0


def enter(guests: GuestList, name: str, photo: str) -> int:
    if name not in guests.guests:
        print(f"❌ Nobody called {name} on the list")
        return 1
    allowed, distance = guests.verify(name, describe(crop(photo)))
    print(f"✅ Come in, {name}" if allowed else f"❌ You are not {name}", f"({distance:.4f})")
    return 0 if allowed else 1


def guess(guests: GuestList, photo: str) -> int:
    if not guests.guests:
        print("❌ The list is empty")
        return 1
    name, distance = guests.identify(describe(crop(photo)))
    print(f"🤔 Looks like {name}" if name else "🤷 Never seen this face", f"({distance:.4f})")
    return 0 if name else 1


def main() -> int:
    parser = argparse.ArgumentParser(prog="doorman")
    parser.add_argument("--guests", type=Path, default=Path("guests.json"))
    commands = parser.add_subparsers(dest="command", required=True)
    for command, arguments in {
        "compare": ["first", "second"],
        "enroll": ["name", "photo"],
        "enter": ["name", "photo"],
        "guess": ["photo"],
    }.items():
        subparser = commands.add_parser(command)
        for argument in arguments:
            subparser.add_argument(argument)

    options = parser.parse_args()
    try:
        match options.command:
            case "compare":
                return compare(options.first, options.second)
            case "enroll":
                return enroll(GuestList(options.guests), options.name, options.photo)
            case "enter":
                return enter(GuestList(options.guests), options.name, options.photo)
            case "guess":
                return guess(GuestList(options.guests), options.photo)
    except (OSError, ValueError) as error:
        print(f"❌ {error}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
