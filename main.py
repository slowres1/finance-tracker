
class TextFileManager:
    def setup_file(self,file):
        with open(file,'w') as f:
            f.write(f'Type    | Name                |      Value | Category            | Date\n' + '-'*80)

    def append_to_file(self,file,text):
        with open(file,'a') as f:
            f.write(text)

    def read_file(self,file):
        with open(file) as f:
            return f


def main():
    """Running main menu"""

    ledger = log()
    file_manager = TextFileManager();    

    file_name = 'saved/' + input('Enter File name: ') + '.txt'
    file_manager.setup_file(file_name)
    
    menu_options = ['Add income','Add an expense','View transactions',
                    'View summary','View by category','Exit application',
                    'add test transactions']
    menu_indexed = {}

    while True:

        for index,name in enumerate(menu_options,start=1):
            print(f'{index}. {name}')
            menu_indexed.update({index: name})
        
        try:
            user_input = int(input('Select an option from the menu above: '))
        except:
            print('Please enter a valid number')
            continue

        print()
        
        match menu_indexed[user_input]:
            case 'Add income':
                new_transaction = ledger.add_transaction(True)
                file_manager.append_to_file(file_name,'\n' + new_transaction.__str__())
            case 'Add an expense':
                ledger.add_transaction(False)
            case 'View transactions':
                file_manager.read_file(file_name)
                print('-'*80,end='\n\n')
                input('Press any key to return')
            case 'View summary':
                ledger.summary()
            case 'add test transactions':
                ledger._add_test_transactions()
            case 'Exit application':
                break

if __name__ == '__main__':
    main()