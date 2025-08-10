class Booking:
    def __init__(self):
        self.fee_rate = {"domestic": 50, "international": 150}

    def booking_fee_calculate(self, flight_type, tickets_count):
        #fix_5
        if tickets_count <= 0 or type(tickets_count) != int:
            return 0

        if flight_type not in self.fee_rate:

            raise ValueError("Invalid flight type")

        return self.fee_rate[flight_type] * tickets_count