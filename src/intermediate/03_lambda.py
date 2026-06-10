

def sum_three_numbers(value):
    return lambda first_value, second_value : first_value + second_value + value 

print(sum_three_numbers(5)(5,5))