from app.main import greet


def test_greet():
    assert greet("Mario") == "Hola, Mario!"
