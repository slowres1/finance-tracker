class Transaction:
    def __init__(self,name,value,category,date,income):
        self.name = name
        self.value = value
        self.category = category
        self.date = date
        self.income = income

    def __str__(self):
        return(f'{'Income' if self.income == True else 'Expense':<8}| {self.name:<20}| £{self.value:>10.2f}| {self.category:<20}| {self.date:<10}')
