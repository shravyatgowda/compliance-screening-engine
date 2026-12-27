from src.engine.screen import dedupe

def test_dedupe():
    assert len(dedupe([{"name": "A ", "country": "IN"}, {"name": "a", "country": "IN"}])) == 1
