
# logic/gst_calculator.py
class GSTCalculator:
    def calculate_gst(self, amount, rate=18):
        return round(amount * rate / 100, 2)