import os
import hashlib

# 1. Read password from an environment variable
password = os.getenv("APP_PASSWORD")

if password is None:
    print("No application password configured.")

# 2. Avoid eval() and use normal Python operations
first_number = 2
second_number = 3
result = first_number + second_number

# 3. Use SHA-256 instead of MD5 for general-purpose hashing
data = "Hello Cyber Security"
hashed_data = hashlib.sha256(data.encode()).hexdigest()

# 4. Use explicit validation instead of assert
age = 20

if age < 18:
    raise ValueError("Age must be 18 or above.")

print("Calculation result:", result)
print("SHA-256 hash:", hashed_data)
print("Age validation successful.")