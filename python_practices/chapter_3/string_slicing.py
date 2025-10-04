name = input("Enter your name: ")

print(f"Good Morning, {name}")

letter = '''Dear <|Name|>,
You are selected!
<|Date|>'''

print(letter.replace("Name", "Uzair Sajid").replace("Date", "01 Oct 2025"))