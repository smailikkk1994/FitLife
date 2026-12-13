# Проект FitLife - MVP версия 1.0
import sys

sys.stdin.reconfigure(encoding="utf-8")
sys.stdout.reconfigure(encoding="utf-8")


WATER_PER_KG = 30
ML_PER_LITER = 1000


user_name = input("Приветствую! Как вас зовут? ")
user_age = int(input("Сколько вам лет? "))


try:
    user_weight = float(input("Укажите ваш вес в килограммах. "))
    user_height = float(
        input("Укажите ваш рост в метрах, используя точку: 1.75 ")
    )
except ValueError:
    print(
        "Ошибка! Введите корректные числа (используйте точку как разделитель)."
    )


# Расчет индекса массы тела
bmi = round((user_weight / (user_height**2)), 1)


water_needed = round(((user_weight * WATER_PER_KG) / ML_PER_LITER), 1)


print("\n" + "=" * 40)
print(f"Отчет для пользователя: {user_name} ({user_age} г.)")
print(f"Твой Индекс Массы Тела: {bmi}")
print(f"Рекомендуемая норма воды: {water_needed} л. в день \n")
print("Расчет окончен. Будьте здоровы!")
