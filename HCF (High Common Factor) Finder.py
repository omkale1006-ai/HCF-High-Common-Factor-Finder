# 🖐️ Welcome Message
print("🌟 Welcome to the H.C.F (Highest Common Factor) Calculator! 🌟")
print("Let's find the H.C.F of two numbers. 💡\n")

# Function to calculate HCF
def hcf(a, b):
    if a > b:
        smaller = b
    else:
        smaller = a
    for i in range(1, smaller + 1):
        if (a % i == 0) and (b % i == 0):
            hcf_value = i
    return hcf_value

# Taking input from the user
num1 = int(input("👉 Enter the first number: "))
num2 = int(input("👉 Enter the second number: "))

# Displaying the result with emojis and friendly message
result = hcf(num1, num2)
print(f"\n✅ The H.C.F of {num1} and {num2} is {result} 🎉")
print("Thank you for using the H.C.F Calculator! Have a great day! 🌈")
