def student_info(name):
    print(f'my name is {name}, I am 12 years old')
std_name=input("name:  ")
student_info(std_name)

def add(x,y):
    z=x+y
    print(x+y)
add(25,55)

def area(radius):
    pi=3.14
    circle_area=pi*radius*radius
    return circle_area
result=area(5)
print(result)

def triangle(b,h):
    triangle_area=0.5*b*h
    print(triangle_area)
triangle(5,6)


def season(name):
    if name=='december' or name=='january':
        print('happy winter!!!')
    elif name=='april' or name=='may':
        print('happy summer!!!')
    elif name=='june' or name=='august':
        print('happy rainy!!!')
    else:
        print('invalid name')
name=input('enter the month: ')
season(name)


def add(p,q):
    print(p+q)
def subtract(p,q):
    print(p-q)
def multiply(p,q):
    print(p*q)
def divide(p,q):
    print(p/q)

print('select your operation')
print('a for addition')
print('b for subtraction')
print('c for mutiplication')
print('d for division')

choice=input('enter a,b,c,d : ')
num1=int(input('enter num1:'))
num2=int(input('enter num2:'))

if choice=='a':
    print(add(num1,num2))
elif choice=='b':
    print(subtract(num1,num2))
elif choice=='c':
    print(multiply(num1,num2))
elif choice=='d':
    print(divide(num1,num2))
else:
    print('this input is invalid')



