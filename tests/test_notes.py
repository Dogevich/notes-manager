from storage import load_notes

def test_load_empty():
    assert isinstance(load_notes(), list)