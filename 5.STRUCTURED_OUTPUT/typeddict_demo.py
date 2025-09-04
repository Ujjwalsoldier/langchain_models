from typing import TypedDict

class person(TypedDict):

    name:str
    age:int


new_person : person = {'name':'ujjwal' , 'age' : 26}
print(new_person)