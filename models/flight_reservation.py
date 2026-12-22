class FlightReservation:
    def __init__(self, reservation_number, user_id, flight, seat_count, status, creation_date, total_amount):
        self.__reservation_number = reservation_number
        self.__user_id = user_id
        self.__flight = flight  # Could be a flight object or a string representing flight details
        self.__seat_count = seat_count  # Number of seats reserved by the customer
        self.__creation_date = creation_date
        self.__total_amount = total_amount

    # Get reservation number
    def get_reservation_number(self):
        return self.__reservation_number

    # Get passengers/seats in the reservation
    def get_seat_count(self):
        return self.__seat_count

    # Update seat count
    def update_seat(self, new_seat_count):
        if self.__seat_count > 0:
            self.__seat_count = seat_count
            print(f"Seat count updated to {seat_count}.")
        else:
            print(f"Seat {seat_count} not available.")

    def __repr__(self):
        return (f"FlightReservation(reservation_number={self.__reservation_number}, "
                f"user_id={self.__user_id}, flight={self.__flight}, "
                f"seat_count={self.__seat_count}, status='{self.__status}', "
                f"creation_date='{self.__creation_date}', total_amount={self.__total_amount})")

    def _find_direct_flights(self, date, departure_airport, destination_airport):
        """Find direct flights only."""
        query = """
            SELECT * FROM Flight 
            WHERE dep_port = %s AND arri_port = %s AND DATE(dep_time) = %s
        """
        self.cursor.execute(query, (departure_airport, destination_airport, date))
        return self.cursor.fetchall()
    def find_flights(self, date, departure_airport, destination_airport):
        """Find direct flights and possible connecting itineraries (max 2 stops)."""
        direct_flights = self._find_direct_flights(date, departure_airport, destination_airport)

        # Find possible connecting itineraries with a maximum of 2 stops
        itineraries = self._find_itineraries(date, departure_airport, destination_airport, max_stops=2)

        return direct_flights + itineraries