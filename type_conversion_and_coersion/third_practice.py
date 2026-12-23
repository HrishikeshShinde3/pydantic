# Field	Type	Input to test
# candidate_id	int	"""101"""
# name	str	"""Hrishikesh"""
# experience	float	"""4"""
# is_active	bool	"""yes"""
# expected_salary	float	"""850000.50"""

from pydantic import BaseModel, ValidationError

class Employee(BaseModel):
    candidate_id : int
    name: str
    experience : float
    is_active : bool
    expected_salary : float

try:
    emp1 = Employee(candidate_id = 101, name = 'ram', experience=3.5,
                    is_active=123, expected_salary=18000.25)
    print(emp1)

except ValidationError as e:
    print("Total errors :", e.error_count())

    for error in e.errors():
        print("Field :", error['loc'][0])
        print("Error type :", error['type'])
        print("Error msg :", error["msg"])
