from pydantic import BaseModel, ValidationError

# Your tasks:

# 1. Create all three models.


# Model 1: Address
# Field	Type	Requirement
# city	str	Required
# state	str	Required
# pincode	int	Required

class Address(BaseModel):
    city : str
    state : str
    pincode : int

# Model 2: Education
# Field	Type	Requirement
# degree	str	Required
# university	str	Required
# passing_year	int	Required

class Education(BaseModel):
    degree : str
    university : str
    passing_year : int

# Model 3: Candidate
# Field	Type	Requirement
# candidate_id	int	Required
# name	str	Required
# email	str	Required
# address	Address	Nested model
# education	Education	Nested model

class Candidate(BaseModel):
    candidate_id : int
    name : str
    email : str
    address : Address
    education : Education

# 2. Create one candidate using nested dictionaries.

candidate1 = Candidate(candidate_id=101, name="ekka", email="ekka@gmail.com", 
                       address={
                           "city":"Nashik",
                           "state":"MH",
                           "pincode":422104
                       },
                       education={
                           "degree":"Mechanical",
                           "university":"SPPU",
                           "passing_year":"2022"
                       })

print(candidate1)
# 3. Create another candidate using existing Address and Education objects.

address1 = Address(city="Pune", state="MH", pincode=411033)
education1 = Education(degree="Mech", university="Bahinabai", passing_year=2023)
candidate2=Candidate(candidate_id=101, name="ekka", email="ekka@gmail.com", 
                       address = address1, education=education1) 

print(candidate2)
# 4. Pass an invalid pincode and handle the ValidationError.

try:

    address2 = Address(city="Nagpur", state="MH", pincode="abc") #showing name error 
    education2 = Education(degree="Civil", university="Bahinabai", passing_year=2023)
    candidate3=Candidate(candidate_id=101, name="ekka", email="ekka@gmail.com", 
                        address = address1, education=education1) 

except ValidationError as e:
    print("Total errors :", e.error_count())
# 5. Print the total number of errors and their locations.

    for error in e.errors():
        print("Error field", error['loc'])

# 6. Print the candidate using model_dump().

print(candidate1.model_dump())