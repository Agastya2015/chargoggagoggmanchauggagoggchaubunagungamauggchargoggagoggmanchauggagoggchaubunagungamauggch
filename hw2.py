# empty dictionary
my_dict = {}

# dictionary with integer keys
my_dict = {1: 'apple', 2: 'ball'}

# dictionary with mixed keys
my_dict = {'name': 'Alice', 1: [2, 4, 3]}

my_dict = {'name': 'Emily', 'age': 15}

#Output: Jack
print(my_dict['name'])
print(my_dict.get('age'))

# update value 
my_dict['age'] = 17
print(my_dict)

# add item
my_dict['adress'] = 'chargoggagoggmanchauggagoggchaubunagungamaugg , Dwudziestego Pierwszego Praskiego Pułku Piechoty imienia Dzieci Warszawy '
print(my_dict)

# remove particular element 
my_dict.pop('age')
print(my_dict)

# access a puticular element 
print("Address :", my_dict.get('adress'))

#remove all the elements 
my_dict.clear()
print(my_dict)