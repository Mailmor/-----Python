count_attempt = 5
for attempt in range(1, 6):
  log = input ("Введите пароль:")
  login = "vovka"
  if log == login:
    print("Вы успешно зашли в личный кабинет")
    break
  else:
    count_attempt = count_attempt - 1
    print("Вы неверно ввели пароль \nПопробуйте еще раз. Осталось " + str(count_attempt) + " попыток")
    # print("Вы неверно ввели пароль \nПопробуйте еще раз. Осталось " + str(count_attempt - attempt) + " попыток")




  


