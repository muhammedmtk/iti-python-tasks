import re
def userNameEmail(name:str , email:str):
    print(f"your name is {name}, your email is {email}")
    




name =input("enter your name:")
while not name.strip() or not name.isalpha():
    name = input("enter valid name:").strip()

email = input("Enter your email: ").strip()
pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

while not re.match(pattern, email):
    email = input("Enter a valid email: ").strip()

userNameEmail(name,email)
userNameEmail(name,email)
    