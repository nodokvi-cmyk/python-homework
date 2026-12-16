# 1.
sentence = "Python is an interesting programming language"

# 1) length
print(len(sentence))

# 2) first 10 chars
print(sentence[:10])

# 3) last 10 chars
print(sentence[-10:])

# 4) replace interesting with powerful
replaced_sentence = sentence.replace("interesting", "powerful")
print(replaced_sentence)

# 5) uppercase
print(sentence.upper()) # აქ ორიგინალი ცვლადი იგულისხმება თუ powerful-ით ჩანაცვლებული?
print(replaced_sentence.upper()) # ეს ვერსიაც ყოველი შემთხვევისთვის

# 6) lowercase
print(sentence.lower())
print(replaced_sentence.lower())
# ------------------------

print()

# 2.

first_name = str(input("Enter your first name: ").strip())
surname = str(input("Enter your last name: ").strip())
age = int(input("Enter your age: "))
city = str(input("Enter your city: ").strip())
favorite_language = str(input("Enter your favorite programming language: ").strip())
hobby = str(input("Enter your hobby: ").strip())


header = f"{"=" * 10} {"my profile".upper()} {"=" * 10}"
print(header)
print()

print(
    f"Name: {first_name.title()} {surname.title()}", 
    f"Age: {age}", 
    f"City: {city.title()}",
    f"Favorite Programming Language: {favorite_language}",
    f"Hobby: {hobby.capitalize()}",
    sep="\n")

print()
print("=" * len(header))