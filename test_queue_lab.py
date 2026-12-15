from queue_lab import Queue


def test_limit():
    queue = Queue(limit=1)
    assert queue.push("first")
    assert not queue.push("second")


def test_order():
    queue = Queue(limit=2)
    queue.push("first")
    queue.push("second")
    assert queue.pop() == "first"
