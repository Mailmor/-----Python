import traceback

try:
  age = int(input("Введите свой возраст: "))
  total_cost = int(input("Введите сумму покупки в USD: "))
  if total_cost < 100:
    print("Ваша скидка составляет: 0%")
  elif age < 65:
    print("Ваша скидка составляет: 10%")
  else:
    print("Ваша скидка составляет: 15%")
  print("Нажмите Enter, чтобы продолжить...")
  input()  # программа ждёт нажатия Enter
  print("Вы продолжили!")
except ValueError as e:
    print(1)
    error_msg = traceback.format_exc()
    print(error_msg)
except Exception as e:
    print(2)
    error_msg = traceback.format_exc()
    print(error_msg)