def loop(numbers):
    for i in range(numbers, 0, -1):
        for l in range(i+1):
            print("*", end=" ")
        print()
        
def students(name, age, course):
    print(f"This is {name} he is {age} y/o from the {course} department")

def sum(x,y):
    return x+y

def factorial(number):
    fact = 1
    for x in range(number, 0, -1):
        fact *= x
    return fact



def box(size):
    for i in range(size+1):
        for l in range(size+1):
            if i ==  0 or i == size or l == size or l == 0:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()
