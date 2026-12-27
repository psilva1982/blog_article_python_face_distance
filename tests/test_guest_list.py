import pytest

from doorman.guest_list import GuestList


@pytest.fixture
def guests(tmp_path):
    guests = GuestList(tmp_path / "guests.json")
    guests.enroll("ana", [0.0, 0.0])
    guests.enroll("bia", [1.0, 0.0])
    return guests


def test_lets_in_a_face_that_is_close_enough(guests):
    assert guests.verify("ana", [0.3, 0.4]) == (True, 0.5)


def test_turns_away_a_face_on_the_threshold(guests):
    allowed, _ = guests.verify("ana", [0.6, 0.0])
    assert not allowed


def test_guesses_the_closest_guest(guests):
    name, _ = guests.identify([0.9, 0.1])
    assert name == "bia"


def test_admits_it_does_not_know_a_stranger(guests):
    name, _ = guests.identify([5.0, 5.0])
    assert name is None


def test_remembers_guests_after_a_restart(guests):
    assert GuestList(guests.path).guests == guests.guests
