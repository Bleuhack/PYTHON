"""" QUESTIONS 1 : Write a Python program that multiplies all the items in a list"""

numbers = [2, 3, 6]
result = 1

for item in numbers:
    result = result * item

print(result)


""" QUESTIONS 2  : Write a Python program to get a list, sorted in increasing order by the last element in each tuple, from a given list of non-empty tuples"""


my_list = [(2, 5), (1, 2), (4, 4), (2, 3), (2, 1)]

def last_element(t):
    return t[-1]

my_list.sort(key=last_element)

print(my_list)

"""  QUESTION 3: Write a Python program that combines two dictionaries by adding values for common keys  """

d1 = {'a': 100, 'b': 200, 'c': 300}
d2 = {'a': 300, 'b': 200, 'd': 400}

result = d1.copy()

for key in d2:
    if key in result:
        result[key] = result[key] + d2[key]
    else:
        result[key] = d2[key]

print(result)



""" QUESTION 4"""

n = int(input("Enter a number: "))

result = {}

for i in range(1, n + 1):
    result[i] = i * i

print(result)



""" Question 5 : Write a program to sort a tuple by its float element"""

my_list = [('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5')]

def get_number(t):
    return float(t[1])

my_list.sort(key=get_number, reverse=True)

print(my_list)



""" Question 6"""


""" Write a Python program to create a set """
my_set = set()

for i in range(5):
    number = int(input("Enter a number: "))
    my_set.add(number)

print(my_set)


""" Write a Python program to iteration over sets. """

for item in my_set:
    print(item)

"""  Add a member """ 
new_number = int(input("Number to add: "))
my_set.add(new_number)
print("After add:", my_set)

""" Remove an item"""  
old_number = int(input("Number to remove: "))
if old_number in my_set:
    my_set.remove(old_number)
else:
    print("This number is not in the set.")
print("After remove:", my_set)
