import time
from transaction import Transaction
from validator import Validator
from storageController import StorageController

class Log:
    """Contains logic to control the log itself - adding, getting and removing items"""

    def __init__(self):
        self.log = []

    def add_transaction_to_log(self,transaction):
        self.log.append(transaction)
        self.set_transaction_ids()

    def get_transaction_by_id(self,id):
        try:
            return [transaction for transaction in self.log if transaction.id == id][0]
        except:
            return 'Transaction does not exist!'

    def remove_transaction(self,transaction):
        try:
            index = self.log.index(transaction)
            removed_transaction = self.log.pop(index)
            self.set_transaction_ids()
            return removed_transaction
        except:
            return 'Transaction does not exist!'
    
    def set_transaction_ids(self):
        for index, transaction in enumerate(self.log, start=1):
            transaction.id = index

    def display_all_transactions(self):
        for transaction in self.log:
            print(transaction)

from datetime import datetime

class LogController:
    """Contains logic for generating transactions and validating inputs into log"""

    storageController = StorageController('test.txt')

    def new_transaction_from_input(self, log, income_expense = True):
        validator = Validator()
        new_transaction = Transaction(
            value = validator.value(),
            category = validator.text('category'),
            date = datetime.now().strftime('%Y-%m-%d  %H:%M'),
            income = income_expense
        )
        log.add_transaction_to_log(new_transaction)

    def save_transaction_to_file(self, transaction, storageController):
        storageController.save_to_file()

        
    # def summary(self):
    #     total_income = sum([item.value for item in self.log if item.income == True])
    #     total_expense = sum([item.value for item in self.log if item.income == False])
    #     print('-'*80)
    #     print(f'Total Income   | £{total_income:>10.2f}')
    #     print(f'Total Expenses | £{total_expense:>10.2f}')
    #     print(f'Net            | £{total_income - total_expense:>10.2f}')
    #     print('-'*80,end='\n\n')
    #     input('Press any key to return')
            
    # def _add_test_transactions(self):
    #     for i in range(5):

    #         new_transaction = Transaction('test',random.randint(1,5000),'test category','now',True if random.randint(1,2) == 1 else False)
    #         self.log.append(new_transaction)
    #         self.append_to_file('log.txt','\n' + new_transaction.__str__())

log = Log()
control = LogController()

log.add_transaction_to_log(Transaction(500,'test','today',True))
control.new_transaction_from_input(log)

# print(log.get_transaction_by_id(1))
log.display_all_transactions()

log.remove_transaction(log.get_transaction_by_id(1))

log.display_all_transactions()