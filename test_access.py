from smartlock.access import is_authorized_label

def test_known_user_authorized():
    assert is_authorized_label("user_01", ["user_01", "user_02"])

def test_unknown_user_denied():
    assert not is_authorized_label("unknown", ["user_01"])

def test_none_denied():
    assert not is_authorized_label(None, ["user_01"])
