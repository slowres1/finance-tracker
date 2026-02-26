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
