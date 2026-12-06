class Student:
    def __init__(self, name,roll_no,phy,chem,maths):
        self.__name = name
        self.__roll_no = roll_no
        self.__phy = phy
        self.__chem = chem
        self.__maths = maths

    def get_name(self):
        return self.__name
    def get_roll_no(self):
        return self.__roll_no
    def get_phy(self):
        return self.__phy
    def get_chem(self):
        return self.__chem
    def get_maths(self):
        return self.__maths
    def set_marks(self, phy,chem,maths):
      if phy < 0 or phy > 100 or chem < 0 or chem > 100 or maths < 0 or maths > 100:
        raise ValueError("Marks cannot be negative or greater than 100")
      else:  
        self.__phy = phy
        self.__chem = chem
        self.__maths = maths

    
    def average(self):
        return (self.phy + self.chem + self.maths) / 3

class EngineeringStudent(Student):
    def __init__(self, name, roll_no, phy, chem, maths, branch):
        super().__init__(name, roll_no, phy, chem, maths)
        self.branch = branch



class Student:
    def __init__(self, name, roll_no, phy, chem, maths):
        self.__name = name
        self.__roll_no = roll_no
        self.__marks = [phy, chem, maths]

    # Getters
    def get_name(self):
        return self.__name

    def get_roll_no(self):
        return self.__roll_no

    def get_marks(self):
        return self.__marks.copy()

    # Setter with validation
    def set_marks(self, phy, chem, maths):
        marks = [phy, chem, maths]

        for mark in marks:
            if mark < 0 or mark > 100:
                raise ValueError("Marks must be between 0 and 100")

        self.__marks = marks

    def average(self):
        return sum(self.__marks) / len(self.__marks)


class EngineeringStudent(Student):
    def __init__(self, name, roll_no, phy, chem, maths, branch):
        super().__init__(name, roll_no, phy, chem, maths)
        self.__branch = branch

    def get_branch(self):
        return self.__branch
