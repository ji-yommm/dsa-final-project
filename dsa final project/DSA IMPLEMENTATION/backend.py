from datetime import datetime


class Patient:
    def __init__(self, student_id, name, age, reason, date):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.reason = reason
        self.date = date


    def __str__(self):
        return f"ID: {self.student_id}, Name: {self.name}, Age: {self.age}, Reason: {self.reason}, Date: {self.date}"


class Prescription:
    def __init__(self, patient_id, medication, dosage, instructions):
        self.patient_id = patient_id
        self.medication = medication
        self.dosage = dosage
        self.instructions = instructions


    def __str__(self):
        return f"Patient ID: {self.patient_id}, Medication: {self.medication}, Dosage: {self.dosage}, Instructions: {self.instructions}"


class LinkedList:
    def __init__(self):
        self.head = None


    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None


    def add_patient(self, student_id, name, age, reason):
        # Data validation
        if not isinstance(name, str) or not name.strip():
            return False, "Invalid name."
        if not isinstance(age, int) or age <= 0:
            return False, "Invalid age."
        if not isinstance(reason, str) or not reason.strip():
            return False, "Invalid reason."


        date = datetime.now().strftime("%Y-%m-%d")
        new_patient = self.Node(Patient(student_id, name, age, reason, date))
       
        if not self.head:
            self.head = new_patient
            return True, "Patient added successfully."


        current = self.head
        while current.next:
            if current.data.student_id == student_id:
                return False, "Patient with this ID already exists."
            current = current.next


        if current.data.student_id == student_id:
            return False, "Patient with this ID already exists."


        current.next = new_patient
        return True, "Patient added successfully."


    def find_patient(self, student_id):
        current = self.head
        while current:
            if current.data.student_id == student_id:
                return current.data
            current = current.next
        return None, "Patient not found."
       
    # def find_patient_by_name(self, name):
    #     current = self.head
    #     while current:
    #         if current.data.name == name:
    #             return current.data
    #         current = current.next
    #     return None
   
    def get_all_patients(self):
        patients = []
        current = self.head
        while current:
            patients.append(current.data)  # Append the Patient object itself
            current = current.next
        return patients


    def update_patient(self, student_id, new_name=None, new_age=None, new_reason=None):
        current = self.head
        while current:
            if current.data.student_id == student_id:
                if new_name:
                    current.data.name = new_name
                if new_age:
                    current.data.age = new_age
                if new_reason:
                    current.data.reason = new_reason
                return True, "Patient updated successfully."
            current = current.next
        return False, "Patient not found."


    def remove_patient(self, student_id):
        current = self.head
        previous = None
        while current:
            if current.data.student_id == student_id:
                if previous:
                    previous.next = current.next
                else:
                    self.head = current.next
                return True, "Patient removed successfully."
            previous = current
            current = current.next
        return False, "Patient not found."


    def display_all_patients(self):
        records = []
        current = self.head
        while current:
            records.append(str(current.data))  # Assuming 'current.data' is a Patient object
            current = current.next
        return records


class Queue:
    def __init__(self):
        self.queue = []


    def enqueue(self, patient, priority=1):
        if not isinstance(patient, Patient):
            return False, "Invalid patient."
        # Add priority level to the patient
        self.queue.append((patient, priority))
        # Sort patients by priority (lower number = higher priority)
        self.queue.sort(key=lambda x: x[1])
        return True, "Patient added to queue."


    def dequeue(self):
        if self.queue:
            patient, priority = self.queue.pop(0)
            return patient
        return None, "No patients in the queue."


    def display_queue(self):
        return [str(patient) for patient, _ in self.queue]


class Stack:
    def __init__(self):
        self.stack = []


    def push(self, prescription):
        if not isinstance(prescription, Prescription):
            return False, "Invalid prescription."
        self.stack.append(prescription)
        return True, "Prescription added successfully."


    def pop(self):
        if self.stack:
            return self.stack.pop()
        return None, "No prescriptions available."


    def display_stack(self):
        return [str(prescription) for prescription in self.stack]
   
patient_list = LinkedList()


# Display all patients
all_patients = patient_list.display_all_patients()
for patient in all_patients:
    print(patient)