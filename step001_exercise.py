# 1. Type annotation syntax
user_id: int = 101
# 2. None check & reassignment: parentheses around 'if' conditions are unidiomatic in Python
if status_code is None:
    status_code = 200
# 3. Printing the isinstance result
print(isinstance(user_id, int))  # Outputs: True