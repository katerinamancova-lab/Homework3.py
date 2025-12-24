# №3

# Дано число. Выведите в консоль сумму первой и последней цифры этого числа.
num = 456
num_str = str(num)
sum_digits = int(num_str[0]) + int(num_str[-1])
print(sum_digits)