class MovieTicketBooking:
    def __init__(self):
        self.movies = {
            "The Ramayana": 11,
            "The Mahabharat": 9,
            "Boyka: undisputed": 7,
            "Mr. Bean's Holiday" : 5,
        }
        self.booked_seats = {}
        self.ticket_price = 200

    def display_movies(self):
        print("\nAvailable Movies:")
        for movie, seats in self.movies.items():
            print(f"{movie} - Seats Available: {seats}")

    def book_ticket(self, movie, seats):
        if movie not in self.movies:
            print("Movie not found!")
            return

        if seats <= self.movies[movie]:
            self.movies[movie] -= seats
            self.booked_seats[movie] = self.booked_seats.get(movie, 0) + seats
            print(f"{seats} ticket(s) booked for {movie}")
            self.generate_bill(seats)
        else:
            print("Not enough seats available!")

    def cancel_ticket(self, movie, seats):
        if movie in self.booked_seats and self.booked_seats[movie] >= seats:
            self.booked_seats[movie] -= seats
            self.movies[movie] += seats
            print(f"{seats} ticket(s) cancelled for {movie}")
        else:
            print("Cancellation not possible!")

    def generate_bill(self, seats):
        total = seats * self.ticket_price
        print(f"Total Bill: ₹{total}")

# Main Program
system = MovieTicketBooking()

while True:
    print("\n1. Display Movies")
    print("2. Book Ticket")
    print("3. Cancel Ticket")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        system.display_movies()

    elif choice == 2:
        movie = input("Enter movie name: ")
        seats = int(input("Enter number of seats: "))
        system.book_ticket(movie, seats)

    elif choice == 3:
        movie = input("Enter movie name: ")
        seats = int(input("Enter number of seats to cancel: "))
        system.cancel_ticket(movie, seats)

    elif choice == 4:
        print("Thank you for using Movie Ticket Booking System")
        break

    else:
        print("Invalid choice!")
