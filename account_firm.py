# Activity 1: Create a Class

class AccountingFirm:
    # Use constructors to initialize.
    def __init__(self, name, location, number_of_employees, services):
        self.name = name
        self.location = location
        self.number_of_employees = number_of_employees
        self.services = services

    # methods to bring the class to life!
    def describe_firm(self):
        print(f"{self.name} LOCATED IN {self.location.upper()} IS AN ACCOUNTING FIRM THAT OFFERS:")

    def list_services(self):
        for service in self.services:
            print(f"- {service}")

# Instance of the AccountingFirm with multiple roles
lagos_firm = AccountingFirm(
    name="Olalekan Ademoye & CO.",
    location="Lagos",
    number_of_employees= 10,
    services=["Taxation", "Internal Auditing", "Business Advisory", "Remita Payment Processing"]
)

# Demonstrate the firm and its services
lagos_firm.describe_firm()
lagos_firm.list_services()