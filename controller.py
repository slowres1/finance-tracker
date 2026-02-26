from datetime import datetime
from transaction import Transaction
from validator import Validator
from storageController import StorageController
from log import Log

class Controller:
    """Contains logic for generating transactions and validating inputs into log"""
    def __init__(self):
        self.storageController = StorageController('test.txt')
        self.validator = Validator()
        self.log = Log()

    def new_transaction_from_input(self, income_expense = True):
        new_transaction = Transaction(
            value = self.validator.value(),
            category = self.validator.text('category'),
            date = datetime.now().strftime('%Y-%m-%d  %H:%M'),
            income = income_expense
        )
        self.log.add_transaction_to_log(new_transaction)
        return new_transaction

    def new_transaction_from_dict(self, dict):
        new_transaction = Transaction(
            value = dict['value'],
            category = dict['category'],
            date = dict['date'],
            income = dict['income']
        )
        self.log.add_transaction_to_log(new_transaction)
        return new_transaction
        
    def save_transactions_to_file(self,overwrite=False):
        if overwrite is True:
            self.storageController.clear_file()
        for transaction in self.log.log:
            self.storageController.save_to_file(transaction.to_dict())

    def load_transactions_from_file(self):
        transaction_list = self.storageController.load_from_file()
        for transaction in transaction_list:
            self.new_transaction_from_dict(transaction)

    def display_all_transactions(self):
        for transaction in self.log.log:
            print(transaction)
