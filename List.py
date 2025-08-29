# List Assignment for Week 2


my_list = []

print("Empty List:", my_list)

my_list.append(10)
my_list.append(20)
my_list.append(30)
my_list.append(40)

print("Check List:", my_list)


my_list.insert(1, 15)
print("Check position of Inserted 15:", my_list)


my_list.extend([50, 60, 70])
print("Check Extension by 50, 60, 70:", my_list)


my_list.pop()
print("Check Removed Last Element:", my_list)


my_list.sort()
print("Check List sorted in ASC order:", my_list)


index_of_30 = my_list.index(30)
print("Final list:", my_list)
print("Index of 30:", index_of_30)
