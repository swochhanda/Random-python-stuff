'''A python dataclass is a decorator (@dataclass) from the built-in dataclasses module (introduced in Python 3.7) that automatically generates repetitive boilerplate methods for classes designed primarily to store data.
 Instead of manually writing __init__, __repr__, and __eq__, you simply declare class attributes with type hints, and Python handles the rest'''



from dataclasses import dataclass

@dataclass
class Person():
    firstName:str      # Type annotation doesn't validate input type
    lastName:str
    age:int
    gender:str
    is_alive:bool=True # default value


person1=Person(
    firstName="Swochhanda",
    lastName="Ghimire",
    age=23,
    gender="Male"
)

print(person1)   # __repr__ is auto generated


