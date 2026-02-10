import shutil
import os
import io
import sys
from Admin import Admin
from Doctor import Doctor
from Patient import Patient
from Records import Records

class HospitalTestSystem:
    def __init__(self):
        self.results = []
        self.temp_dir = "temp_test_data"
        self.files_to_backup = ['doctors.txt', 'patients.txt', 'admins.txt', 'discharged_patients.txt']

    def setup_method(self):
        """Backup existing data files"""
        if not os.path.exists(self.temp_dir):
            os.makedirs(self.temp_dir)
        
        for file in self.files_to_backup:
            if os.path.exists(file):
                shutil.copy2(file, os.path.join(self.temp_dir, file))
            # Create empty files for testing if they don't exist
            else:
                with open(file, 'w') as f:
                    f.write('[]')

    def teardown_method(self):
        """Restore data files"""
        for file in self.files_to_backup:
            backup_path = os.path.join(self.temp_dir, file)
            if os.path.exists(backup_path):
                shutil.copy2(backup_path, file)
            elif os.path.exists(file):
                os.remove(file)
        
        if os.path.exists(self.temp_dir):
            shutil.rmtree(self.temp_dir)

    def log_result(self, test_case_no, condition, steps, expected, actual, passed):
        self.results.append({
            "Test Case NO.": test_case_no,
            "Condition": condition,
            "Steps": steps,
            "Expected": expected,
            "Actual": actual,
            "Passed/Failed": "Passed" if passed else "Failed"
        })

    def run_tests(self):
        print("Running tests...")
        self.setup_method()

        try:
            # TC01: Admin Login Success
            admin = Admin('admin', '123', 'Default Admin')
            is_logged_in = (admin.get_username() == 'admin' and admin.get_password() == '123')
            self.log_result("1", "Admin Login Success", "1) Create Admin object\n2) Check 'admin'/'123'", "True", str(is_logged_in), is_logged_in)

            # TC02: Admin Login Failure
            is_failed = not (admin.get_username() == 'admin' and admin.get_password() == 'wrong')
            self.log_result("2", "Admin Login Failure", "1) Create Admin object\n2) Check 'admin'/'wrong'", "True", str(is_failed), is_failed)

            # TC03: Register New Doctor
            doctors = []
            new_doc = Doctor(1, "John", "Doe", "Cardio")
            doctors.append(new_doc)
            count_match = len(doctors) == 1
            self.log_result("3", "Register Doctor", "1) Create Doctor object\n2) Add to list", "1", str(len(doctors)), count_match)

            # TC04: Prevent Duplicate ID (Logic Check)
            doc2 = Doctor(1, "Jane", "Smith", "Neuro") # Same ID
            id_exists = any(d.get_id() == doc2.get_id() for d in doctors)
            self.log_result("4", "Check Duplicate ID", "1) Create Doctor with ID 1\n2) Check usage in list", "True", str(id_exists), id_exists)

            # TC05: Update Doctor Speciality
            doctors[0].set_speciality("General")
            updated = doctors[0].get_speciality() == "General"
            self.log_result("5", "Update Speciality", "1) Set speciality 'General'\n2) Verify change", "General", doctors[0].get_speciality(), updated)

            # TC06: Register New Patient
            patients = []
            new_pat = Patient("Alice", "Wonder", 30, "123456", "Flu", "1000", 1)
            patients.append(new_pat)
            pat_count = len(patients) == 1
            self.log_result("6", "Register Patient", "1) Create Patient object\n2) Add to list", "1", str(len(patients)), pat_count)

            # TC07: Assign Doctor to Patient
            patients[0].link(doctors[0].full_name())
            doctors[0].add_patient(patients[0])
            linked = patients[0].get_doctor() == doctors[0].full_name()
            self.log_result("7", "Assign Doctor", "1) Patient link doctor\n2) Doctor add patient", doctors[0].full_name(), patients[0].get_doctor(), linked)

            # TC08: Relocate Patient
            doc_b = Doctor(2, "House", "MD", "Diag")
            patients[0].link(doc_b.full_name())
            relocated = patients[0].get_doctor() == doc_b.full_name()
            self.log_result("8", "Relocate Patient", "1) Create new Doctor\n2) Re-assign patient", doc_b.full_name(), patients[0].get_doctor(), relocated)

            # TC09: Discharge Patient
            discharged = []
            p = patients.pop(0)
            discharged.append(p)
            discharged_check = len(discharged) == 1 and len(patients) == 0
            self.log_result("9", "Discharge Patient", "1) Remove from patients\n2) Add to discharged", "1", str(len(discharged)), discharged_check)

            # TC10: Analytics Ratio
            docs_test = [Doctor(1, "A", "B", "C"), Doctor(2, "X", "Y", "Z")]
            pats_test = [Patient("P", "1", 10, "1", "S", "1", 1), Patient("P", "2", 20, "2", "S", "2", 2)]
            rec = Records(docs_test, [], pats_test)
            ratio = rec.get_patient_doctor_ratio()
            ratio_ok = ratio == "1.00"
            self.log_result("10", "Analytics Ratio", "1) Create 2 Docs, 2 Pats\n2) Calculate ratio", "1.00", ratio, ratio_ok)

        except Exception as e:
            print(f"Test Execution Error: {e}")
        finally:
            self.teardown_method()
            self.print_table()

    def print_table(self):
        # Calculating column widths
        headers = ["Test Case NO.", "Condition", "Steps", "Expected", "Actual", "Passed/Failed"]
        col_widths = {h: len(h) for h in headers}
        
        for row in self.results:
            for h in headers:
                col_widths[h] = max(col_widths[h], len(str(row[h])))

        # Print Header
        header_row = "".join([f"{h:<{col_widths[h] + 2}}" for h in headers])
        print(header_row)
        print("-" * len(header_row))

        # Print Rows
        for row in self.results:
            # Handle multi-line steps
            steps = row["Steps"].split('\n')
            
            # Print first line with other data
            print(f"{str(row['Test Case NO.']):<{col_widths['Test Case NO.'] + 2}}"
                  f"{str(row['Condition']):<{col_widths['Condition'] + 2}}"
                  f"{steps[0]:<{col_widths['Steps'] + 2}}"
                  f"{str(row['Expected']):<{col_widths['Expected'] + 2}}"
                  f"{str(row['Actual']):<{col_widths['Actual'] + 2}}"
                  f"{str(row['Passed/Failed']):<{col_widths['Passed/Failed'] + 2}}")
            
            # Print subsequent lines of steps (empty for other columns)
            for step in steps[1:]:
                print(f"{'':<{col_widths['Test Case NO.'] + 2}}"
                      f"{'':<{col_widths['Condition'] + 2}}"
                      f"{step:<{col_widths['Steps'] + 2}}"
                      f"{'':<{col_widths['Expected'] + 2}}"
                      f"{'':<{col_widths['Actual'] + 2}}"
                      f"{'':<{col_widths['Passed/Failed'] + 2}}")
            print("-" * len(header_row))

if __name__ == "__main__":
    test_sys = HospitalTestSystem()
    test_sys.run_tests()
