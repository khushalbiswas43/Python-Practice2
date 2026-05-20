name = "Khushal"

#name[1] = "a" # This is not allowed
print(name)
print(len(name)) # len() is use for how many value
print(name.lower()) 
print(name.upper())
print(len(name.strip()))

print(name.replace("h", "a"))

print(name.isalpha())

int = "123"
print(int.isnumeric())
print(int.isdigit())

fruits = "apple, banana, orange"
print(fruits.split(","))

items = ["apple", "banana", "orange"]
print(",".join(items))

code = "Hello World!"
print(code.find("World"))

email = "test@gmail.com"

print(email.startswith("test"))
print(email.endswith(".com"))