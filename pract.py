myList = ['Ashyty','Shyne','Randy','Jordan']

print('Enter 1 to add: ')
print('Enter 2 to change: ')
print('Enter 3 to delete: ')

num = int(input('Enter (1-3):'))

if num == 1:
    item = input('Enter value to add: ')
    myList.append(item)
    print('New value:', myList)

elif num == 2:
    index = int(input('Enter index to change: '))
    for i in range(len(myList)):
        if i == index:
            new_item = input('Enter index to change: ')
            myList[i] = new_item
            print('New value:', myList)
    else:
        print('Invalid index!')

elif num == 3:
    index = int(input('Enter index to delete: '))
    for i in range(len(myList)):
        if i == index:
            myList.pop(index)
            print('New value:', myList)
    else:
        print('Invalid index!')
print(myList)
    

