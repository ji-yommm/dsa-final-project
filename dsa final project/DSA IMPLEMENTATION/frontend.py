import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from backend import LinkedList, Queue, Stack


class ClinicApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Small Clinic Management System")
        self.root.geometry("600x600")


        # Backend
        self.patients = LinkedList()
        self.consultation_queue = Queue()
        self.prescription_stack = Stack()


        # User Authentication
        self.logged_in_as_doctor = False


        # Create tabs
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(expand=1, fill="both")


        self.tab_register = tk.Frame(self.tabs)
        self.tab_queue = tk.Frame(self.tabs)
        self.tab_add_prescription = tk.Frame(self.tabs)
        self.tab_prescriptions = tk.Frame(self.tabs)
        self.tab_clinic_record = tk.Frame(self.tabs)


        self.tabs.add(self.tab_register, text="Register Patients")
        self.tabs.add(self.tab_queue, text="Consultation Queue")
        self.tabs.add(self.tab_add_prescription, text="Add Prescription")
        self.tabs.add(self.tab_prescriptions, text="Prescription History")
        self.tabs.add(self.tab_clinic_record, text="Overall Clinic Record")


        # Create tab contents
        self.create_register_tab()
        self.create_queue_tab()
        self.create_add_prescription_tab()
        self.update_patient_dropdown()
        self.create_prescriptions_tab()
        self.create_clinic_record_tab()


        self.root.mainloop()


    def create_register_tab(self):
        tk.Label(self.tab_register, text="Register a New Patient", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.tab_register, text="Student ID:").pack(pady=5)
        self.entry_id = tk.Entry(self.tab_register)
        self.entry_id.pack(pady=5)


        tk.Label(self.tab_register, text="Name:").pack(pady=5)
        self.entry_name = tk.Entry(self.tab_register)
        self.entry_name.pack(pady=5)


        tk.Label(self.tab_register, text="Age:").pack(pady=5)
        self.entry_age = tk.Entry(self.tab_register)
        self.entry_age.pack(pady=5)


        tk.Label(self.tab_register, text="Reason for Consultation:").pack(pady=5)
        self.entry_reason = tk.Entry(self.tab_register)
        self.entry_reason.pack(pady=5)


        self.btn_register = tk.Button(self.tab_register, text="Register Patient", command=self.register_patient)
        self.btn_register.pack(pady=10)


        self.patients_display = tk.Text(self.tab_register, height=10, state="disabled")
        self.patients_display.pack(pady=10)


        # Bind Enter key to submit registration
        self.root.bind('<Return>', self.register_patient_on_enter)


    def create_queue_tab(self):
        tk.Label(self.tab_queue, text="Manage Consultation Queue", font=("Arial", 16)).pack(pady=10)
        tk.Label(self.tab_queue, text="Student ID:").pack(pady=5)
        self.entry_queue_id = tk.Entry(self.tab_queue)
        self.entry_queue_id.pack(pady=5)


        self.btn_add_queue = tk.Button(self.tab_queue, text="Add to Queue", command=self.add_to_queue)
        self.btn_add_queue.pack(pady=10)


        self.queue_display = tk.Text(self.tab_queue, height=10, state="disabled")
        self.queue_display.pack(pady=10)


    def create_add_prescription_tab(self):
        tk.Label(self.tab_add_prescription, text="Add Prescription", font=("Arial", 16)).pack(pady=10)


        # Patient selection dropdown
        tk.Label(self.tab_add_prescription, text="Select Patient:").pack(pady=5)
        self.patient_dropdown = ttk.Combobox(self.tab_add_prescription, state="readonly", width=50)
        self.patient_dropdown.pack(pady=5)


        # Update the patient dropdown with available patients
        self.update_patient_dropdown()


        # Prescription input field
        tk.Label(self.tab_add_prescription, text="Prescription:").pack(pady=5)
        self.entry_prescription = tk.Entry(self.tab_add_prescription, width=50)
        self.entry_prescription.pack(pady=5)


        # Add prescription button
        self.btn_add_prescription = tk.Button(self.tab_add_prescription, text="Add Prescription", command=self.add_prescription)
        self.btn_add_prescription.pack(pady=10)


        self.btn_back = tk.Button(self.tab_add_prescription, text="Back", command=self.show_main_menu)
        self.btn_back.pack(pady=10)


    def create_prescriptions_tab(self):
        tk.Label(self.tab_prescriptions, text="Prescription History", font=("Arial", 16)).pack(pady=10)


        tk.Label(self.tab_prescriptions, text="Login as Doctor").pack(pady=5)
        tk.Label(self.tab_prescriptions, text="Username:").pack(pady=5)
        self.prescription_username = tk.Entry(self.tab_prescriptions)
        self.prescription_username.pack(pady=5)
        tk.Label(self.tab_prescriptions, text="Password:").pack(pady=5)
        self.prescription_password = tk.Entry(self.tab_prescriptions, show="*")
        self.prescription_password.pack(pady=5)


        self.prescription_login_button = tk.Button(self.tab_prescriptions, text="Login", command=self.login_as_doctor)
        self.prescription_login_button.pack(pady=10)


        self.prescription_display = tk.Text(self.tab_prescriptions, height=10, state="disabled")
        self.prescription_display.pack(pady=10)


    def create_clinic_record_tab(self):
        tk.Label(self.tab_clinic_record, text="Overall Clinic Record", font=("Arial", 16)).pack(pady=10)


        tk.Label(self.tab_clinic_record, text="Login as Doctor").pack(pady=5)
        tk.Label(self.tab_clinic_record, text="Username:").pack(pady=5)
        self.clinic_record_username = tk.Entry(self.tab_clinic_record)
        self.clinic_record_username.pack(pady=5)
        tk.Label(self.tab_clinic_record, text="Password:").pack(pady=5)
        self.clinic_record_password = tk.Entry(self.tab_clinic_record, show="*")
        self.clinic_record_password.pack(pady=5)


        self.clinic_record_login_button = tk.Button(self.tab_clinic_record, text="Login", command=self.login_as_doctor)
        self.clinic_record_login_button.pack(pady=10)


        self.clinic_record_display = tk.Text(self.tab_clinic_record, height=10, state="disabled")
        self.clinic_record_display.pack(pady=10)


    def register_patient(self):
        student_id = self.entry_id.get()
        name = self.entry_name.get()
        try:
            age = int(self.entry_age.get())
        except ValueError:
            messagebox.showerror("Invalid Input", "Age must be a number.")
            return
        reason = self.entry_reason.get()


        if self.patients.add_patient(student_id, name, age, reason):
            messagebox.showinfo("Success", f"Patient {name} registered successfully.")
            self.display_patients()
            self.update_patient_dropdown()
            self.entry_id.delete(0, tk.END)
            self.entry_name.delete(0, tk.END)
            self.entry_age.delete(0, tk.END)
            self.entry_reason.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Student ID already exists.")


    def add_to_queue(self):
        student_id = self.entry_queue_id.get()
        patient = self.patients.find_patient(student_id)
        if patient:
            self.consultation_queue.enqueue(patient)
            messagebox.showinfo("Success", f"Patient {patient.name} added to queue.")
            self.display_queue()
        else:
            messagebox.showerror("Error", "Patient not found.")


    def update_patient_dropdown(self):
        # Get all patients from the linked list
        all_patients = self.patients.get_all_patients()


        # Create a list of patient IDs and names for the dropdown
        patient_options = []
        if all_patients:
            for patient in all_patients:
                patient_options.append(f"{patient.student_id}: {(patient.name)}")
        else:
            patient_options = ["No patients registered"]


        self.patient_dropdown['values'] = patient_options


    def add_prescription(self):
        selected_student_id = self.patient_dropdown.get()
        prescription = self.entry_prescription.get()


        if not selected_student_id or selected_student_id == "No patients registered":
            messagebox.showerror("Error", "Please select a patient.")
            return


        if not prescription:
            messagebox.showerror("Error", "Please enter a prescription.")
            return


        # Find patient by name
        patient = self.patients.find_patient(selected_student_id)
        if patient:
            self.prescription_stack.push({"patient": patient, "prescription": prescription})
            messagebox.showinfo("Success", f"Prescription for {selected_student_id} added.")
            self.entry_prescription.delete(0, tk.END)
        else:
            messagebox.showerror("Error", "Patient not found.")


    def display_queue(self):
        self.queue_display.config(state="normal")
        self.queue_display.delete(1.0, tk.END)
        queue = self.consultation_queue.display_queue()
        if not queue:
            self.queue_display.insert(tk.END, "No patients in the queue.\n")
        else:
            for patient in queue:
                self.queue_display.insert(tk.END, patient + "\n")
        self.queue_display.config(state="disabled")


    def display_patients(self):
        self.patients_display.config(state="normal")
        self.patients_display.delete(1.0, tk.END)
        patients = self.patients.display_all_patients()
        if not patients:
            self.patients_display.insert(tk.END, "No patients registered.\n")
        else:
            for patient in patients:
                self.patients_display.insert(tk.END, patient + "\n")
        self.patients_display.config(state="disabled")


    def show_main_menu(self):
        if self.root:  # Check if the root window exists
            for widget in self.root.winfo_children():
                widget.destroy()
   
    def run(self):
        # This starts the Tkinter main loop and handles window events
        self.show_main_menu()  # Call your methods
        self.root.mainloop()  # Start Tkinter's event loop


        # Create a new Notebook without overwriting the original one
        self.tabs = ttk.Notebook(self.root)
        self.tabs.pack(fill='both', expand=True)


        # Add tabs and their contents here
        self.create_register_tab()
        self.create_queue_tab()
        self.create_add_prescription_tab()
        self.create_prescriptions_tab()
        self.create_clinic_record_tab()


    def login_as_doctor(self):
        username = self.prescription_username.get()
        password = self.prescription_password.get()


        # Add your login verification logic here (dummy example below)
        if username == "doctor" and password == "password":
            messagebox.showinfo("Success", "Logged in as Doctor.")
            self.logged_in_as_doctor = True
            # Update UI to show doctor-specific content
        else:
            messagebox.showerror("Error", "Invalid username or password.")


    def register_patient_on_enter(self, event):
        self.register_patient()


if __name__ == "_main_":
    root = tk.Tk()
    app = ClinicApp(root)
    app.show_main_menu()
    root.mainloop()
