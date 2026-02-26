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

from datetime import datetime

class LogController:
    """Contains logic for generating transactions and validating inputs into log"""
    def __init__(self):
        self.storageController = StorageController('test.txt')
        self.log = Log()

    def new_transaction_from_input(self, log, income_expense = True):
        validator = Validator()
        new_transaction = Transaction(
            value = validator.value(),
            category = validator.text('category'),
            date = datetime.now().strftime('%Y-%m-%d  %H:%M'),
            income = income_expense
        )
        self.log.add_transaction_to_log(new_transaction)

    def new_transaction_from_dict(self, dict):
        """Creates transaction from a json dict"""
        new_transaction = Transaction(
            value = dict['value'],
            category = dict['category'],
            date = dict['date'],
            income = dict['income']
        )
        self.log.add_transaction_to_log(new_transaction)

    def save_transaction_to_file(self, transaction):
        self.storageController.save_to_file(transaction.to_dict())

    def save_all_transactions_to_file(self,overwrite=False):
        if overwrite is True:
            self.storageController.clear_file()
        for transaction in self.log.log:
            self.save_transaction_to_file(transaction)

    def load_transactions_from_file(self):
        transaction_list = self.storageController.load_from_file()
        for transaction in transaction_list:
            self.new_transaction_from_dict(transaction)

    def display_all_transactions(self):
        for transaction in self.log.log:
            print(transaction)

# log = Log()
control = LogController()

# log.add_transaction_to_log(Transaction(500,'test','today',True))
# log.add_transaction_to_log(Transaction(400,'test','today',True))
# log.add_transaction_to_log(Transaction(5340,'test','tomorrow',True))
# log.add_transaction_to_log(Transaction(60,'test','today',False))

# log.display_all_transactions()

control.load_transactions_from_file()

control.save_all_transactions_to_file()