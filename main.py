from tasks import load_tasks, save_tasks, add_task, complete_task, delete_task


def show_tasks(tasks):
    if not tasks:
        print("ما فيه مهام حالياً.")
        return
    for i, task in enumerate(tasks, start=1):
        mark = "x" if task["done"] else " "
        print(f"{i}. [{mark}] {task['title']}")


def ask_number():
    try:
        return int(input("رقم المهمة: "))
    except ValueError:
        print("لازم تدخل رقم.")
        return None


def main():
    tasks = load_tasks()
    while True:
        print("\n1) عرض المهام  2) إضافة  3) إنجاز  4) حذف  5) خروج")
        choice = input("اختر: ").strip()

        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            title = input("عنوان المهمة: ").strip()
            if title:
                add_task(tasks, title)
        elif choice in ("3", "4"):
            number = ask_number()
            if number is None:
                continue
            try:
                if choice == "3":
                    complete_task(tasks, number)
                else:
                    delete_task(tasks, number)
            except IndexError:
                print("رقم غير موجود.")
        elif choice == "5":
            break
        else:
            print("خيار غير صحيح.")

        save_tasks(tasks)


if __name__ == "__main__":
    main()
