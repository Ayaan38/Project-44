my_tuple = (1, 2, 3, 4, 5)
my_list = []
b = my_list
a = my_tuple
for t in a:
    b.append(t)

print(my_list)