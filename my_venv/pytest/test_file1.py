# Function to be tested
def add_numbers(a, b):
    return a + b

def mul(a, b):
    return a * b

# Test Case 1: Should PASS
def test_addition_pass():
    assert add_numbers(2, 3) == 5

# Test Case 2: Should PASS
def test_string_check():
    message = "Jenkins Pytest Automation"
    assert "Pytest" in message

# Test Case 3: Should PASS
def test_numerical_check():
    assert 35 == add_numbers(15, 20), f"result for 15 & 20 is {add_numbers(15, 20)}, not 30"


# Test Case 4: Should FAIL
def test_numerical_check():
    assert 99 == mul(5, 20), f"result for 15 & 20 is {mul(5, 20)}, not 30"