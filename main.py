from controller import Controller
from displayController import Display

def main():
    control = Controller()
    display = Display()

    menu_options = ['Add income',
                    'Add expense',
                    'View transactions',
                    'View summary',
                    'View by category',
                    'Exit application',
                    ]
    
    menu_indexed = {}
    for index,name in enumerate(menu_options,start=1):
        menu_indexed.update({index: name})

    while True:

        new_transaction = None

        for key,item in menu_indexed.items():
            print(f'{key}: {item}')        
        
        try:
            user_input = int(input('Select an option from the menu above: '))
        except:
            print('Please enter a valid number')
            continue

        print()
        
        match menu_indexed[user_input]:
            case 'Add income':
                new_transaction = control.new_transaction_from_input(income_expense=True)
                display.added_to_log_message(new_transaction)
            case 'Add expense':
                new_transaction = control.new_transaction_from_input(income_expense=False)
                display.added_to_log_message(new_transaction)
            case 'View transactions':
                display.show_all_transactions(control.log.log)
            case 'View summary':
                display.show_summary_table(control.get_summary())
            case 'View by category':
                display.show_category_table(control.get_total_by_category())
            case 'add test transactions':
                # ledger._add_test_transactions()
                continue
            case 'Exit application':
                break

        input('Press any key to return')

if __name__ == '__main__':
    main()
