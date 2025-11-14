import json
import os
MAIN_FILE = 'phone_book.json'
RESULT_FILE = 'search_results.json'
def get_initial_book():
    return {
        "Prikhodko": "+380971112233", "Kropyvnytskyi": "+380662223344", "Romanenko": "+380933334455",
        "Derizemlya": "+380504445566", "Zhuk": "+380675556677", "Kuryanov": "+380996667788",
        "Dubovets": "+380637778899", "Stroganov": "+380958889900", "Nikolaenko": "+380689990011",
        "Dron": "+380960001122"
    }
def load_data(filename: str) -> dict:
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
            if not data:
                raise json.JSONDecodeError("Empty file", "", 0)
            print(f"Дані успішно завантажено з'{filename}'")
            return data
    except (FileNotFoundError, json.JSONDecodeError):
        print(f"Файл '{filename}'не знайдено або він порожній. Створюю новий")
        data = get_initial_book()
        save_data(filename, data)
        return data
def save_data(filename: str, data: dict):
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Помилка збереження файлу'{filename}': {e}")
def display_all(book: dict):
    print("\nТелефонний записник")
    if not book:
        print("Записник порожній")
    else:
        for name, phone in book.items():
            print(f"  {name}: {phone}")
def add_entry(book: dict) -> bool:
    print("\nДодавання нового контакту")
    name = input("Введіть прізвище: ").strip().capitalize()
    if not name:
        print("Прізвище не може бути порожнім")
        return False
    if name in book:
        print(f"Контакт з прізвищем '{name}' вже існує")
        return False
    phone = input("Введіть номер телефону (формат +380XXXXXXXXX): ").strip()
    if not phone.startswith('0') or not phone[1:].isdigit() or len(phone) != 10:
        print("Неправильний формат номеру.Номер має бути у форматі +380 ")
        return False       
    book[name] = phone
    print(f"Контакт '{name}' успішно додано")
    return True
def remove_entry(book: dict) -> bool:
    print("\n--- Видалення контакту ---")
    name = input("Введіть прізвище контакту для видалення: ").strip().capitalize()
    try:
        del book[name]
        print(f"Контакт '{name}' успішно видалено")
        return True
    except KeyError:
        print(f"Контакт з прізвищем '{name}' не знайдено")
        return False
def display_sorted(book: dict):
    print("\nКонтакти (відсортовані за прізвищем)")
    if not book:
        print("Записник порожній")
    else:
        for name in sorted(book.keys()):
            print(f"  {name}: {book[name]}")
def find_phone_by_name(book: dict):
    print("\nПошук телефону за прізвищем")
    name = input("Введіть прізвище для пошуку: ").strip().capitalize()
    phone = book.get(name)
    if phone:
        print(f"Номер телефону для '{name}': {phone}")
        result_data = {"lastname": name, "phone": phone}
        save_data(RESULT_FILE, result_data)
        print(f"Результат пошуку збережено у файл '{RESULT_FILE}'")
    else:
        print(f"Контакт з прізвищем '{name}' не знайдено")
def find_name_by_phone(book: dict):
    print("\nПошук прізвища за телефоном")
    phone_to_find = input("Введіть номер телефону для пошуку: ").strip()
    found_name = None
    for name, phone in book.items():
        if phone == phone_to_find:
            found_name = name
            break           
    if found_name:
        print(f"Цей номер належить контакту: '{found_name}'")
        result_data = {"lastname": found_name, "phone": phone_to_find}
        save_data(RESULT_FILE, result_data)
        print(f"Результат пошуку збережено у файл '{RESULT_FILE}'")
    else:
        print(f"Контакт з номером '{phone_to_find}'не знайдено")
def main_dialog():
    phone_book = load_data(MAIN_FILE)
    while True:
        print("\nТелефонний записник (JSON)")
        print("1. Показати всі контакти")
        print("2. Додати новий контакт")
        print("3. Видалити контакт")
        print("4. Показати контакти відсортовані за прізвищем")
        print("5. Знайти телефон за прізвищем")
        print("6. Знайти прізвище за телефоном")
        print("0. Вийти з програми")        
        choice = input("Введіть номер опції: ")  
        os.system('cls' if os.name == 'nt' else 'clear')      
        if choice == '1':
            display_all(phone_book)
        elif choice == '2':
            if add_entry(phone_book):
                save_data(MAIN_FILE, phone_book)
        elif choice == '3':
            if remove_entry(phone_book):
                save_data(MAIN_FILE, phone_book)
        elif choice == '4':
            display_sorted(phone_book)
        elif choice == '5':
            find_phone_by_name(phone_book)
        elif choice == '6':
            find_name_by_phone(phone_book)
        elif choice == '0':
            print("\nПрограма завершена. Всі зміни збережено.")
            break
        else:
            print("Введено неправильну опцію")            
        input("\nНатисніть Enter, щоб продовжити...")
        os.system('cls' if os.name == 'nt' else 'clear')
if __name__ == "__main__":
    main_dialog()