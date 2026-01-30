import json
import os

class Doctor:
    """A class that deals with the Doctor operations"""

    def __init__(self, id, first_name, surname, speciality):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            speciality (string): Doctor`s speciality
        """
        self.__id = id
        self.__first_name = first_name
        self.__surname = surname
        self.__speciality = speciality
        self.__patients = []
        self.__appointments = []

    
    def full_name(self) :
        #ToDo1
        return self.__first_name + ' ' + self.__surname

    def get_first_name(self) :
        #ToDo2
        return self.__first_name

    def set_first_name(self, new_first_name):
        #ToDo3
        self.__first_name = new_first_name

    def get_surname(self) :
        #ToDo4
        return self.__surname

    def set_surname(self, new_surname):
        #ToDo5
        self.__surname = new_surname

    def get_speciality(self) :
        #ToDo6
        return self.__speciality

    def set_speciality(self, new_speciality):
        #ToDo7
        self.__speciality = new_speciality

    def add_patient(self, patient):
        self.__patients.append(patient)


    def __str__(self) :
        return f'{self.full_name():^30}|{self.__speciality:^15}'
    
    def get_id(self):
        """Return doctor ID"""
        return self.__id
    
    def get_patients(self):
        """Return list of assigned patients"""
        return self.__patients
    
    def get_patient_count(self):
        """Return number of patients assigned"""
        return len(self.__patients)
    
    def remove_patient(self, patient):
        """Remove patient from doctor's list"""
        if patient in self.__patients:
            self.__patients.remove(patient)
            return True
        return False
    
    def add_appointment(self, date):
        """Add appointment record"""
        self.__appointments.append(date)
    
    def get_appointments(self):
        """Return appointments list"""
        return self.__appointments
    
    def get_appointment_count(self):
        """Return total number of appointments"""
        return len(self.__appointments)
    
    def to_dict(self):
        """Convert doctor to dictionary for file storage"""
        return {
            'id': self.__id,
            'first_name': self.__first_name,
            'surname': self.__surname,
            'speciality': self.__speciality
        }
    
    @staticmethod
    def from_dict(data):
        """Create doctor from dictionary"""
        return Doctor(
            data['id'],
            data['first_name'],
            data['surname'],
            data['speciality']
        )

    @staticmethod
    def load_doctors():
        if not os.path.exists('doctors.txt'):
            return []
        try:
            with open('doctors.txt', 'r') as f:
                data = json.load(f)
                return [Doctor.from_dict(d) for d in data]
        except Exception:
            return []

    @staticmethod
    def save_doctors(doctors):
        with open('doctors.txt', 'w') as f:
            json.dump([d.to_dict() for d in doctors], f, indent=4)
