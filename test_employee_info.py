import employee_info as i

def test_get_employees_by_age_range():
    expected_output= [{"name": "Mary", "age": 23, "department": "Marketing", "salary": 56000}]
    
    result = i.get_employees_by_age_range(22,24)

    assert(result==expected_output)
def test_calculate_average_salary():
    expected_output=60166.666666666664
    result= i.calculate_average_salary()
    assert(expected_output==result)

def test_get_employees_by_dept():

    expected_output = [
        {"name": "John", "age": 30, "department": "Sales", "salary": 50000},
        {"name": "Peter", "age": 40, "department": "Sales", "salary": 60000}
    ]

    result = i.get_employees_by_dept("Sales")

    assert result == expected_output