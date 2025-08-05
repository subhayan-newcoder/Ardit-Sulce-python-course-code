from flat import Flatmate, Bill
from reports import PdfReport


def main():
    print("Hello from app-2-flatmates-bill!")

    bill = Bill(amount=float(input("Enter the bill amount: ")), period=input("Enter the period: "))
    john = Flatmate(name=input("Enter your name: "), days_in_house=int(input("how many days stayed? ")))
    marry = Flatmate(name=input("Enter roommate's name: "), days_in_house=int(input("how many days stayed? ")))

    print("John pays: ", john.pays(bill, marry))
    print("Marry pays: ", marry.pays(bill, john))

    pdfreport = PdfReport(filename=f"files/{bill.period}.pdf")
    pdfreport.generate(flatmate1=john, flatmate2=marry, bill=bill)



if __name__ == "__main__":
    main()
