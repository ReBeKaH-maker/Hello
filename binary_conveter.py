binary_str = input("Enter a binary number (only 0s and 1s): ").strip()

if binary_str and all(ch in "01" for ch in binary_str):
    decimal = int(binary_str, 2)
    print(f"Decimal of {binary_str}: {decimal}")
else:
    print("Invalid choice. Please enter only 0s and 1s.")