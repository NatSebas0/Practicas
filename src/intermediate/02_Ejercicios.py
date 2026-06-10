### CHALLENGES ####

def fizzbuzz(rango_start: int , rango_end : int) :
    for my_number in range(rango_start,rango_end):
        if my_number%5 == 0 and my_number%3 == 0 :
            my_print='fizzbuzz'
        elif my_number%5 == 0 :
            my_print = 'fizz'

        elif my_number%3 == 0 :
            my_print = 'bozz'

        else:
            my_print=str(my_number)
        
        print(my_print)


from collections import Counter

def anagrama(first_string,second_string):


    if first_string.lower() == second_string.lower() :
      return False 

    return Counter(first_string.lower()) == Counter(second_string.lower()) 
       
    




##################################################################

def Suc_Fibonachi(num) :
    lista_fib = [0,1]

    for a in range(num - 2) :
            
            next_number = lista_fib[-1] + lista_fib[-2]
            lista_fib.append(next_number)

    return lista_fib
    
    
######################################################################

import math

def NumPrimo(num) :

    for a in range(2,num+1):
        is_divisble = False

        limite_maximo = math.isqrt(a) + 1

        for index in range(2,limite_maximo):
            if a % index == 0 :
                is_divisble = True
                break
        if not is_divisble :
            print(f"{a} es primo \n")
                




#############################################################################

def reverse(text):
    text_len = len(text)
    text_revese = ""

    for index in range(text_len):
        text_revese += text[text_len - index - 1] 
    return text_revese       

print(reverse('sebas'))