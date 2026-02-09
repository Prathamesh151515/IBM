import array as arr

numbers_list =[2,4,5,7,10,54,48,5]
numbers_array = arr.array('i', numbers_list)

print(numbers_array[2:5])
print(numbers_array[:-5])
print(numbers_array[5:])
print(numbers_array[:])