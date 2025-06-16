# logic/reservation_manager.py
class ReservationManager:
    def reserve_table(self, customer_id, date, time_slot):
        # Assume Reservation model exists
        reservation = Reservation(customer_id=customer_id, date=date, time_slot=time_slot)
        return reservation