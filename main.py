from cli import show_menu, get_choice
from storage import load_notes

def main():
    notes = load_notes()
    while True:
        show_menu()
        c = get_choice()
        if c == "0":
            break
    print("Заметок:", len(notes))

if __name__ == "__main__":
    main()