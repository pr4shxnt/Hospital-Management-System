import json
import os

class Patient:
    """Patient class"""

    def __init__(self, first_name, surname, age, mobile, symptoms, postcode, patient_id=None, illness_type='General'):
        """
        Args:
            first_name (string): First name
            surname (string): Surname
            age (int): Age
            mobile (string): the mobile number
            symptoms (list<string>): symptoms
            postcode (string): postcode
            patient_id (int, optional): Unique patient ID
            illness_type (string, optional): Category of illness
        """

        self.__id = patient_id
        self.__first_name = first_name
        self.__surname = surname
        self.__age = age
        self.__mobile = mobile
        self.__postcode = postcode
        self.__symptoms = symptoms if isinstance(symptoms, list) else [symptoms]
        self.__doctor = 'None'
        self.__illness_type = illness_type
       

    
    def full_name(self) :
        """full name is first_name and surname"""
        #ToDo2
        return self.__first_name + ' ' + self.__surname


    def get_doctor(self) :
        #ToDo3
        return self.__doctor

    def link(self, doctor):
        """Args: doctor(string): the doctor full name"""
        self.__doctor = doctor

    def print_symptoms(self):
        """prints all the symptoms"""
        #ToDo4
        for symptom in self.__symptoms:
            print(symptom)

    def __str__(self):
        return f'{self.full_name():^30}|{self.__doctor:^30}|{self.__age:^5}|{self.__mobile:^15}|{self.__postcode:^10}'
    
    def get_id(self):
        """Return patient ID"""
        return self.__id
    
    def set_id(self, patient_id):
        """Set patient ID"""
        self.__id = patient_id
    
    def get_surname(self):
        """Return patient surname"""
        return self.__surname
    
    def get_first_name(self):
        """Return patient first name"""
        return self.__first_name
    
    def set_first_name(self, first_name):
        self.__first_name = first_name

    def set_surname(self, surname):
        self.__surname = surname

    def set_age(self, age):
        self.__age = age

    def set_mobile(self, mobile):
        self.__mobile = mobile

    def set_postcode(self, postcode):
        self.__postcode = postcode
    
    def get_age(self):
        """Return patient age"""
        return self.__age
    
    def get_mobile(self):
        """Return patient mobile number"""
        return self.__mobile
    
    def get_postcode(self):
        """Return patient postcode"""
        return self.__postcode
    
    def get_symptoms(self):
        """Return patient symptoms list"""
        return self.__symptoms
    
    def get_illness_type(self):
        """Return illness category"""
        return self.__illness_type
    
    def set_illness_type(self, illness_type):
        """Set illness category"""
        self.__illness_type = illness_type
    
    def to_dict(self):
        """Convert patient to dictionary for file storage"""
        return {
            'id': self.__id,
            'first_name': self.__first_name,
            'surname': self.__surname,
            'age': self.__age,
            'mobile': self.__mobile,
            'postcode': self.__postcode,
            'symptoms': self.__symptoms,
            'doctor': self.__doctor,
            'illness_type': self.__illness_type
        }
    
    @staticmethod
    def from_dict(data):
        """Create patient from dictionary"""
        patient = Patient(
            data['first_name'],
            data['surname'],
            data['age'],
            data['mobile'],
            data['symptoms'],
            data['postcode'],
            data.get('id'),
            data.get('illness_type', 'General')
        )
        patient.link(data.get('doctor', 'None'))
        return patient

    @staticmethod
    def load_patients(filename='patients.txt'):
        if not os.path.exists(filename):
            return []
        try:
            with open(filename, 'r') as f:
                data = json.load(f)
                return [Patient.from_dict(p) for p in data]
        except Exception:
            return []

    @staticmethod
    def save_patients(patients, filename='patients.txt'):
        with open(filename, 'w') as f:
            json.dump([p.to_dict() for p in patients], f, indent=4)
