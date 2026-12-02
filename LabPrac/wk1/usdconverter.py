x = input ("Input amount in USD: ")

num1 = float(x)
num2 = float(num1 * 0.78) # 0.78 correct as of time of creation

print (f"${num1:.2f} in USD is £{num2:.2f} in GBP")
