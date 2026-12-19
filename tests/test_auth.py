from demo_app.auth import hash_password, verify_password


def test_password_hash_and_verify():
    salt, digest = hash_password("CorrectHorseBatteryStaple!")
    assert verify_password("CorrectHorseBatteryStaple!", salt, digest) is True
    assert verify_password("WrongPassword123!", salt, digest) is False
