import re
import json

class StorageController:
    """uses json to store transactions"""
    def __init__(self,text_file):
        if re.match(r'^.*\.txt$', text_file ):
            self.text_file = text_file
        else:
            self.text_file = text_file + '.txt'

    def save_to_file(self,item):
        with open(self.text_file,'a') as f:
            f.write(json.dumps(item) + '\n')    

    def load_from_file(self):
        output = []
        with open(self.text_file) as f:
            for line in f:
                output.append(json.loads(line))
        return output
    
    def clear_file(self):
        with open(self.text_file,'w') as f:
            f.write('')
