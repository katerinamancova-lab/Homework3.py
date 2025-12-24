# №5

# Даны два числа. Проверьте, что первые цифры этих чисел совпадают.
num = 123
num2= 245
num_str = str(num)
num2_str = str(num2)
if num_str[0] == num2_str[0]:
    print("Да, первые цифры совпадают.")   
elif num_str[0] != num2_str[0]:
    print("Нет, первые цифры не совпадают.") 