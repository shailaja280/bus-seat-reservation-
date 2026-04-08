TOTAL_SEATS = 10


seats = {i: None for i in range(1, TOTAL_SEATS + 1)}#dictionary  stored data in key value pairs#seat numbers= keys,values=none

def view_seats():#defines a function to view seats
    print("\nSeat Status:")
    for seat, name in seats.items():#loops through each dictionary  
        status = f"Booked by {name}" if name else "Available"#if name exists "booked"
        print(f"Seat {seat}: {status}")#displays each seats
    print()


def book_seat():
    try:
        seat_no = int(input("Enter seat number to book: "))
        if seat_no not in seats:
            print("Invalid seat number.\n")
            return

        if seats[seat_no]:
            print("Seat already booked.\n")
        else:
            name = input("Enter your name: ")
            seats[seat_no] = name
            print(f"Seat {seat_no} successfully booked for {name}.\n")
    except ValueError:
        print("Invalid input.\n")


def cancel_booking():
    try:
        seat_no = int(input("Enter seat number to cancel: "))
        if seat_no not in seats:
            print("Invalid seat number.\n")
            return

        if not seats[seat_no]:
            print("Seat is not booked.\n")
        else:
            name = input("Enter your name: ")
            if seats[seat_no] == name:
                seats[seat_no] = None
                  print(f"Booking for seat {seat_no} canceled.\n")
            else:
                print("Name does not match booking.\n")
    except ValueError:
        print("Invalid input.\n")


def menu():
    while True:
        print("===== Bus Booking System =====")
        print("1. View Seats")
        print("2. Book Seat")
        print("3. Cancel Booking")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            view_seats()
        elif choice == '2':
            book_seat()
        elif choice == '3':
            cancel_booking()
        elif choice == '4':
            print("Thank you!")
            break
        else:
            print("Invalid choice.\n")


# Run program
menu()
