import json

employees = [
    {"name": "Rahul", "department": "IT", "salary": 45000, "age": 25},
    {"name": "Amit", "department": "HR", "salary": 35000, "age": 28},
    {"name": "Priya", "department": "IT", "salary": 55000, "age": 26},
    {"name": "Neha", "department": "Finance", "salary": 40000, "age": 24},
    {"name": "Arjun", "department": "IT", "salary": 60000, "age": 30},
    {"name": "Sneha", "department": "HR", "salary": 38000, "age": 27}
]

def user_Opinion():
    second_Option = input("\n\t-- Do You Want To Try Again(Y/N): ").strip().lower()
    if second_Option == "y":
        return True
    else:
        return False

while True:
    
    print("\n\t\t===== EMPLOYEE DATA ANALYZER =====\n\n1. Display all employees\n2. Average salary\n3. Highest-paid employee\n4. Filter by department\n5. Search employee\n6. Department statistics\n7. Export JSON\n8. Exit\n")

    option = int(input("Enter The Option: "))
    match (option):
        case (1):
            print("-- You enter 1 to Display all employees")
            for  index, employee in enumerate(employees):
                print(f"{index}. {employee["name"]}")
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
            
        case (2):
            total_Salary = 0
            print("-- You enter 2 to show Average salary")
            for employee in employees:
                total_Salary += employee["salary"]
            avg_salary = total_Salary/len(employees)
            print (f"the average salary is {avg_salary}")
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
            
        case (3):
            print("-- You enter 3 to show Highest-paid employee")
            highest_paid = max(employees, key =lambda x : x["salary"])
            print("Highest paid employee is: ",highest_paid["name"]," with Salary: ",highest_paid["salary"])
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
        
        case (4):
            print("-- You enter 4 to Filter by department")
            emp_map = {}

            for employee in employees:
                if (employee["department"] not in emp_map): emp_map[employee["department"]] = [employee["name"]]
                else: emp_map[employee["department"]].append(employee["name"])
            print("the list of employee by depertment is: ", emp_map)
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
            
        case (5):
            print("-- You enter 5 to Search employee")
            emp_name = input("Enter The Name Of The Employee: ").strip().lower()
            emp_list = []
            for employee in employees:
                if (emp_name in employee["name"].strip().lower()):
                    emp_list.append(employee["name"])
            if(emp_list):
                for index, val in enumerate(emp_list):
                    print(f"{index+1}. {val}")
            else:
                print("No Match Found !")
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
            
        case (6):
            print("-- You enter 6 to show Department statistics")
            emp_list = []
            emp_map = {"department":"", "employee_names":[],"total_salary": 0, "total_employee": 0 ,"average_salary": 0}

            for employee in employees:
                emp_map = {}

                if not emp_list:
                    emp_map["department"] = employee["department"]
                    emp_map["total_salary"] = employee["salary"]
                    emp_map["total_employee"] = 1
                    emp_map["average_salary"] = int(emp_map["total_salary"] / emp_map["total_employee"])
                    emp_map["employee_names"] = [employee["name"]]
                    emp_list.append(emp_map)
                
                else:
                    emp_record = next((emp for emp in emp_list if emp["department"] == employee["department"]), None)
                    if(emp_record):
                        print(employee["department"]," Department already exists")
                        emp_record["total_salary"] += employee["salary"]
                        emp_record["total_employee"] += 1
                        emp_record["employee_names"].append(employee.get("name"))
                        emp_record["average_salary"] += int(emp_record["total_salary"] / emp_record["total_employee"])
                        
                    else:
                        print(employee["department"]," new Department")
                        emp_map["department"] = employee["department"]
                        emp_map["total_salary"] = employee["salary"]
                        emp_map["total_employee"] = 1
                        emp_map["average_salary"] = int(emp_map["total_salary"] / emp_map["total_employee"])
                        emp_map["employee_names"] = [employee["name"]]
                        emp_list.append(emp_map)
            print("emp_list----->",emp_list)
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break

        case (7):
            print("-- You enter 7 to Export JSON")
            with open('employee.json','w') as file:
                json.dump(employees, file, indent = 4)
            print('json file creation is successfully done.')
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break
            
        case (8):
            print("-- You enter 8 to Exit")
            break
        case _:
            print("-- You Entered Invalid Input.")
            if user_Opinion():
                continue 
            else:
                print("Thank You..!")
                break