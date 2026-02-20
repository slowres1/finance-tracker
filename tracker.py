import time 
import random
import re
from transaction import Transaction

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

class Ledger:
    def __init__(self):
        self.log = []

    def add_transaction(self,income):
        """Add an income item to the ledger"""

        validator = Validator()
        new_transaction = Transaction(validator.text('name'),validator.value(),validator.text('category'),validator.date(),income)
        self.log.append(new_transaction)
        
        print('Added transaction to log')
        time.sleep(0.6)
        return new_transaction
        
    # def view_transactions(self):

    #     with open('log.txt') as f:
    #         print(f.read())

    #     print('-'*80,end='\n\n')
    #     input('Press any key to return')

    def summary(self):
        total_income = sum([item.value for item in self.log if item.income == True])
        total_expense = sum([item.value for item in self.log if item.income == False])
        print('-'*80)
        print(f'Total Income   | £{total_income:>10.2f}')
        print(f'Total Expenses | £{total_expense:>10.2f}')
        print(f'Net            | £{total_income - total_expense:>10.2f}')
        print('-'*80,end='\n\n')
        input('Press any key to return')
            
    def _add_test_transactions(self):
        for i in range(5):

            new_transaction = Transaction('test',random.randint(1,5000),'test category','now',True if random.randint(1,2) == 1 else False)
            self.log.append(new_transaction)
            self.append_to_file('log.txt','\n' + new_transaction.__str__())

class TextFileManager:
    def setup_file(self,file):
        with open(file,'w') as f:
            f.write(f'Type    | Name                |      Value | Category            | Date\n' + '-'*80)

    def append_to_file(self,file,text):
        with open(file,'a') as f:
            f.write(text)

    def read_file(self,file):
        with open(file) as f:
            return f


def main():
    """Running main menu"""

    ledger = Ledger()
    file_manager = TextFileManager();    

    file_name = input('Enter File name: ') + '.txt'
    file_manager.setup_file(file_name)
    
    menu_options = ['Add income','Add an expense','View transactions',
                    'View summary','View by category','Exit application',
                    'add test transactions']
    menu_indexed = {}

    while True:

        for index,name in enumerate(menu_options,start=1):
            print(f'{index}. {name}')
            menu_indexed.update({index: name})

        user_input = int(input('Select an option from the menu above: '))
        print()
        
        match menu_indexed[user_input]:
            case 'Add income':
                new_transaction = ledger.add_transaction(True)
                file_manager.append_to_file(file_name,'\n' + new_transaction.__str__())
            case 'Add an expense':
                ledger.add_transaction(False)
            case 'View transactions':
                file_manager.read_file(file_name)
                print('-'*80,end='\n\n')
                input('Press any key to return')
            case 'View summary':
                ledger.summary()
            case 'add test transactions':
                ledger._add_test_transactions()
            case 'Exit application':
                break

if __name__ == '__main__':
    main()