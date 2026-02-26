class Transaction:
    def __init__(self,value,category,date,income):
        self.id = 0
        # self.name = name
        self.value = value
        self.category = category
        self.date = date
        self.income = income

    def __str__(self):
        return(f'Transaction No. {self.id}: £{self.value:.2f} {'Income' if self.income is True else 'Expense'} on {self.date}. Category: {self.category}')

    def tabulated_str(self):
        return(f'{'Income' if self.income == True else 'Expense':<8}| £{self.value:>10.2f}| {self.category:<20}| {self.date:<10}')

    def to_dict(self):
        return {
            'id': self.id,
            'value': self.value,
            'category': self.category,
            'date': self.date,
            'income': self.income
        }