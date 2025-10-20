def getNameAge():
    name = input('Enter your name: ')
    age = int(input('Enter your age: '))
    return name,age

def getInfo(name,age):
    print(f'Name:', name)
    print(f'Age:', age)
name,age = getNameAge()
getInfo(name,age)
