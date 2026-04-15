# password generator
password = input("Enter your password: ")

# Boolean flags
has_digit = False
has_upper = False
has_special = False

special_chars = "!@#$%^&*()-_=+[]{};:'\",.<>?/\\|`~"

# Check each character
for char in password:
    if char.isdigit():
        has_digit = True
    elif char.isupper():
        has_upper = True
    elif char in special_chars:
        has_special = True

# Check length
is_long = len(password) >= 8

# Final result
if is_long and has_digit and has_upper and has_special:
    print("Strong password! ✅")
else:
    print("Weak password! ❌")

# Bonus: Show which rules passed or failed
print("\nPassword Check Results:")
print("✔ At least 8 characters" if is_long else "✘ Less than 8 characters")
print("✔ Contains a digit" if has_digit else "✘ No digit")
print("✔ Contains an uppercase letter" if has_upper else "✘ No uppercase letter")
print("✔ Contains a special character" if has_special else "✘ No special character")

for i in range(2):
    if i == 1:
        continue
    print(i)
