import re
def is_valid_email(email):
  pattern = r"[A-Za-z0-9_%+-]+(\.[A-Za-z0-9_%+-]+)*@([A-Za-z0-9-]+\.)+[A-Za-z]{2,}"
  return re.fullmatch(pattern,email) is not None
email = input("Enter your email:").strip()
if is_valid_email(email):
    print("Valid email address")
else:
    print("invalid email address")
  
