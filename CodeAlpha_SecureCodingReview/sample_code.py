import hashlib

# Example 1: Hardcoded password
password = "admin123"

# Example 2: Insecure use of eval()
user_input = "2 + 3"
result = eval(user_input)

# Example 3: Weak hashing algorithm
data = "Hello Cyber Security"
hashed_data = hashlib.md5(data.encode()).hexdigest()

# Example 4: Use of assert for validation
age = 20
assert age >= 18

print("Password:", password)
print("Calculation result:", result)
print("Hashed data:", hashed_data)
print("Age:", age)