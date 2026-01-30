# Hospital Management System

## Technical Documentation

### Version 1.0

**Language:** Python 3.6+  
**Architecture:** Object-Oriented Programming (OOP)  
**Storage:** In-Memory (Runtime)  
**Interface:** Command-Line Interface (CLI)

---

## Table of Contents

1. [System Overview](#system-overview)
2. [Architecture](#architecture)
3. [Class Documentation](#class-documentation)
4. [Installation & Setup](#installation--setup)
5. [Usage](#usage)
6. [API Reference](#api-reference)
7. [System Requirements](#system-requirements)

---

## System Overview

The Hospital Management System is an object-oriented software solution designed to manage hospital operations including doctor registry, patient records, appointment assignments, and comprehensive statistical reporting. The system implements a three-tier architecture with clear separation of concerns between data models (Doctor, Patient) and business logic (Admin).

### Core Capabilities

- Doctor lifecycle management (CRUD operations)
- Patient record management and tracking
- Doctor-patient assignment and relocation
- Discharge workflow management
- Statistical analysis and reporting
- Administrative controls and authentication

---

## Architecture

### Design Pattern

**Pattern:** Model-Controller Architecture  
**Paradigm:** Object-Oriented Programming

### Component Hierarchy

```
Main.py (Entry Point)
    │
    ├── Admin.py (Controller/Business Logic)
    │       ├── Authentication Module
    │       ├── Doctor Management Module
    │       ├── Patient Management Module
    │       └── Reporting Module
    │
    ├── Doctor.py (Data Model)
    │       └── Doctor Entity
    │
    └── Patient.py (Data Model)
            └── Patient Entity
```

### Class Diagram (Simplified)

```
┌─────────────────┐
│     Admin       │
├─────────────────┤
│ - username      │
│ - password      │
│ - name          │
│ - address       │
├─────────────────┤
│ + login()       │
│ + manage_*()    │
└─────────────────┘
         │
         │ manages
         │
         ├───────────────────┐
         │                   │
┌────────▼────────┐   ┌─────▼─────────┐
│     Doctor      │   │    Patient    │
├─────────────────┤   ├───────────────┤
│ - id            │   │ - id          │
│ - first_name    │   │ - first_name  │
│ - surname       │   │ - surname     │
│ - speciality    │   │ - age         │
│ - patients[]    │   │ - mobile      │
├─────────────────┤   │ - symptoms[]  │
│ + add_patient() │   │ - doctor      │
│ + full_name()   │   │ - illness     │
└─────────────────┘   ├───────────────┤
                      │ + link()      │
                      └───────────────┘
```

---

## Class Documentation

### 1. Admin Class

**File:** `Admin.py`  
**Type:** Controller/Business Logic  
**Responsibility:** Manages all hospital operations and user interactions

#### Attributes

| Attribute    | Type | Access  | Description             |
| ------------ | ---- | ------- | ----------------------- |
| `__username` | str  | Private | Administrator username  |
| `__password` | str  | Private | Administrator password  |
| `__name`     | str  | Private | Administrator full name |
| `__address`  | str  | Private | Administrator address   |

#### Methods

##### Authentication

- `login() -> bool`: Authenticates administrator credentials

##### Doctor Management

- `doctor_management(doctors: list) -> None`: Main doctor CRUD interface
- `get_doctor_details() -> tuple`: Collects doctor information from user input
- `find_index(index: int, doctors: list) -> bool`: Validates doctor index

##### Patient Management

- `view_patient(patients: list) -> None`: Displays all active patients
- `assign_doctor_to_patient(patients: list, doctors: list) -> None`: Links patient to doctor
- `discharge(patients: list, discharge_patients: list) -> None`: Moves patient to discharge list
- `view_discharge(discharged_patients: list) -> None`: Displays discharged patients
- `relocate_patient(patients: list, doctors: list) -> None`: Transfers patient between doctors

##### Reporting

- `print_all_doctors(doctors: list) -> None`: Detailed doctor registry output
- `print_all_patients(patients: list) -> None`: Detailed patient registry output
- `generate_management_report(doctors: list, patients: list) -> None`: Statistical analysis

##### Utilities

- `view(a_list: list) -> None`: Generic list display formatter
- `update_details() -> None`: Updates administrator credentials
- `group_patients_by_surname(patients: list) -> dict`: Groups patients by family name

---

### 2. Doctor Class

**File:** `Doctor.py`  
**Type:** Data Model/Entity  
**Responsibility:** Represents doctor entity with associated data and behaviors

#### Attributes

| Attribute        | Type | Access  | Description              |
| ---------------- | ---- | ------- | ------------------------ |
| `__id`           | int  | Private | Unique doctor identifier |
| `__first_name`   | str  | Private | Doctor's first name      |
| `__surname`      | str  | Private | Doctor's surname         |
| `__speciality`   | str  | Private | Medical speciality       |
| `__patients`     | list | Private | Assigned patient objects |
| `__appointments` | list | Private | Appointment records      |

#### Methods

##### Accessors

- `get_id() -> int`: Returns doctor ID
- `get_first_name() -> str`: Returns first name
- `get_surname() -> str`: Returns surname
- `get_speciality() -> str`: Returns speciality
- `full_name() -> str`: Returns formatted full name

##### Mutators

- `set_first_name(name: str) -> None`: Updates first name
- `set_surname(surname: str) -> None`: Updates surname
- `set_speciality(speciality: str) -> None`: Updates speciality

##### Patient Management

- `add_patient(patient: Patient) -> None`: Adds patient to doctor's list
- `remove_patient(patient: Patient) -> bool`: Removes patient from doctor's list
- `get_patients() -> list`: Returns all assigned patients
- `get_patient_count() -> int`: Returns number of assigned patients

##### Appointment Tracking

- `add_appointment(date: str) -> None`: Records new appointment
- `get_appointments() -> list`: Returns appointment list
- `get_appointment_count() -> int`: Returns total appointments

##### Data Conversion

- `to_dict() -> dict`: Serializes doctor object to dictionary
- `from_dict(data: dict) -> Doctor`: (Static) Creates doctor from dictionary

##### String Representation

- `__str__() -> str`: Returns formatted string representation

---

### 3. Patient Class

**File:** `Patient.py`  
**Type:** Data Model/Entity  
**Responsibility:** Represents patient entity with medical and contact information

#### Attributes

| Attribute        | Type | Access  | Description               |
| ---------------- | ---- | ------- | ------------------------- |
| `__id`           | int  | Private | Unique patient identifier |
| `__first_name`   | str  | Private | Patient's first name      |
| `__surname`      | str  | Private | Patient's surname         |
| `__age`          | int  | Private | Patient's age             |
| `__mobile`       | str  | Private | Contact number            |
| `__postcode`     | str  | Private | Residential postcode      |
| `__symptoms`     | list | Private | List of symptoms          |
| `__doctor`       | str  | Private | Assigned doctor name      |
| `__illness_type` | str  | Private | Illness category          |

#### Methods

##### Accessors

- `get_id() -> int`: Returns patient ID
- `get_first_name() -> str`: Returns first name
- `get_surname() -> str`: Returns surname
- `get_age() -> int`: Returns age
- `get_mobile() -> str`: Returns mobile number
- `get_postcode() -> str`: Returns postcode
- `get_symptoms() -> list`: Returns symptoms list
- `get_doctor() -> str`: Returns assigned doctor
- `get_illness_type() -> str`: Returns illness category
- `full_name() -> str`: Returns formatted full name

##### Mutators

- `set_id(patient_id: int) -> None`: Updates patient ID
- `set_illness_type(illness_type: str) -> None`: Updates illness category
- `link(doctor: str) -> None`: Assigns patient to doctor

##### Display

- `print_symptoms() -> None`: Outputs all symptoms to console

##### Data Conversion

- `to_dict() -> dict`: Serializes patient object to dictionary
- `from_dict(data: dict) -> Patient`: (Static) Creates patient from dictionary

##### String Representation

- `__str__() -> str`: Returns formatted string representation

---

## Installation & Setup

### Prerequisites

- Python 3.6 or higher
- No external dependencies required (uses Python standard library only)

### Installation Steps

```bash
# Navigate to project directory
cd "/path/to/3 Partial Implementation of a Hospital Management System"

# Verify Python installation
python3 --version

# Run the application
python3 Main.py
```

### Configuration

**Default Administrator Credentials:**

- Username: `admin`
- Password: `123`

**Sample Data:** System initializes with 3 doctors and 3 patients for testing purposes.

---

## Usage

### Starting the Application

```bash
python3 Main.py
```

### Authentication

1. Enter username when prompted
2. Enter password when prompted
3. Upon successful authentication, main menu is displayed

### Main Menu Navigation

```
1 - Register/view/update/delete doctor
2 - Manage patients (view/assign/discharge/relocate)
3 - View discharged patients
4 - Management reports & hospital statistics
5 - Print all doctors/patients
6 - Update admin details
7 - Quit
```

### Workflow Examples

#### Registering a Doctor

```
Main Menu → 1 → 1
Enter doctor details:
  - First name
  - Surname
  - Speciality
```

#### Assigning Patient to Doctor

```
Main Menu → 2 → 2
Select patient ID
Review symptoms
Select doctor ID
```

#### Generating Reports

```
Main Menu → 4
View comprehensive statistics including:
  - Doctor count
  - Patient distribution
  - Doctor-patient ratios
  - Demographics
```

---

## API Reference

### Admin Module

#### `Admin.__init__(username: str, password: str, name: str, address: str = '')`

**Description:** Initializes administrator instance  
**Parameters:**

- `username` (str): Administrator username
- `password` (str): Administrator password
- `name` (str): Administrator full name
- `address` (str, optional): Administrator address

**Returns:** None

---

#### `Admin.login() -> bool`

**Description:** Authenticates administrator credentials via console input  
**Parameters:** None  
**Returns:** `True` if credentials valid, `False` otherwise  
**Side Effects:** Prompts user for username and password

---

#### `Admin.doctor_management(doctors: list) -> None`

**Description:** Provides interactive interface for doctor CRUD operations  
**Parameters:**

- `doctors` (list): List of Doctor objects

**Returns:** None  
**Operations:**

1. Register new doctor
2. View all doctors
3. Update doctor details
4. Delete doctor

---

#### `Admin.assign_doctor_to_patient(patients: list, doctors: list) -> None`

**Description:** Links patient to doctor based on symptoms and speciality  
**Parameters:**

- `patients` (list): List of Patient objects
- `doctors` (list): List of Doctor objects

**Returns:** None  
**Side Effects:**

- Updates patient's assigned doctor
- Adds patient to doctor's patient list

---

#### `Admin.generate_management_report(doctors: list, patients: list) -> None`

**Description:** Generates comprehensive hospital statistics report  
**Parameters:**

- `doctors` (list): List of Doctor objects
- `patients` (list): List of Patient objects

**Returns:** None  
**Output:**

- Total doctor count
- Patients per doctor
- Appointment statistics
- Illness distribution
- Doctor-patient ratios
- Demographics analysis

---

### Doctor Module

#### `Doctor.__init__(id: int, first_name: str, surname: str, speciality: str)`

**Description:** Initializes doctor instance  
**Parameters:**

- `id` (int): Unique identifier
- `first_name` (str): Doctor's first name
- `surname` (str): Doctor's surname
- `speciality` (str): Medical speciality

**Returns:** None

---

#### `Doctor.add_patient(patient: Patient) -> None`

**Description:** Adds patient to doctor's assigned patient list  
**Parameters:**

- `patient` (Patient): Patient object to assign

**Returns:** None  
**Side Effects:** Appends patient to `__patients` list

---

#### `Doctor.get_patient_count() -> int`

**Description:** Returns number of assigned patients  
**Parameters:** None  
**Returns:** Integer count of patients

---

### Patient Module

#### `Patient.__init__(first_name: str, surname: str, age: int, mobile: str, symptoms: list, postcode: str, patient_id: int = None, illness_type: str = 'General')`

**Description:** Initializes patient instance  
**Parameters:**

- `first_name` (str): Patient's first name
- `surname` (str): Patient's surname
- `age` (int): Patient's age
- `mobile` (str): Contact number
- `symptoms` (list|str): List of symptoms or single symptom
- `postcode` (str): Residential postcode
- `patient_id` (int, optional): Unique identifier
- `illness_type` (str, optional): Illness category

**Returns:** None

---

#### `Patient.link(doctor: str) -> None`

**Description:** Assigns patient to specified doctor  
**Parameters:**

- `doctor` (str): Doctor's full name

**Returns:** None  
**Side Effects:** Updates `__doctor` attribute

---

## System Requirements

### Runtime Requirements

- **Operating System:** Linux, macOS, Windows
- **Python Version:** 3.6 or higher
- **Memory:** Minimum 50MB RAM
- **Storage:** Negligible (in-memory only)

### Development Requirements

- **IDE:** Spyder (recommended), PyCharm, VS Code, or any Python IDE
- **Testing:** Manual console testing (test plan included in `test_plan.md`)

---

## Data Persistence

**Storage Model:** In-Memory  
**Persistence:** None (runtime only)

**Note:** All data exists in program memory during execution. Upon termination, all data is lost. This design is intentional for educational purposes and eliminates file I/O complexity.

---

## Error Handling

The system implements comprehensive error handling:

- **Input Validation:** Type checking for integer inputs (IDs, menu selections)
- **Boundary Checks:** Index validation for list operations
- **Exception Handling:** Try-catch blocks for critical operations
- **User Feedback:** Clear error messages for invalid operations

---

## Known Issues

### Issue #1: Doctor Deletion Validation

**Severity:** Medium  
**Description:** System allows deletion of doctors with assigned patients, creating orphaned patient references  
**Impact:** Data inconsistency  
**Workaround:** Manually relocate all patients before deleting doctor  
**Status:** Documented in test case TC-011

---

## Testing

**Test Coverage:** 11 test cases  
**Pass Rate:** 90.9% (10 PASS, 1 FAIL)  
**Documentation:** See `test_plan.md`

**Test Categories:**

- Authentication (2 tests)
- Doctor Management (4 tests)
- Patient Management (4 tests)
- Reporting (1 test)

---

## Version History

### Version 1.0 (Current)

- Initial release
- Complete CRUD for doctors and patients
- Management reporting system
- Patient relocation feature
- Discharge workflow
- Statistical analysis

---

## License

Educational Project - No License

---

## Contact & Support

**Project Type:** Academic Assignment  
**Course:** 1st Semester Programming  
**Documentation:** See `walkthrough.md` for detailed implementation notes

---

## Appendix

### File Structure

```
Project Root/
│
├── Main.py              # Application entry point
├── Admin.py             # Admin controller class (508 lines)
├── Doctor.py            # Doctor entity class (103 lines)
├── Patient.py           # Patient entity class (121 lines)
├── README.md            # This file
├── test_plan.md         # Test case documentation
└── __pycache__/         # Python bytecode cache
```

### Naming Conventions

- **Classes:** PascalCase (e.g., `Admin`, `Doctor`, `Patient`)
- **Methods:** snake_case (e.g., `get_patient_count()`)
- **Private Attributes:** `__attribute` (double underscore prefix)
- **Parameters:** snake_case (e.g., `patient_id`)

### Code Metrics

- **Total Lines:** ~875 lines
- **Classes:** 3
- **Methods:** 44
- **Code-to-Comment Ratio:** Well documented with docstrings

---

**End of Documentation**
