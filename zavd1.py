import locale

def custom_sort():
    original_list = [
        "Apple", "apple", "Зебра", "апельсин", 
        "Євген", "єнот", "Ігор", "інформація", 
        "Їжак", "їдальня", "Windows", "android",
        "Київ", "кава"
    ]

    try:
        locale.setlocale(locale.LC_COLLATE, 'uk-UA')
    except:
        try:
            locale.setlocale(locale.LC_COLLATE, 'Ukrainian_Ukraine.1251')
        except:
            print("Не вдалося встановити українську локаль.")

    print("Заданий список:")
    print(original_list)

    def sort_key(s):
        first_char = s[0].lower()
        is_ukrainian = 'а' <= first_char <= 'я' or first_char in 'ііїєґ'
        group = 0 if is_ukrainian else 1
        
        return (group, locale.strxfrm(s.lower()))

    sorted_list = sorted(original_list, key=sort_key)

    print("\nВідсортований список:")
    print(sorted_list)

if __name__ == "__main__":
    custom_sort()