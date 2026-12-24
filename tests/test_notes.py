import storage

def test_load_not_list_json(tmp_path, monkeypatch):
    bad_file = tmp_path / "bad_notes.json"
    bad_file.write_text("{}", encoding="utf-8")
    monkeypatch.setattr(storage, "DATA_FILE", str(bad_file))
    assert storage.load_notes() == []

from cli import search_notes, filter_notes, parse_tags

SAMPLE = [
    {"id": 1, "title": "Git Flow", "text": "ветки", "category": "Учёба", "tags": ["git", "scrum"]},
    {"id": 2, "title": "Список покупок", "text": "хлеб", "category": "Дом", "tags": ["быт"]}
]

def test_search():
    res = search_notes(SAMPLE, "git")
    assert len(res) == 1 and res[0]["id"] == 1

def test_search_empty():
    assert search_notes(SAMPLE, "   ") == []

def test_filter_category():
    assert len(filter_notes(SAMPLE, category="дом")) == 1

def test_filter_tag():
    assert len(filter_notes(SAMPLE, tag="scrum")) == 1

def test_parse_tags():
    assert parse_tags("git, scrum, , xp") == ["git", "scrum", "xp"]