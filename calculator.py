# ─────────────────────────────────────────
# CALCULATOR PROGRAM
# ─────────────────────────────────────────

# --- FUNCTIONS (each does ONE job) ---

def add(a, b):
    return a + b          # addition

def subtract(a, b):
    return a - b          # subtraction

def multiply(a, b):
    return a * b          # multiplication

def divide(a, b):
    if b == 0:            # guard against dividing by zero
        return "❌ Error: Cannot divide by zero"
    return a / b          # division


# --- MAIN PROGRAM ---

print("============================")
print("       🧮 CALCULATOR        ")
print("============================")

# Step 1: Get numbers from user
num1 = float(input("Enter first number:  "))
num2 = float(input("Enter second number: "))

# Step 2: Show menu
print("\nChoose an operation:")
print("  1 → Add")
print("  2 → Subtract")
print("  3 → Multiply")
print("  4 → Divide")

# Step 3: Get their choice
choice = input("\nEnter choice (1/2/3/4): ")

# Step 4: Run the right function
if choice == "1":
    result = add(num1, num2)
    symbol = "+"
elif choice == "2":
    result = subtract(num1, num2)
    symbol = "-"
elif choice == "3":
    result = multiply(num1, num2)
    symbol = "×"
elif choice == "4":
    result = divide(num1, num2)
    symbol = "÷"
else:
    result = "❌ Invalid choice"
    symbol = "?"

# Step 5: Display result
print(f"\n✅ {num1} {symbol} {num2} = {result}")
