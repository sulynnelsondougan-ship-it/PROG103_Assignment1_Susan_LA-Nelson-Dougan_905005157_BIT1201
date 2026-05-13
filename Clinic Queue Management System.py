# Clinic Queue Management System

queue = []

# Function 1: Add Patient
def add_patient():
    # Name validation
    while True:
        name = str(input("Enter Patient Name: "))
        if name.replace(" ", "").isalpha():
            break
        print("Please enter letters only.")

    # Age validation (no crash + realistic range)
    while True:
        try:
            age = int(input("Enter Age (1 - 120): "))
            if 1 <= age <= 120:
                break
            else:
                print("Age must be between 1 and 120.")
        except ValueError:
            print("Please enter numbers only.")

    # Condition validation
    while True:
        condition = input("Condition (Emergency/Normal): ").lower()
        if condition in ["emergency", "normal"]:
            break
        print("Enter Emergency or Normal only.")

    # Priority handling
    if condition == "emergency":
        queue.insert(0, [name, age, condition])
    else:
        queue.append([name, age, condition])

    print("\nPatient added to queue successfully.")


# Function 2: View Queue
def view_queue():
    if len(queue) == 0:
        print("No patients in queue.")
    else:
        print("\nCurrent Queue:")
        for i, p in enumerate(queue, start=1):
            print(f"{i}. Name: {p[0]}, Age: {p[1]}, Condition: {p[2]}")


# Function 3: Serve Patient
def serve_patient():
    if len(queue) == 0:
        print("No patients to serve.")
    else:
        patient = queue.pop(0)
        print(f"\nServing Patient: {patient[0]} ({patient[2]})")


# Main Program
while True:
    print("\n--- Clinic Queue System ---")
    print("1. Add Patient")
    print("2. View Queue")
    print("3. Serve Patient")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_patient()

    elif choice == "2":
        view_queue()

    elif choice == "3":
        serve_patient()

    elif choice == "4":
        print("Thank you for using the system.")
        break

    else:
        print("Invalid choice. Please enter between 1 and 4.")