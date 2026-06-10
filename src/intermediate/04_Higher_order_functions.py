#### Fucniones de orden supeior ##########
# son funciones (ciudadanos de primer nivel) que estan arriba de la jerarquia y se superponen sobre todas las demas

def sume_one(value):
    return value 


def sum_two_values(first_value,second_value,f_sume_one):
    return f_sume_one(first_value + second_value )

print(sum_two_values(5,2,sume_one))