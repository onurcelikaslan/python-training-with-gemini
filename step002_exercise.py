raw_csv = "  alice , 28 , Senior Engineer  "

tokens = raw_csv.split(",")

name = tokens[0].strip()
age = tokens[1].strip()
role = tokens[2].strip()


print(f"User {name} is {age} years old and works as {role}.")