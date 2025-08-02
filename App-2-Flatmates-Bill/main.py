from fpdf import FPDF

class Bill:
    """
        Object that contains data about bill
        Args: amount
            period
    """

    def __init__(self, amount, period):
        self.amount = amount
        self.period = period


class Flatmate:
    """
    Creates a flatmate who will share the bill
    """
        
    def __init__(self, name, days_in_house):
        self.name = name
        self.days_in_house = days_in_house

    def pays(self, bill, flatmate2):
        return (self.days_in_house / (self.days_in_house + flatmate2.days_in_house)) * bill.amount

class PdfReport:
    """Create a pdf report  for the bill"""

    def __init__(self, filename):
        self.filename = filename
        
    def generate(self, flatmate1, flatmate2, bill):
        pass

def main():
    print("Hello from app-2-flatmates-bill!")

    bill = Bill(amount=120, period="March2021")
    john = Flatmate(name="John", days_in_house=20)
    marry = Flatmate(name="Marry", days_in_house=25)

    print("John pays: ", john.pays(bill, marry))
    print("Marry pays: ", marry.pays(bill, john))



if __name__ == "__main__":
    main()
