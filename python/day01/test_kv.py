# Each test is a small robot that uses your store and checks the answer.
# "assert X" means "X must be true, otherwise this test fails".
# pytest finds and runs every function whose name starts with test_.

from kv import KVStore


def test_set_then_get():
    # Put something in, then take a look: is it the same thing?
    s = KVStore()
    s.set("name", "Girish")
    assert s.get("name") == "Girish"


def test_missing_key_gives_none():
    # Asking for a locker that doesn't exist must not crash.
    # This one passes before you start, because an empty method returns None.
    assert KVStore().get("nope") is None


def test_set_overwrites():
    # Setting the same key twice keeps only the newest value.
    s = KVStore()
    s.set("a", 1)
    s.set("a", 2)
    assert s.get("a") == 2


def test_delete():
    # Deleting says True, and afterwards the value is really gone.
    s = KVStore()
    s.set("a", 1)
    assert s.delete("a") is True
    assert s.get("a") is None


def test_delete_missing_key():
    # Deleting something that was never there says False and doesn't crash.
    assert KVStore().delete("nope") is False