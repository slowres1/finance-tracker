from datetime import datetime
from transaction import Transaction
from validator import Validator
from storageController import StorageController
from log import Log

class Controller:
    """Contains logic for generating transactions and validating inputs into log"""
    def __init__(self):
        self.storageController = StorageController('saved.txt')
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
        existing_data = self.storageController.load_from_file()
        for transaction in self.log.log:
            if transaction.to_dict() not in existing_data:
                self.storageController.save_to_file(transaction.to_dict())


    def load_transactions_from_file(self):
        transaction_list = self.storageController.load_from_file()
        for transaction in transaction_list:
            self.new_transaction_from_dict(transaction)

    def get_summary(self):
        def get_total(income_expense):
            return sum([transaction.value for transaction in self.log.log if transaction.income == income_expense])

        return {
            'income':get_total(True),
            'expense':get_total(False),
            'net':get_total(True)-get_total(False),
        }
        
    def get_total_by_category(self):
        category_totals = {}
        for transaction in self.log.log:
            cat = transaction.category.lower()
            if cat not in category_totals:
                category_totals[cat] = {}

            category_totals[cat]['count'] = category_totals[cat].get('count', 0) + 1
            category_totals[cat]['sum'] = category_totals[cat].get('sum', 0) + transaction.value * (1 if transaction.income is True else -1)

        return category_totals

        # total_income = sum([transaction.value for transaction in self.log.log if transaction.income == True])
        # total_expense = sum([item.value for item in self.log if item.income == False])