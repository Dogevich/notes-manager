from storage import load_notes, create_note, update_note, delete_note, export_notes

def show_menu():
    print("1. Показать все заметки")
    print("2. Создать заметку")
    print("3. Редактировать заметку")
    print("4. Удалить заметку")
    print("5. Поиск")
    print("6. Фильтр по категории или тегу")
    print("7. Экспорт заметок (txt/json)")
    print("0. Выход")

def get_choice():
    return input("Выберите пункт: ").strip()

def search_notes(notes, query):
    q = query.lower().strip()
    if not q:
        return []
    res = []
    for n in notes:
        if q in n.get("title", "").lower() or q in n.get("text", "").lower():
            res.append(n)
    return res

def filter_notes(notes, category=None, tag=None):
    res = []
    for n in notes:
        ok_cat = True if not category else n.get("category", "").lower() == category.lower()
        ok_tag = True if not tag else tag.lower() in [t.lower() for t in n.get("tags", [])]
        if ok_cat and ok_tag:
            res.append(n)
    return res

def print_notes(notes):
    if not notes:
        print("Заметок нет.")
        return
    for n in notes:
        tags = ", ".join(n.get("tags", []))
        print(f"[{n['id']}] {n['title']} | {n['category']} | {tags}")
        print("   ", n.get("text", ""))

def read_int(prompt):
    try:
        return int(input(prompt).strip())
    except ValueError:
        print("Ошибка: нужно число.")
        return None
def parse_tags(raw):
    return [t.strip() for t in raw.split(",") if t.strip()]
def run_cli():
    notes = load_notes()
    while True:
        show_menu()
        c = get_choice()
        if c == "0":
            break
        elif c == "1":
            print_notes(notes)
        elif c == "2":
            title, text, category, tags = ask_note_fields()
            if not title:
                print("Ошибка: пустой заголовок.")
                continue
            create_note(notes, title, text, category, tags)
            print("Заметка создана.")
        elif c == "3":
            nid = read_int("ID заметки: ")
            if nid is None:
                continue
            title, text, category, tags = ask_note_fields()
            if update_note(notes, nid, title, text, category, tags):
                print("Обновлено.")
            else:
                print("Заметка не найдена.")
        elif c == "4":
            nid = read_int("ID заметки: ")
            if nid is None:
                continue
            if delete_note(notes, nid):
                print("Удалено.")
            else:
                print("Заметка не найдена.")
        elif c == "5":
            q = input("Поиск: ").strip()
            print_notes(search_notes(notes, q))
        elif c == "6":
            cat = input("Категория (Enter пропустить): ").strip() or None
            tag = input("Тег (Enter пропустить): ").strip() or None
            filter_notes = filter_notes(notes, cat, tag)
            print_notes(filter_notes)
        elif c == "7":
            fmt = input("Формат (txt/json): ").strip().lower()
            if fmt not in ("txt", "json"):
                print("Ошибка: формат txt или json.")
                continue
            fname = export_notes(notes, fmt)
            print(f"Экспортировано в {fname}")
        else:
            print("Неверный пункт.")
            

            