print("------------------------")
print("добро пожаловать")
print("в цифровую")
print("лабораторию")
print("вы хакер")
print("вам нужно")
print("выбраться")

name = input("введите имя ")
print("удачи")
print(name)

print("------------------------")
print("комната одна")
print("темный зал")
print("старый терминал")
print("он включен")
print("на экране")
print("мигает запрос")

print("введите пароль")
print("число от")
print("одного до")
print("пяти")

password = "3"
answer = ""

while answer != password:
    answer = input("пароль ")
    if answer != password:
        print("доступ закрыт")
        print("попробуйте снова")

print("доступ открыт")
print("дверь открылась")

print("------------------------")
print("комната два")
print("длинный коридор")
print("слабый свет")
print("шум серверов")
print("перед вами")
print("три панели")

servers = ["a", "b", "c"]

for s in servers:
    print("панель")
    print(s)

choice = ""
while choice not in servers:
    choice = input("выбор ").lower()
    if choice not in servers:
        print("неверный ввод")

while choice != "b":
    print("панель сломана")
    print("искры летят")
    choice = input("выбор ").lower()

print("панель активна")
print("ключ получен")

print("------------------------")
print("комната три")
print("малый зал")
print("движение воздуха")
print("слышен голос")
print("это система")

print("ответьте правильно")
print("иначе выход")
print("будет закрыт")

print("сколько бит")
print("в одном")
print("байте")

answer = ""
while answer != "8":
    answer = input("ответ ")
    if answer != "8":
        print("ответ неверный")
        print("система ждет")

print("ответ принят")
print("доступ открыт")

print("------------------------")
print("комната четыре")
print("склад данных")
print("вокруг экраны")
print("на них коды")
print("они мигают")

print("выберите код")
print("один из")
print("трех")

codes = ["1", "2", "3"]

for c in codes:
    print("код")
    print(c)

code_choice = ""
while code_choice not in codes:
    code_choice = input("выбор ")
    if code_choice not in codes:
        print("неверный ввод")

while code_choice != "2":
    print("код ошибочный")
    print("экран гаснет")
    code_choice = input("выбор ")

print("код принят")
print("дверь открыта")

print("------------------------")
print("комната пять")
print("узкий проход")
print("низкий потолок")
print("шаги слышны")
print("впереди свет")

print("пройти вперед")
print("или вернуться")
print("назад")

path = ""
while path not in ["вперед", "назад"]:
    path = input("выбор ")
    if path not in ["вперед", "назад"]:
        print("неверный ввод")

while path == "назад":
    print("пути нет")
    print("вы стоите")
    path = input("выбор ")

print("вы идете")
print("вперед")

print("------------------------")
print("комната шесть")
print("центр управления")
print("большой экран")
print("на нем таймер")
print("он остановлен")

print("активировать систему")
print("да или")
print("нет")

system = ""
while system not in ["да", "нет"]:
    system = input("выбор ")
    if system not in ["да", "нет"]:
        print("неверный ввод")

while system == "нет":
    print("таймер стоит")
    print("система ждет")
    system = input("выбор ")

print("система активна")

print("------------------------")
print("комната семь")
print("последний зал")
print("выход рядом")
print("остался шаг")
print("к свободе")

print("подтвердите выход")
print("да или")
print("нет")

final_choice = ""
while final_choice not in ["да", "нет"]:
    final_choice = input("выбор ")
    if final_choice not in ["да", "нет"]:
        print("неверный ввод")

while final_choice == "нет":
    print("вы сомневаетесь")
    print("но выхода нет")
    final_choice = input("выбор ")

print("------------------------")
print("поздравляем")
print("вы выбрались")
print("из лаборатории")
print("миссия выполнена")
print("игра окончена")