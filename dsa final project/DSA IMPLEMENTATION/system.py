import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # Import Pillow for image resizing

class Patient:
    """Represents a patient."""
    def __init__(self, name, student_id, age, gender, reason_for_consultation="General Checkup"):
        self.name = name
        self.student_id = student_id
        self.age = age
        self.gender = gender
        self.reason_for_consultation = reason_for_consultation
        self.prescriptions = []  # List to store prescriptions

class ConsultationApp:
    """Main application for managing the consultation queue."""
    def __init__(self, root):
        self.root = root
        self.root.title("Consultation Queue")
        self.root.geometry("1000x600")
        self.patients = []
        self.current_patient = None  # To keep track of the patient being treated

        # Sidebar
        self.sidebar = tk.Frame(self.root, bg="#822659", width=200, height=600)
        self.sidebar.pack(side="left", fill="y")

        self.create_sidebar_buttons()

        # Main content area
        self.main_frame = tk.Frame(self.root, bg="#ffffff")
        self.main_frame.pack(side="right", expand=True, fill="both")

        self.display_welcome_message()

    def create_sidebar_buttons(self):
        """Creates the sidebar buttons."""
        tk.Button(
            self.sidebar, text="Home", bg="#822659", fg="white", font=("Arial", 12),
            command=self.display_welcome_message
        ).pack(fill="x", pady=5)

        tk.Button(
            self.sidebar, text="Consultation Queue", bg="#822659", fg="white", font=("Arial", 12),
            command=self.display_consultation_queue
        ).pack(fill="x", pady=5)

        tk.Button(
            self.sidebar, text="Prescription History", bg="#822659", fg="white", font=("Arial", 12),
            command=self.prompt_login_for_prescription_history
        ).pack(fill="x", pady=5)

        tk.Button(
            self.sidebar, text="Exit", bg="#822659", fg="white", font=("Arial", 12),
            command=self.root.quit
        ).pack(fill="x", pady=5)

    def display_welcome_message(self):
        """Displays a welcome message in the main area."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()
        welcome_label = tk.Label(
            self.main_frame, text="Welcome to the Consultation Queue System", font=("Arial", 16), bg="#ffffff"
        )
        welcome_label.pack(pady=20)

        register_button = tk.Button(
            self.main_frame, text="Register New Patient", font=("Arial", 14), bg="#822659", fg="white",
            command=self.register_patient
        )
        register_button.pack(pady=10)

    def register_patient(self):
        """Registers a new patient."""
        register_window = tk.Toplevel(self.root)
        register_window.title("Register Patient")
        register_window.geometry("400x300")

        tk.Label(register_window, text="Name:", font=("Arial", 12)).pack(pady=5)
        name_entry = tk.Entry(register_window, font=("Arial", 12))
        name_entry.pack()

        tk.Label(register_window, text="Student ID:", font=("Arial", 12)).pack(pady=5)
        student_id_entry = tk.Entry(register_window, font=("Arial", 12))
        student_id_entry.pack()

        tk.Label(register_window, text="Age:", font=("Arial", 12)).pack(pady=5)
        age_entry = tk.Entry(register_window, font=("Arial", 12))
        age_entry.pack()

        tk.Label(register_window, text="Gender (Male/Female):", font=("Arial", 12)).pack(pady=5)
        gender_entry = tk.Entry(register_window, font=("Arial", 12))
        gender_entry.pack()

        def save_patient():
            name = name_entry.get()
            student_id = student_id_entry.get()
            age = age_entry.get()
            gender = gender_entry.get()

            if name and student_id and age and gender:
                self.patients.append(Patient(name, student_id, age, gender))
                messagebox.showinfo("Success", f"Patient {name} registered successfully!")
                register_window.destroy()
                self.display_consultation_queue()
            else:
                messagebox.showwarning("Error", "All fields are required!")

        tk.Button(register_window, text="Register", bg="#822659", fg="white", font=("Arial", 12), command=save_patient).pack(pady=20)

    def display_consultation_queue(self):
        """Displays the consultation queue in the main area."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if not self.patients:
            tk.Label(self.main_frame, text="No patients in the queue.", font=("Arial", 14), bg="#ffffff").pack(pady=20)
            return

        # Create a grid of patient cards
        for i, patient in enumerate(self.patients):
            frame = tk.Frame(self.main_frame, bg="#d97706", bd=2, relief="ridge", width=200, height=150)
            frame.grid(row=i // 5, column=i % 5, padx=10, pady=10)

            tk.Label(frame, text=patient.name, font=("Arial", 12, "bold"), bg="#d97706", fg="white").pack(pady=5)
            tk.Label(frame, text=f"Student ID: {patient.student_id}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Age: {patient.age}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Gender: {patient.gender}", bg="#d97706", fg="white").pack()

            # Pass patient information to the detailed view
            tk.Button(
                frame, text="+ Add Prescription", font=("Arial", 10), bg="#822659", fg="white",
                command=lambda patient=patient: self.show_patient_details(patient)
            ).pack(pady=10)

    def prompt_login_for_prescription_history(self):
        """Prompts the doctor to log in before accessing prescription history."""
        self.login_window = tk.Toplevel(self.root)
        self.login_window.title("Doctor Login")
        window_width = 560
        window_height = 410
        self.login_window.geometry(f"{window_width}x{window_height}")

        # Center the window
        screen_width = self.login_window.winfo_screenwidth()
        screen_height = self.login_window.winfo_screenheight()
        position_top = int((screen_height - window_height) / 2)
        position_left = int((screen_width - window_width) / 2)
        self.login_window.geometry(f"{window_width}x{window_height}+{position_left}+{position_top}")

        # Background frame
        bg_frame = tk.Frame(self.login_window, bg="#f2f2f2")
        bg_frame.pack(fill="both", expand=True)

        # Load the image to display above the login label
        image_path = "/Users/Jerome Mercado/Downloads/login image.png"  # Update with your image path
        try:
            img = Image.open(image_path)  # Open image
            img = img.resize((91, 87), Image.LANCZOS)  # Resize image (use LANCZOS for better quality)
            photo = ImageTk.PhotoImage(img)  # Convert image for tkinter

            # Create an image label and pack it above the login form
            img_label = tk.Label(bg_frame, image=photo, bg="#f2f2f2")
            img_label.image = photo  # Keep a reference to avoid garbage collection
            img_label.pack(pady=(10, 5))  # Add some padding for spacing
        except Exception as e:
            print(f"Error loading image: {e}")  # Print the error message for debugging
            tk.Label(bg_frame, text="[Image Error]", font=("Helvetica", 10), fg="red", bg="#f2f2f2").pack(pady=(10, 5))

        # Title text
        title_label = tk.Label(bg_frame, text="Login as Doctor", font=("Helvetica", 14, "bold"), bg="#f2f2f2", fg="maroon")
        title_label.pack(pady=(5, 10))

        # Username label and entry
        username_label = tk.Label(bg_frame, text="Username:", font=("Helvetica", 11, "bold"), bg="#f2f2f2", fg="dimgray")
        username_label.pack(pady=(5, 0))
        username_entry = tk.Entry(bg_frame, width=25, font=("Helvetica", 14, "bold"))
        username_entry.pack(pady=5)

        # Password label and entry
        password_label = tk.Label(bg_frame, text="Password:", font=("Helvetica", 11, "bold"), bg="#f2f2f2", fg="dimgray")
        password_label.pack(pady=(5, 0))
        password_entry = tk.Entry(bg_frame, show="*", width=25, font=("Helvetica", 14, "bold"))
        password_entry.pack(pady=5)

        # Login button
        login_button = tk.Button(bg_frame, text="Login", command=lambda: self.login(username_entry.get(), password_entry.get()), font=("Helvetica", 13, "bold"), bg="maroon", fg="white", padx=50)
        login_button.pack(pady=20)

    def login(self, username, password):
            """Handles the login process for the doctor."""
            if username == "doctor" and password == "password":  # Replace with real authentication
                messagebox.showinfo("Login Successful", "Welcome, Doctor!")
                self.login_window.destroy()  # Close the login window
                self.display_prescription_history()
                # Here you can add code to open the main UI after login
            else:
                messagebox.showerror("Login Failed", "Invalid Username or Password")

    def display_prescription_history(self):
        """Displays the prescription history in the main area."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if not self.patients:
            tk.Label(self.main_frame, text="No patients in the queue.", font=("Arial", 14), bg="#ffffff").pack(pady=20)
            return

            # Create a grid of patient cards with their prescriptions
        for i, patient in enumerate(self.patients):
            frame = tk.Frame(self.main_frame, bg="#d97706", bd=2, relief="ridge", width=800, height=450)
            frame.grid(row=i // 5, column=i % 5, padx=10, pady=10)

            tk.Label(frame, text=patient.name, font=("Helvetica", 13, "bold"), bg="#d97706", fg="white").pack(pady=5)
            tk.Label(frame, text=f"Student ID: {patient.student_id}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Age: {patient.age}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Gender: {patient.gender}", bg="#d97706", fg="white").pack()

            tk.Button(
                frame, text="Prescription History", font=("Arial", 10), bg="#822659", fg="white",
                command=lambda patient=patient: self.show_prescription_history_details(patient)
            ).pack(pady=10)

    def show_patient_details(self, patient):
        """Displays a floating window with patient details and prescription history."""
        # Create a new Toplevel window
        details_window = tk.Toplevel(self.root)
        details_window.title("Patient Prescription History")
        window_width = 400
        window_height = 300
        details_window.geometry(f"{window_width}x{window_height}")

        # Center the window
        screen_width = details_window.winfo_screenwidth()
        screen_height = details_window.winfo_screenheight()
        position_top = int((screen_height - window_height) / 2)
        position_left = int((screen_width - window_width) / 2)
        details_window.geometry(f"{window_width}x{window_height}+{position_left}+{position_top}")

        # Add a title label
        tk.Label(details_window, text="Prescription History", font=("Helvetica", 14, "bold")).pack(pady=10)

        # Patient details
        tk.Label(details_window, text=f"Patient Name: {patient['name']}", font=("Helvetica", 12)).pack(pady=5)
        tk.Label(details_window, text=f"Age: {patient['age']}", font=("Helvetica", 12)).pack(pady=5)
        tk.Label(details_window, text=f"Gender: {patient['gender']}", font=("Helvetica", 12)).pack(pady=5)

        # Prescription history
        history_frame = tk.Frame(details_window)
        history_frame.pack(pady=10, fill="both", expand=True)

        tk.Label(history_frame, text="Prescription History:", font=("Helvetica", 12, "bold")).pack(anchor="w", padx=10)

    def show_patient_details(self, patient):
        """Show the detailed view of a patient's information and prescription form."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        self.current_patient = patient  # Set the current patient

        # Larger view of the specific patient's card with the four sections
        main_frame = tk.Frame(self.main_frame, bg="#d97706", padx=10, pady=10)
        main_frame.pack(expand=True)

        # Section 1 - Patient info (name and reason for consultation)
        patient_info_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        patient_info_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nw")

        tk.Label(patient_info_frame, text="Hello, this is: ", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
        tk.Label(patient_info_frame, text=patient.name, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=1, column=0, sticky="w")
        
        # Display "Reason for Consultation" with the label in regular font
        tk.Label(patient_info_frame, text="Reason for Consultation:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=2, column=0, sticky="w")
        tk.Label(patient_info_frame, text=patient.reason_for_consultation, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=3, column=0, sticky="w")

        # Section 2 - Student info (ID, Age, Gender)
        student_info_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        student_info_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nw")

        tk.Label(student_info_frame, text="Student ID:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.student_id, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=1, column=0, sticky="w")

        tk.Label(student_info_frame, text="Age:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=2, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.age, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=3, column=0, sticky="w")

        tk.Label(student_info_frame, text="Gender:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=4, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.gender, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=5, column=0, sticky="w")

        # Section 3 - Prescription section
        prescription_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        prescription_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nw")

        tk.Label(prescription_frame, text="Prescription:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
        prescription_entry = tk.Text(prescription_frame, font=("Arial", 12), width=40, height=5)
        prescription_entry.grid(row=1, column=0, pady=10)

        # Button to save prescription
        save_btn = tk.Button(main_frame, text="Save Prescription", font=("Arial", 12), bg="#822659", fg="white",
                             command=lambda: self.save_prescription(prescription_entry))
        save_btn.grid(row=2, column=0, columnspan=2, pady=10)

    def show_prescription_history_details(self, patient):
        """Show the detailed view of a patient's information and prescription form."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        self.current_patient = patient  # Set the current patient

        # Larger view of the specific patient's card with the four sections
        main_frame = tk.Frame(self.main_frame, bg="#d97706", padx=10, pady=10)
        main_frame.pack(expand=True)

        # Section 1 - Patient info (name and reason for consultation)
        patient_info_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        patient_info_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nw")

        tk.Label(patient_info_frame, text="Hello, this is: ", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
        tk.Label(patient_info_frame, text=patient.name, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=1, column=0, sticky="w")
        
        # Display "Reason for Consultation" with the label in regular font
        tk.Label(patient_info_frame, text="Reason for Consultation:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=2, column=0, sticky="w")
        tk.Label(patient_info_frame, text=patient.reason_for_consultation, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=3, column=0, sticky="w")

        # Section 2 - Student info (ID, Age, Gender)
        student_info_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        student_info_frame.grid(row=0, column=1, padx=10, pady=10, sticky="nw")

        tk.Label(student_info_frame, text="Student ID:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.student_id, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=1, column=0, sticky="w")

        tk.Label(student_info_frame, text="Age:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=2, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.age, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=3, column=0, sticky="w")

        tk.Label(student_info_frame, text="Gender:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=4, column=0, sticky="w")
        tk.Label(student_info_frame, text=patient.gender, font=("Arial", 12, "bold"), bg="#d97706", fg="white").grid(row=5, column=0, sticky="w")

        # Section 3 - Prescription section
        prescription_frame = tk.Frame(main_frame, bg="#d97706", padx=10, pady=10)
        prescription_frame.grid(row=1, column=0, padx=10, pady=10, sticky="nw")

        tk.Label(prescription_frame, text="Prescription:", font=("Arial", 12), bg="#d97706", fg="white").grid(row=0, column=0, sticky="w")
            
        if patient.prescriptions:
            tk.Label(prescription_frame, text="Prescriptions:", bg="#d97706", fg="white").pack(pady=5)
            for prescription in patient.prescriptions:
                tk.Label(prescription_frame, text=f"- {prescription}", bg="#d97706", fg="white").pack()
        else:
            tk.Label(prescription_frame, text="No prescriptions.", bg="#d97706", fg="white").pack()

    def save_prescription(self, prescription_entry):
        """Saves the prescription for the current patient."""
        prescription = prescription_entry.get("1.0", tk.END).strip()

        if prescription:
            self.current_patient.prescriptions.append(prescription)  # Save prescription to the current patient
            messagebox.showinfo("Success", f"Prescription added:\n{prescription}")
            prescription_entry.delete("1.0", tk.END)  # Clear the entry after saving
        else:
            messagebox.showerror("Error", "Prescription cannot be empty.")

# Main application execution
if __name__ == "__main__":
    root = tk.Tk()
    app = ConsultationApp(root)
    root.mainloop()