import re

class Validator:
    """Contains validation methods for inputting transactions"""
    def text(self,type):
        """Returns a stripped string."""
        return input(f'Transaction {type.capitalize()}: ').strip()
    
    def value(self):
        while True:
            try:
                value = float(input('Transaction Value: '))
                if value > 0:
                    return value
                print('Please enter a positive value')
            except:
                print('Please enter a numerical value')

    def date(self):
        date_pattern = r'^(0[1-9]|[12][0-9]|3[01])([\/-])(0[1-9]|1[0-2])([\/-])[0-9]{4}$'
        while True:
            date = input('Transaction Date (dd/mm/yyyy): ')
            if re.match(date_pattern,date):
                return date
            else:
                print('Please enter a date in valid format')