route = ["Terminal", "Perexz Park0", "Pacific Mall"]
passengers = []
seats =  6 
fare = 13
total = 0

while True:
    print()
    print("Sakay ", passengers)
    print(len(passengers), "of", seats, "seats")
    print("1 Sakay 2 priority seat 3 para po")
    print("4 baba sa pinto 5 baba sa harap")
    print("6 seat check 7 balikan 8 exit")
    choice = int(input("Enter your choice: "))
    print("\n")

    if choice == 1:
        if len(passengers) == seats:
            print("Sorry, the jeepney is full.\n")
        else:
            name = input("Enter your name: ").title()
            passengers.append(name)
            total += fare
            print(name, "boarded at the back\n")

    elif choice == 2:
        if len(passengers) == seats:
            print("Sorry, the jeepney is full.\n")
        else:
            name = input("Enter your name: ").title()
            passengers.insert(0, name)
            total += fare
            print(name, "took the priority seat\n")

    elif choice == 3:
        name = input("who is getting off? ").title()
        if name in passengers:
            passengers.remove(name)
            print(name, "got off. ingat\n")
        else:
            print(name, "is not on the jeepney\n")

    elif choice == 4:
        if len(passengers) == 0:
            print("the jeepeney is empty\n")
        else :
            left = passengers.pop()
            print(left,"got off the door\n")

    elif choice ==  5:
        if len(passengers) == 0 :
            print("the jeepney is full\n")
        else :
            front = passengers.pop()
            print(front, "got of the front\n")
    elif choice == 6:
        for i in range(len(passengers)):
            print("seat", i + 1, passengers[i])
            print('\n')
    elif choice == 7 :
        route.reverse()
        print("route", route, "\n")
    elif choice == 8 :
        print("total fare today: ",total,'\n')
        break

    else :
        print("invalid choice\n")
