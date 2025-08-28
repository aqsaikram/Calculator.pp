import streamlit as st
import math

st.set_page_config(page_title="Scientific Calculator", page_icon="🧮")

st.title("🧮 Scientific Calculator")

# Input numbers
num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number (for binary operations)", value=0.0)

# Operation selection
operation = st.selectbox(
    "Choose an operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "Power (x^y)",
        "Square Root",
        "Logarithm (base e)",
        "Logarithm (base 10)",
        "Sine (degrees)",
        "Cosine (degrees)",
        "Tangent (degrees)",
        "Modulus (x % y)",
        "Factorial (n!)"
    ]
)

# Perform calculation
result = None
if st.button("Calculate"):
    try:
        if operation == "Addition":
            result = num1 + num2
        elif operation == "Subtraction":
            result = num1 - num2
        elif operation == "Multiplication":
            result = num1 * num2
        elif operation == "Division":
            if num2 != 0:
                result = num1 / num2
            else:
                st.error("❌ Division by zero is not allowed")
        elif operation == "Power (x^y)":
            result = math.pow(num1, num2)
        elif operation == "Square Root":
            if num1 >= 0:
                result = math.sqrt(num1)
            else:
                st.error("❌ Cannot take square root of negative number")
        elif operation == "Logarithm (base e)":
            if num1 > 0:
                result = math.log(num1)
            else:
                st.error("❌ Logarithm undefined for non-positive numbers")
        elif operation == "Logarithm (base 10)":
            if num1 > 0:
                result = math.log10(num1)
            else:
                st.error("❌ Logarithm undefined for non-positive numbers")
        elif operation == "Sine (degrees)":
            result = math.sin(math.radians(num1))
        elif operation == "Cosine (degrees)":
            result = math.cos(math.radians(num1))
        elif operation == "Tangent (degrees)":
            result = math.tan(math.radians(num1))
        elif operation == "Modulus (x % y)":
            if num2 != 0:
                result = num1 % num2
            else:
                st.error("❌ Modulus by zero is not allowed")
        elif operation == "Factorial (n!)":
            if num1 >= 0 and num1 == int(num1):
                result = math.factorial(int(num1))
            else:
                st.error("❌ Factorial only defined for non-negative integers")
    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")

# Display result
if result is not None:
    st.success(f"✅ Result: {result}")
