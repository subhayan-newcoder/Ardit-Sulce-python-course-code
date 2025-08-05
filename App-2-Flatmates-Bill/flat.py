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