nameList = []
running = True

while running:
    print("")
    print("1. Add a name")
    print("2. View all names")
    print("3. Search for a name")
    print("4. Quit")
    choice = input("Pick an option: ")

    if choice == "1":
        newName = input("Enter a name to add: ")
        nameList.append(newName)
        print(newName, "was added")
    elif choice == "2":
        if len(nameList) == 0:
            print("There are no names yet")
        else:
            for name in nameList:
                print(name)
    elif choice == "3":
        searchName = input("Enter a name to search for: ")
        if searchName.lower() in [name.lower() for name in nameList]:
            print("Found")
        else:
            print("Not found")
    elif choice == "4":
        print("Bye!")
        running = False
    else:
        print("Invalid option, try again")
