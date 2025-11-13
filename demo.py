print('Rise & Shine!')

# Function to calculate the factorial of a number
def calculate_factorial(n):
    # Set a breakpoint on this line to inspect the input 'n'
    if n < 0:
        return "Factorial is not defined for negative numbers"
    
    result = 1
    # Set a breakpoint on the 'for' loop line to step through each iteration
    for i in range(1, n + 1):
        # The loop variable 'i' and 'result' change on each step
        result = result * i 
    
    return result

# --- Main Program Execution ---

# 1. Variable Assignment Breakpoint:
# Set a breakpoint here to see the initial value of 'number'
number = 5 
print(f"Calculating factorial for {number}")

# 2. Function Call Breakpoint:
# Set a breakpoint here and use 'Step Into' (F11) to jump inside the function
final_result = calculate_factorial(number)

# 3. Output Breakpoint:
# Set a breakpoint here to inspect the value of 'final_result'
print(f"The final result is: {final_result}")

# Another simple loop to practice stepping over
total = 0
for count in range(10, 13):
    total += count
    
print(f"The total sum is: {total}")
