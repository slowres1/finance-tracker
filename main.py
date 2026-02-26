from controller import Controller

def main():
    control = Controller()
    
    menu_options = ['Add income',
                    'Add an expense',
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
                print(f'Added: {new_transaction} to log.')
            case 'Add expense':
                new_transaction = control.new_transaction_from_input(income_expense=False)
                print(f'Added: {new_transaction} to log.')
            case 'View transactions':
                control.display_all_transactions()
            case 'View summary':
                # ledger.summary()
                continue
            case 'add test transactions':
                # ledger._add_test_transactions()
                continue
            case 'Exit application':
                break

        input('Press any key to return')

if __name__ == '__main__':

    main()

    # control = Controller()

    # # log.add_transaction_to_log(Transaction(500,'test','today',True))
    # # log.add_transaction_to_log(Transaction(400,'test','today',True))
    # # log.add_transaction_to_log(Transaction(5340,'test','tomorrow',True))
    # # log.add_transaction_to_log(Transaction(60,'test','today',False))

    # # log.display_all_transactions()

    # control.load_transactions_from_file()

    # control.save_transactions_to_file()