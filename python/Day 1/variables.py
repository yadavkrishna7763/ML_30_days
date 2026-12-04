user_name=input("Enter your name=\n")
print(user_name)
age_text=input("Enter your age =\n")
print("type before casting:", type(age_text))

#convert input string to int so we can do match
age=int(age_text)
next_year_age = age+1
print("Hello", user_name, "- next year you turn", next_year_age)
