myList = ['Ashyty','Shyne','Randy','Jordan']

num = int(input('Enter 1 to change single element only, Enter 2 if ALL: '))

if num == 1:
    a = int(input('Enter index to change (0-3): '))
    b = input('Enter new value: ')
    myList[a] = b 

elif num == 2:
    for i in range (len(myList)):
        b = input('Enter new value: ')
        myList[i] = b
else:
    print('Wrong inputs! ')

print(myList)
