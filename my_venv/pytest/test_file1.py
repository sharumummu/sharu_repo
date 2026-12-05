# Function to be tested
def add_numbers(a, b):
    return a + b

# Test Case 1: Should PASS
def test_addition_pass():
    assert add_numbers(2, 3) == 5

# Test Case 2: Should PASS
def test_string_check():
    message = "Jenkins Pytest Automation"
    assert "Pytest" in message

# Test Case 3: Should FAIL
def test_numerical_check():
    r = add_numbers(15, 20)
    assert 35 == r, f"result for 15 & 20 is {r}, not 30"