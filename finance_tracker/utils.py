def get_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid number")

def get_string(prompt):
    return input(prompt).strip()
