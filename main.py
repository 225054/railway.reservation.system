# Simple Railway Reservation System

class ReservationSystem:
    def __init__(self, total_seats):
        self.total_seats = total_seats
        self.available_seats = total_seats
        self.reservations = {}  # {name: number_of_seats}

    def check_availability(self):
        print(f"\nAvailable Seats: {self.available_seats}/{self.total_seats}")

    def book_ticket(self):
        name = input("Enter your name: ")
        seats = int(input("Enter number of seats to book: "))

        if seats <= self.available_seats:
            self.available_seats -= seats
            self.reservations[name] = self.reservations.get(name, 0) + seats
            print(f" Booking successful for {name} ({seats} seats)")
        else:
            print(" Not enough seats available!")

    def view_reservation(self):
        name = input("Enter your name: ")
        if name in self.reservations:
            print(f"{name} has booked {self.reservations[name]} seat(s)")
        else:
            print(" No reservation found!")

    def cancel_ticket(self):
        name = input("Enter your name: ")
        if name in self.reservations:
            seats = self.reservations.pop(name)
            self.available_seats += seats
            print(f" Reservation cancelled for {name}")
        else:
            print(" No reservation found!")

# Main Program
def main():
    system = ReservationSystem(10)  # Total 10 seats

    while True:
        print("\n--- Railway Reservation System ---")
        print("1. Check Seat Availability")
        print("2. Book Ticket")
        print("3. View Reservation")
        print("4. Cancel Ticket")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            system.check_availability()
        elif choice == '2':
            system.book_ticket()
        elif choice == '3':
            system.view_reservation()
        elif choice == '4':
            system.cancel_ticket()
        elif choice == '5':
            print("Thank you!")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()
