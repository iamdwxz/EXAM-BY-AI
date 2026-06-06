from functions import *

while True:
    print("\n====== MENU ======")

    print("1 Import films")
    print("2 Import people")
    print("3 Import planets")
    print("4 Import species")
    print("5 Import starships")
    print("6 Import vehicles")

    print("7 Show films")
    print("8 Show people")
    print("9 Show planets")
    print("10 Show species")
    print("11 Show starships")
    print("12 Show vehicles")

    print("0 Exit")

    choice = input("> ")

    if choice == "1":
        import_films()
    elif choice == "2":
        import_people()
    elif choice == "3":
        import_planets()
    elif choice == "4":
        import_species()
    elif choice == "5":
        import_starships()
    elif choice == "6":
        import_vehicles()

    elif choice == "7":
        show_films()
    elif choice == "8":
        show_people()
    elif choice == "9":
        show_planets()
    elif choice == "10":
        show_species()
    elif choice == "11":
        show_starships()
    elif choice == "12":
        show_vehicles()

    elif choice == "0":
        break
