# Imports
from Admin import Admin
from Doctor import Doctor
from Patient import Patient

def main():
    """
    the main function to be ran when the program runs
    """

    # Initialising the actors
    admin = Admin('admin', '123', 'Admin User', 'Hospital HQ')
    
    # Initialize with sample data (in-memory only)
    doctors = [
        Doctor(1, 'John', 'Smith', 'Internal Medicine'), 
        Doctor(2, 'Jane', 'Doe', 'Pediatrics'), 
        Doctor(3, 'Carlos', 'Rodriguez', 'Cardiology')
    ]
    
    patients = [
        Patient('Sara', 'Smith', 20, '07012345678', ['Fever', 'Headache'], 'B1 234', 1, 'Infectious Disease'),
        Patient('Mike', 'Jones', 37, '07555551234', ['Chest pain'], 'L2 2AB', 2, 'Cardiac'),
        Patient('David', 'Smith', 15, '07123456789', ['Sore throat'], 'C1 ABC', 3, 'Pediatric')
    ]
    
    discharged_patients = []

    print("\n" + "="*60)
    print("     HOSPITAL MANAGEMENT SYSTEM")
    print("="*60 + "\n")

    # keep trying to login until the login details are correct
    while True:
        if admin.login():
            print("\n✓ Login successful!\n")
            running = True  # allow the program to run
            break
        else:
            print('✗ Incorrect username or password.\n')

    while running:
        # print the menu
        print("\n" + "="*60)
        print("MAIN MENU")
        print("="*60)
        print(' 1 - Register/view/update/delete doctor')
        print(' 2 - Manage patients (view/assign/discharge/relocate)')
        print(' 3 - View discharged patients')
        print(' 4 - Management reports & hospital statistics')
        print(' 5 - Print all doctors/patients')
        print(' 6 - Update admin details')
        print(' 7 - Quit')
        print("="*60)

        # get the option
        op = input('\nOption: ').strip()

        if op == '1':
            # 1- Register/view/update/delete doctor
            admin.doctor_management(doctors)

        elif op == '2':
            # 2- Manage patients
            print("\n-----Patient Management-----")
            print(' 1 - View all patients')
            print(' 2 - Assign doctor to patient')
            print(' 3 - Discharge patient')
            print(' 4 - Relocate patient to another doctor')
            print(' 5 - Back to main menu')
            
            patient_op = input('\nOption: ').strip()
            
            if patient_op == '1':
                admin.view_patient(patients)
            elif patient_op == '2':
                admin.assign_doctor_to_patient(patients, doctors)
            elif patient_op == '3':
                admin.discharge(patients, discharged_patients)
            elif patient_op == '4':
                admin.relocate_patient(patients, doctors)
            elif patient_op == '5':
                continue
            else:
                print('Invalid option.')

        elif op == '3':
            # 3- View discharged patients
            admin.view_discharge(discharged_patients)

        elif op == '4':
            # 4- Management reports and overall hospital statistics
            admin.generate_management_report(doctors, patients)

        elif op == '5':
            # 5- Print all details
            print("\n-----Print All-----")
            print(' 1 - Print all doctors')
            print(' 2 - Print all patients')
            print(' 3 - Back to main menu')
            
            print_op = input('\nOption: ').strip()
            
            if print_op == '1':
                admin.print_all_doctors(doctors)
            elif print_op == '2':
                admin.print_all_patients(patients)
            elif print_op == '3':
                continue
            else:
                print('Invalid option.')

        elif op == '6':
            # 6- Update admin details
            admin.update_details()

        elif op == '7':
            # 7- Quit
            print("\n" + "="*60)
            print("Thank you for using Hospital Management System!")
            print("Note: All data will be lost upon exit (runtime only).")
            print("="*60 + "\n")
            running = False

        else:
            # the user did not enter an option that exists in the menu
            print('\n✗ Invalid option. Please try again.')

if __name__ == '__main__':
    main()
