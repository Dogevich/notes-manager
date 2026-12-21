from storage import load_notes, create_note, update_note, delete_note

def show_menu():
    print("1. Показать все заметки")
    print("2. Создать заметку")
    print("3. Редактировать заметку")
    print("4. Удалить заметку")
    print("5. Поиск")
    print("6. Фильтр по категории или тегу")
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
            title = input("Заголовок: ").strip()
            if not title:
                print("Ошибка: пустой заголовок.")
                continue
            text = input("Текст: ").strip()
            category = input("Категория: ").strip()
            tags_raw = input("Теги через запятую: ").strip()
            tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
            create_note(notes, title, text, category, tags)
            print("Заметка создана.")
        elif c == "3":
            nid = read_int("ID заметки: ")
            if nid is None:
                continue
            if not any(n.get("id") == nid for n in notes):
                print("Заметка не найдена.")
                continue
            title = input("Новый заголовок: ").strip()
            text = input("Новый текст: ").strip()
            category = input("Новая категория: ").strip()
            tags_raw = input("Новые теги через запятую: ").strip()
            tags = [t.strip() for t in tags_raw.split(",") if t.strip()]
            update_note(notes, nid, title, text, category, tags)
            print("Обновлено.")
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
            print_notes(filter_notes(notes, cat, tag))
        else:
            print("Неверный пункт.")