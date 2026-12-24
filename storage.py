import json
import os

DATA_FILE = "notes.json"

def load_notes():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            if not isinstance(data, list):
                return []
            return data
    except Exception:
        return []

def save_notes(notes):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=4)

def next_id(notes):
    if not notes:
        return 1
    return max(n.get("id", 0) for n in notes) + 1

def create_note(notes, title, text, category, tags):
    note = _build_note(next_id(notes), title, text, category, tags)
    notes.append(note)
    save_notes(notes)
    return note

def update_note(notes, note_id, title, text, category, tags):
    for n in notes:
        if n.get("id") == note_id:
            n["title"] = title
            n["text"] = text
            n["category"] = category
            n["tags"] = tags
            save_notes(notes)
            return True
    return False

def delete_note(notes, note_id):
    for i, n in enumerate(notes):
        if n.get("id") == note_id:
            notes.pop(i)
            save_notes(notes)
            return True
    return False
def _build_note(note_id, title, text, category, tags):
    return {
        "id": note_id,
        "title": title,
        "text": text,
        "category": category,
        "tags": tags
    }

def export_notes(notes, fmt="txt", filename=None):
    if not filename:
        filename = f"export.{fmt}"
    if fmt == "json":
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(notes, f, ensure_ascii=False, indent=4)
    else:
        with open(filename, "w", encoding="utf-8") as f:
            for n in notes:
                tags = ", ".join(n.get("tags", []))
                f.write(f"[{n.get('id')}] {n.get('title')} | {n.get('category')}\n")
                f.write(f"Теги: {tags}\n")
                f.write(f"{n.get('text', '')}\n\n")
    return filename