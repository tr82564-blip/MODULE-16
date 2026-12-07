from tkinter import *


# define the objects

# This class stores employee information.
class Employee:

    # This method initializes employee information.
    def __init__(self, first_name, last_name, salary):
        self.first_name = first_name
        self.last_name = last_name
        self.salary = salary
        self.email_address = first_name + "." + last_name + "@company.com"

    # This method calculates the employee bonus.
    def bonus(self, bonus_rate):
        bonus_amount = float(bonus_rate) * float(self.salary)
        return bonus_amount


# This class inherits employee information.
class Manager(Employee):

    # This method calculates the manager long term bonus.
    def long_term_bonus(self):
        bonus_amount = float(self.salary) * 0.40
        return bonus_amount


# function section

# This function calculates, displays and saves all bonuses.
def calculate_bonus():

    # input section

    try:
        bonus_rate = float(bonus_entry.get())

    except ValueError:
        result_label.config(text="Please enter a valid bonus rate.")
        return

    # processing section

    employee1_bonus = employee1.bonus(bonus_rate)
    employee2_bonus = employee2.bonus(bonus_rate)

    manager1_bonus = manager1.long_term_bonus()
    manager2_bonus = manager2.long_term_bonus()

    # output section

    result_text = (
        "Employee Bonus\n\n"

        f"Employee: {employee1.first_name} {employee1.last_name}\n"
        f"Salary: ${employee1.salary:,.2f}\n"
        f"Employee bonus: ${employee1_bonus:,.2f}\n\n"

        f"Employee: {employee2.first_name} {employee2.last_name}\n"
        f"Salary: ${employee2.salary:,.2f}\n"
        f"Employee bonus: ${employee2_bonus:,.2f}\n\n"

        "Manager Long Term Bonus\n\n"

        f"Manager: {manager1.first_name} {manager1.last_name}\n"
        f"Salary: ${manager1.salary:,.2f}\n"
        f"Long term bonus: ${manager1_bonus:,.2f}\n\n"

        f"Manager: {manager2.first_name} {manager2.last_name}\n"
        f"Salary: ${manager2.salary:,.2f}\n"
        f"Long term bonus: ${manager2_bonus:,.2f}"
    )

    result_label.config(text=result_text)

    # file section

    # Create the file or append new results.
    with open("bonus_results.txt", "a") as result_file:
        result_file.write(f"Employee bonus rate: {bonus_rate:.2%}\n\n")
        result_file.write(result_text)
        result_file.write("\n\n--------------------------------\n\n")

    result_label.config(text=result_text + "\n\nResults saved to file.")


# main - execution begins here

# instantiate the objects

employee1 = Employee("Carlos", "Ramirez", 75000.00)
employee2 = Employee("David", "Garcia", 65000.00)

manager1 = Manager("Juan", "Lopez", 90000.00)
manager2 = Manager("Andres", "Rodriguez", 85000.00)


# graphical user interface section

window = Tk()
window.title("Employee and Manager Bonus")
window.geometry("500x550")
window.configure(background="#DBEAFE")


title_label = Label(window,
                    text="Employee and Manager Bonus",
                    font=("Arial", 16, "bold"),
                    bg="#DBEAFE")

title_label.pack(pady=10)


bonus_label = Label(window,
                    text="Enter bonus rate as a decimal (0.10 for 10%):",
                    bg="#DBEAFE")

bonus_label.pack()


bonus_entry = Entry(window, width=25)
bonus_entry.pack(pady=5)


calculate_button = Button(window,
                          text="Calculate Bonus",
                          bg="#4169E1",
                          fg="white",
                          command=calculate_bonus)

calculate_button.pack(pady=10)


result_label = Label(window,
                     text="",
                     bg="#DBEAFE",
                     font=("Arial", 10),
                     justify=LEFT)

result_label.pack(pady=10)


window.mainloop()