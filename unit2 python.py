# Data Wrangler - Analytics Tool

print("====================================")
print("       DATA WRANGLER ANALYTICS")
print("====================================")

# 1. Raw messy data
raw_data = """
 Alice , alice@email.com , 24
bob , bob@gmail.com , 30
CHARLIE, charlie@email.com, 24
David, david@spam.com, 28
Eve, eve@gmail.com, 22
Alice, alice@email.com, 24
"""

# 2. String cleaning and processing
print("\n--- STRING CLEANING ---")

records = raw_data.strip().split("\n")

users = []
emails = []
ages = []

for record in records:
    parts = record.split(",")

    name = parts[0].strip().title()
    email = parts[1].strip().lower()
    age = int(parts[2].strip())

    users.append(name)
    emails.append(email)
    ages.append(age)

print("Cleaned Names:", users)
print("Cleaned Emails:", emails)
print("Cleaned Ages:", ages)


# 3. List processing
print("\n--- LIST PROCESSING ---")

# List comprehension to select users with valid emails
valid_users = [
    users[i]
    for i in range(len(users))
    if "@" in emails[i] and "." in emails[i]
]

print("Users with valid emails:", valid_users)

# Remove duplicate names using a list
unique_users = []

for name in users:
    if name not in unique_users:
        unique_users.append(name)

# Demonstrating list methods
unique_users.sort()

print("Unique and sorted users:", unique_users)

# Append a new user
unique_users.append("Frank")

print("After appending Frank:", unique_users)


# 4. Tuple processing
print("\n--- TUPLE PROCESSING ---")

CONFIG = (100, "Guest", "v1.2")

# Tuple unpacking
max_users, default_user, version = CONFIG

print("Maximum Users:", max_users)
print("Default User:", default_user)
print("Version:", version)

# Tuple methods
age_tuple = tuple(ages)

print("Age Tuple:", age_tuple)
print("Age 24 appears:", age_tuple.count(24), "times")
print("Index of age 30:", age_tuple.index(30))


# 5. Set processing
print("\n--- SET PROCESSING ---")

# Extract unique email domains
domains = {email.split("@")[1] for email in emails}

print("Unique Email Domains:", domains)

# Banned domains
banned_domains = {"spam.com", "fake.com"}

# Identify banned domains
blocked_domains = domains.intersection(banned_domains)

# Allowed domains
allowed_domains = domains.difference(banned_domains)

print("Banned Domains Found:", blocked_domains)
print("Allowed Domains:", allowed_domains)


# 6. Dictionary processing
print("\n--- DICTIONARY PROCESSING ---")

# Dictionary mapping names to ages
user_age = {}

for i in range(len(users)):
    user_age[users[i]] = ages[i]

print("User Age Dictionary:", user_age)

# Dictionary comprehension
age_category = {
    name: age > 25
    for name, age in user_age.items()
}

print("Users older than 25:", age_category)


# 7. Final report
print("\n====================================")
print("          FINAL SUMMARY")
print("====================================")

for name, age in user_age.items():
    if age > 25:
        status = "Above 25"
    else:
        status = "25 or below"

    print(f"Name: {name} | Age: {age} | Status: {status}")

print("\nTotal unique users:", len(user_age))
print("Total unique domains:", len(domains))
print("Banned domains detected:", len(blocked_domains))

print("\nData analysis completed successfully!")