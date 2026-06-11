#### Fucniones de orden supeior ##########
# son funciones (ciudadanos de primer nivel) que estan arriba de la jerarquia y se superponen sobre todas las demas

def sume_one(value):
    return value 


def sum_two_values(first_value,second_value,f_sume_one):
    return f_sume_one(first_value + second_value )

print(sum_two_values(5,2,sume_one))


#### CLOSURE #####

def sum_ten(numero):
    def add(value):
        return numero + value 
    return add

add_clousure = sum_ten(5)

print(add_clousure(5))



### MAP ###


numbers = [2,4,1,24,123,32]


def suma_two(numbers):
    return numbers +2

print(list(map(suma_two, numbers)))
print(list(map(lambda number:number + 2, numbers)))


datos_sensores = [2,3,1,4,123,123,123,33,3]

def filtro_error(value):
        return value > 50 

print(list(filter(filtro_error,datos_sensores)))
print(list(filter(lambda value:value>50,datos_sensores)))
