class Fractions:
    def __init__(self,numerator,denominator):
        self.numerator=numerator
        self.denominator=denominator
    
    #__str__ ->Triggers automatically when a string represenation of object is needed
    def __str__(self):
        return f"{self.numerator}/{self.denominator}"
    
    #__add__ -> Triggers automatically when two objects are added
    def __add__(self, other):
       temp_num=self.numerator*other.denominator+other.numerator*self.denominator
       temp_den=other.denominator*self.denominator
       return Fractions(temp_num,temp_den)
    
    #__mul__ -> Triggers automatically when two objects are multiplied
    def __mul__(self, other):
       temp_num=self.numerator*other.numerator
       temp_den=other.denominator*self.denominator
       return Fractions(temp_num,temp_den)
    
        #__truediv__ -> Triggers automatically when two objects are divided
    def __truediv__(self, other):
       temp_num=self.numerator*other.denominator
       temp_den=other.numerator*self.denominator
       return Fractions(temp_num,temp_den)
    
    def to_decimal(self,places=2):  # 2 as a default value
        return round(self.numerator/self.denominator,places)
    
fraction1=Fractions(2,3)
fraction2=Fractions(2,7)
print(fraction1,fraction2)   #Triggers __str__
print(fraction2+fraction1)   #Triggers __add__
print(fraction1*fraction2)   #Triggers __mul__
print(fraction1/fraction2)   #Triggers __truediv__

print(fraction1.to_decimal())
