basenumber = int(input("Enter the base number"))
exponentnumber = int(input("Enter the exponent number"))
answer = 1
for i in range(exponentnumber):
    answer *= basenumber
print(f"The base number {basenumber} raised to the exponent {exponentnumber} is {answer}")