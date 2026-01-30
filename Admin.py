import json
import os
from Doctor import Doctor


class Admin:
    """A class that deals with the Admin operations"""
    def __init__(self, username, password, name, address = ''):
        """
        Args:
            username (string): Username
            password (string): Password
            name (string): Name
            address (string, optional): Address Defaults to ''
        """

        self.__username = username
        self.__password = password
        self.__name = name
        self.__address =  address

    def get_username(self):
        return self.__username

    def get_password(self):
        return self.__password

    def get_name(self):
        return self.__name

    def get_address(self):
        return self.__address

    def set_username(self, username):
        self.__username = username

    def set_password(self, password):
        self.__password = password

    def set_name(self, name):
        self.__name = name

    def set_address(self, address):
        self.__address = address

    def to_dict(self):
        return {
            'username': self.__username,
            'password': self.__password,
            'name': self.__name,
            'address': self.__address
        }

    @staticmethod
    def load_admins():
        if not os.path.exists('admins.txt'):
            # Return default admin if file doesn't exist
            return [Admin('admin', '123', 'Default Admin')]
        try:
            with open('admins.txt', 'r') as f:
                data = json.load(f)
                return [Admin(a['username'], a['password'], a['name'], a.get('address', '')) for a in data]
        except Exception:
            return [Admin('admin', '123', 'Default Admin')]

    @staticmethod
    def save_admins(admins):
        with open('admins.txt', 'w') as f:
            json.dump([a.to_dict() for a in admins], f, indent=4)

    def view(self,a_list):
        """
        print a list
        Args:
            a_list (list): a list of printables
        """
        for index, item in enumerate(a_list):
            print(f'{index+1:3}|{item}')
            

    def login(self) :
        """
        A method that deals with the login
        Raises:
            Exception: returned when the username and the password ...
                    ... don`t match the data registered
        Returns:
            string: the username
        """
    
        print("-----Login-----")
        #Get the details of the admin

        username = input('Enter the username: ')
        password = input('Enter the password: ')

        # check if the username and password match the registered ones
        #ToDo1
        if username == self.__username and password == self.__password:
            return True
        else:
            return False


    def find_index(self,index,doctors):
        
            # check that the doctor id exists          
        if index in range(0,len(doctors)):
            
            return True

        # if the id is not in the list of doctors
        else:
            return False
            
    def get_doctor_details(self) :
        """
        Get the details needed to add a doctor
        Returns:
            first name, surname and ...
                            ... the speciality of the doctor in that order.
        """
        first_name = input('Enter the first name: ')
        surname = input('Enter the surname: ')
        speciality = input('Enter the speciality: ')
        return first_name, surname, speciality
        

    def doctor_management(self, doctors):
        """
        A method that deals with registering, viewing, updating, deleting doctors
        Args:
            doctors (list<Doctor>): the list of all the doctors names
        """

        print("-----Doctor Management-----")

        # menu
        print('Choose the operation:')
        print(' 1 - Register')
        print(' 2 - View')
        print(' 3 - Update')
        print(' 4 - Delete')

        #ToDo3
        op = input('Option: ')


        # register
        if op == '1':
            print("-----Register-----")

            # get the doctor details
            print('Enter the doctor\'s details:')
            first_name, surname, speciality = self.get_doctor_details()

            # check if the name is already registered
            name_exists = False
            for doctor in doctors:
                if first_name == doctor.get_first_name() and surname == doctor.get_surname():
                    print('Name already exists.')
                    name_exists = True
                    break  # save time and end the loop

            if not name_exists:
                # Generate new doctor ID
                new_id = len(doctors) + 1
                new_doctor = Doctor(new_id, first_name, surname, speciality)
                doctors.append(new_doctor)
                print('Doctor registered.')

        # View
        elif op == '2':
            print("-----List of Doctors-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

        # Update
        elif op == '3':
            while True:
                print("-----Update Doctor`s Details-----")
                print('ID |          Full name           |  Speciality')
                self.view(doctors)
                try:
                    index = int(input('Enter the ID of the doctor: ')) - 1
                    doctor_index=self.find_index(index,doctors)
                    if doctor_index!=False:
                
                        break
                        
                    else:
                        print("Doctor not found")

                    
                        # doctor_index is the ID mines one (-1)
                        

                except ValueError: # the entered id could not be changed into an int
                    print('The ID entered is incorrect')

            # menu
            print('Choose the field to be updated:')
            print(' 1 First name')
            print(' 2 Surname')
            print(' 3 Speciality')
            op = int(input('Input: ')) # make the user input lowercase

            if op == 1:
                new_first_name = input('Enter the new first name: ')
                doctors[index].set_first_name(new_first_name)
                print('First name updated successfully.')
            elif op == 2:
                new_surname = input('Enter the new surname: ')
                doctors[index].set_surname(new_surname)
                print('Surname updated successfully.')
            elif op == 3:
                new_speciality = input('Enter the new speciality: ')
                doctors[index].set_speciality(new_speciality)
                print('Speciality updated successfully.')
            else:
                print('Invalid option selected.')

        # Delete
        elif op == '4':
            print("-----Delete Doctor-----")
            print('ID |          Full Name           |  Speciality')
            self.view(doctors)

            try:
                doctor_index = int(input('Enter the ID of the doctor to be deleted: ')) - 1
                if doctor_index in range(len(doctors)):
                    del doctors[doctor_index]
                    print('Doctor deleted successfully.')
                else:
                    print('The id entered was not found.')
            except ValueError:
                print('The id entered is incorrect')

        # if the id is not in the list of patients
        else:
            print('Invalid operation choosen. Check your spelling!')


    def view_patient(self, patients):
        """
        print a list of patients
        Args:
            patients (list<Patients>): list of all the active patients
        """
        print("-----View Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

    def assign_doctor_to_patient(self, patients, doctors):
        """
        Allow the admin to assign a doctor to a patient
        Args:
            patients (list<Patients>): the list of all the active patients
            doctors (list<Doctor>): the list of all the doctors
        """
        print("-----Assign-----")

        print("-----Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        patient_index = input('Please enter the patient ID: ')

        try:
            # patient_index is the patient ID mines one (-1)
            patient_index = int(patient_index) -1

            # check if the id is not in the list of patients
            if patient_index not in range(len(patients)):
                print('The id entered was not found.')
                return # stop the procedures

        except ValueError: # the entered id could not be changed into an int
            print('The id entered is incorrect')
            return # stop the procedures

        print("-----Doctors Select-----")
        print('Select the doctor that fits these symptoms:')
        patients[patient_index].print_symptoms() # print the patient symptoms

        print('--------------------------------------------------')
        print('ID |          Full Name           |  Speciality   ')
        self.view(doctors)
        doctor_index = input('Please enter the doctor ID: ')

        try:
            # doctor_index is the patient ID mines one (-1)
            doctor_index = int(doctor_index) -1

            # check if the id is in the list of doctors
            if self.find_index(doctor_index,doctors)!=False:
                    
                # link the patients to the doctor and vice versa
                patients[patient_index].link(doctors[doctor_index].full_name())
                doctors[doctor_index].add_patient(patients[patient_index])
                
                print('The patient is now assign to the doctor.')

            # if the id is not in the list of doctors
            else:
                print('The id entered was not found.')

        except ValueError: # the entered id could not be changed into an in
            print('The id entered is incorrect')


    def discharge(self, patients, discharge_patients):
        """
        Allow the admin to discharge a patient when treatment is done
        Args:
            patients (list<Patients>): the list of all the active patients
            discharge_patients (list<Patients>): the list of all the non-active patients
        """
        print("-----Discharge Patient-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(patients)

        try:
            patient_index = int(input('Please enter the patient ID: ')) - 1
            
            if patient_index in range(len(patients)):
                # Move patient to discharged list
                discharged_patient = patients.pop(patient_index)
                discharge_patients.append(discharged_patient)
                print(f'Patient {discharged_patient.full_name()} has been discharged.')
            else:
                print('The id entered was not found.')
        except ValueError:
            print('The id entered is incorrect')

    def view_discharge(self, discharged_patients):
        """
        Prints the list of all discharged patients
        Args:
            discharge_patients (list<Patients>): the list of all the non-active patients
        """

        print("-----Discharged Patients-----")
        print('ID |          Full Name           |      Doctor`s Full Name      | Age |    Mobile     | Postcode ')
        self.view(discharged_patients)

    def update_details(self):
        """
        Allows the user to update and change username, password and address
        """

        print('Choose the field to be updated:')
        print(' 1 Username')
        print(' 2 Password')
        print(' 3 Address')
        op = int(input('Input: '))

        if op == 1:
            new_username = input('Enter the new username: ')
            self.__username = new_username
            print('Username updated successfully.')

        elif op == 2:
            password = input('Enter the new password: ')
            # validate the password
            if password == input('Enter the new password again: '):
                self.__password = password
                print('Password updated successfully.')
            else:
                print('Passwords do not match.')

        elif op == 3:
            new_address = input('Enter the new address: ')
            self.__address = new_address
            print('Address updated successfully.')

        else:
            print('Invalid option selected.')

    # ===== Enhanced Methods for 50% Level =====
    
    def print_all_doctors(self, doctors):
        """Print detailed information about all doctors"""
        print("\n" + "="*80)
        print("COMPLETE DOCTOR REGISTRY")
        print("="*80)
        print(f"Total Doctors: {len(doctors)}\n")
        
        if not doctors:
            print("No doctors registered in the system.")
            return
            
        for i, doctor in enumerate(doctors, 1):
            print(f"\n[Doctor #{i}]")
            print(f"  ID: {doctor.get_id()}")
            print(f"  Name: {doctor.full_name()}")
            print(f"  Speciality: {doctor.get_speciality()}")
            print(f"  Assigned Patients: {doctor.get_patient_count()}")
            print("-" * 80)
    
    def print_all_patients(self, patients):
        """Print detailed information about all patients"""
        print("\n" + "="*80)
        print("COMPLETE PATIENT REGISTRY")
        print("="*80)
        print(f"Total Patients: {len(patients)}\n")
        
        if not patients:
            print("No patients in the system.")
            return
            
        for i, patient in enumerate(patients, 1):
            print(f"\n[Patient #{i}]")
            print(f"  ID: {patient.get_id()}")
            print(f"  Name: {patient.full_name()}")
            print(f"  Age: {patient.get_age()}")
            print(f"  Mobile: {patient.get_mobile()}")
            print(f"  Postcode: {patient.get_postcode()}")
            print(f"  Assigned Doctor: {patient.get_doctor()}")
            print(f"  Illness Type: {patient.get_illness_type()}")
            print(f"  Symptoms: {', '.join(patient.get_symptoms())}")
            print("-" * 80)
    
    # ===== Helper Methods =====
    
    def group_patients_by_surname(self, patients):
        """Group patients by their surname for display purposes"""
        grouped = {}
        for patient in patients:
            surname = patient.get_surname()
            if surname not in grouped:
                grouped[surname] = []
            grouped[surname].append(patient)
        return grouped
    
    
    # ===== Advanced Methods for 80% Level =====
    
    def relocate_patient(self, patients, doctors):
        """Relocate a patient from one doctor to another"""
        print("-----Relocate Patient-----")
        
        # Show patients with their current doctors
        print('ID |          Full Name           |      Current Doctor      ')
        self.view(patients)
        
        try:
            patient_index = int(input('\nEnter the patient ID to relocate: ')) - 1
            
            if patient_index not in range(len(patients)):
                print('Patient ID not found.')
                return
            
            patient = patients[patient_index]
            current_doctor_name = patient.get_doctor()
            
            print(f"\nCurrent doctor: {current_doctor_name}")
            print("\nAvailable doctors:")
            print('ID |          Full Name           |  Speciality   ')
            self.view(doctors)
            
            new_doctor_index = int(input('\nEnter the new doctor ID: ')) - 1
            
            if self.find_index(new_doctor_index, doctors) == False:
                print('Doctor ID not found.')
                return
            
            # Remove patient from old doctor if assigned
            for doctor in doctors:
                if doctor.full_name() == current_doctor_name:
                    doctor.remove_patient(patient)
                    break
            
            # Assign to new doctor
            new_doctor = doctors[new_doctor_index]
            patient.link(new_doctor.full_name())
            new_doctor.add_patient(patient)
            
            print(f"\nPatient {patient.full_name()} has been relocated to Dr. {new_doctor.full_name()}")
            
        except ValueError:
            print('Invalid input. Please enter a number.')
        except Exception as e:
            print(f'Error during relocation: {e}')
    
    def generate_management_report(self, doctors, patients):
        """Generate comprehensive management report with overall hospital statistics"""
        print("\n" + "="*90)
        print(" " * 30 + "HOSPITAL MANAGEMENT REPORT")
        print("="*90)
        
        # 1. Total number of doctors
        total_doctors = len(doctors)
        print(f"\n1. TOTAL DOCTORS IN SYSTEM: {total_doctors}")
        print("-" * 90)
        
        # 2. Total patients per doctor
        print(f"\n2. PATIENTS PER DOCTOR:")
        print(f"   {'Doctor Name':<30} {'Speciality':<20} {'Patient Count':>15}")
        print("   " + "-" * 85)
        
        total_patients = len(patients)
        for doctor in doctors:
            print(f"   {doctor.full_name():<30} {doctor.get_speciality():<20} {doctor.get_patient_count():>15}")
        
        # 3. Total appointments per doctor (simulated with patient count for now)
        print(f"\n3. APPOINTMENTS PER DOCTOR:")
        print(f"   {'Doctor Name':<30} {'Total Appointments':>20}")
        print("   " + "-" * 85)
        
        for doctor in doctors:
            # In real system, this would track actual appointments
            # For now, we'll use patient count as proxy
            appt_count = doctor.get_appointment_count() if doctor.get_appointment_count() > 0 else doctor.get_patient_count()
            print(f"   {doctor.full_name():<30} {appt_count:>20}")
        
        # 4. Total patients by illness type
        print(f"\n4. PATIENTS BY ILLNESS TYPE:")
        illness_counts = {}
        for patient in patients:
            illness = patient.get_illness_type()
            illness_counts[illness] = illness_counts.get(illness, 0) + 1
        
        print(f"   {'Illness Type':<30} {'Patient Count':>15} {'Percentage':>15}")
        print("   " + "-" * 85)
        
        for illness, count in sorted(illness_counts.items()):
            percentage = (count / total_patients * 100) if total_patients > 0 else 0
            print(f"   {illness:<30} {count:>15} {percentage:>14.1f}%")
        
        # 5. Overall Hospital Statistics/Ratios
        print(f"\n5. OVERALL HOSPITAL STATISTICS & RATIOS:")
        print("   " + "-" * 85)
        
        avg_patients_per_doctor = total_patients / total_doctors if total_doctors > 0 else 0
        print(f"   Total Active Patients: {total_patients}")
        print(f"   Total Doctors: {total_doctors}")
        print(f"   Average Patients per Doctor: {avg_patients_per_doctor:.2f}")
        
        # Doctor-to-patient ratio
        if total_patients > 0:
            ratio = total_doctors / total_patients
            print(f"   Doctor-to-Patient Ratio: 1:{total_patients/total_doctors:.2f}")
        else:
            print(f"   Doctor-to-Patient Ratio: N/A (no patients)")
        
        # Speciality distribution
        speciality_counts = {}
        for doctor in doctors:
            spec = doctor.get_speciality()
            speciality_counts[spec] = speciality_counts.get(spec, 0) + 1
        
        print(f"\n   Doctors by Speciality:")
        for spec, count in sorted(speciality_counts.items()):
            percentage = (count / total_doctors * 100) if total_doctors > 0 else 0
            print(f"     - {spec}: {count} ({percentage:.1f}%)")
        
        # Age distribution of patients
        if patients:
            ages = [p.get_age() for p in patients]
            if ages:
                avg_age = sum(ages) / len(ages)
                print(f"\n   Patient Demographics:")
                print(f"     - Average Age: {avg_age:.1f} years")
                print(f"     - Youngest Patient: {min(ages)} years")
                print(f"     - Oldest Patient: {max(ages)} years")
            else:
                print(f"\n   Patient Demographics: No age data available")
        else:
            print(f"\n   Patient Demographics: No patients in the system")
        
        print("\n" + "="*90 + "\n")
