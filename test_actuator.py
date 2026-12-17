from smartlock.actuator import MockLock

def test_mock_lock_unlock_and_lock():
    lock = MockLock()
    assert lock.unlocked is False
    lock.unlock()
    assert lock.unlocked is True
    assert lock.events == 1
    lock.lock()
    assert lock.unlocked is False
