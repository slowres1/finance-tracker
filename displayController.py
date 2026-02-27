class Display:
    def add_border_lines(self, fn, length):
        print('-'*length)
        fn()
        print('-'*length)

    def show_menu(self, menu_indexed):
        for key,item in menu_indexed.items():
            print(f'{key}: {item}')        
        

    def added_to_log_message(self, transaction):
        print(f'Added: {transaction} to log.')

    def show_all_transactions(self, log):
        def content():
            for transaction in log:
                print(transaction)

        self.add_border_lines(content,80)

    def show_summary_table(self, summary_dict):
        def content():
            print(f'***** {'Total Income':<20}: £{summary_dict['income']:>10.2f} *****')
            print(f'***** {'Total Expenses':<20}: £{summary_dict['expense']:>10.2f} *****')
            print(f'***** {'Net':<20}: £{summary_dict['net']:>10.2f} *****')

        self.add_border_lines(content,45)
    
    def show_category_table(self, category_dict):
        def content():
            print(f'{'Category':<14}| {'Count':<10}| {'Total':<10}')
            for category, values in category_dict.items():
                print(f'{category.capitalize():<14}',end='| ')
                print(f'{values['count']:<10}',end='| ')
                print(f'£{values['sum']:>8.2f}')

        self.add_border_lines(content,45)