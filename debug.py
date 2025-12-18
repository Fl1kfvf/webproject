import sys
print("Текущий путь:", sys.path[0])

try:
    import app
    print("Модуль app успешно импортирован")
    print("Содержимое модуля:", dir(app))
    if hasattr(app, 'create_app'):
        print("Функция create_app найдена")
    else:
        print("Функция create_app ОТСУТСТВУЕТ в модуле app")
except Exception as e:
    print("Ошибка при импорте app:", e)
    import traceback
    traceback.print_exc()