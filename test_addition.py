from addition import add_two

def test_add():
    assert add_two(2,3) == 5
    assert add_two(4,8) == 12
    assert add_two(-3,-6) == -9