import re
import json

class StorageController:
    """uses json to store transactions"""
    def __init__(self,text_file):
        if re.match(text_file, '.*\.txt$'):
            self.text_file = text_file
        else:
            self.text_file = text_file + '.txt'

    def save_to_file(self,item):
        with open(self.text_file,'w') as f:
            f.write(json.dumps(item))    

