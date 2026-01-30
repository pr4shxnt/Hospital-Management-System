class Records():

    def __init__(self, doctors, appointments, patients):
        self.__doctors = doctors
        self.__appointments = appointments
        self.__patients = patients

    def get_doctors_to_patients(self):
        return f'{len(self.__doctors)} : {len(self.__patients)}'

    def get_patient_doctor_ratio(self):
        if not self.__doctors:
            return "N/A (No Doctors)"
        ratio = len(self.__patients) / len(self.__doctors)
        return f"{ratio:.2f}"

    def get_appointments_per_doc(self):
        if not self.__doctors:
            return "N/A"
        return f'{len(self.__appointments) / len(self.__doctors):.2f}'

    def get_patients_due_illness(self):
        illness_dict = {}
        for patient in self.__patients:
            illness = patient.get_illness_type()
            if illness not in illness_dict:
                illness_dict[illness] = 0
            illness_dict[illness] += 1
        return illness_dict

    def get_patients_sorted_by_illness(self):
        # Sorting patients by their illness type
        return sorted(self.__patients, key=lambda p: p.get_illness_type())