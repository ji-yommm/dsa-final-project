import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

class Patient:
    """Represents a patient."""
    def __init__(self, name, student_id, age, gender, reason_for_consultation="General Checkup"):
        self.name = name
        self.student_id = student_id
        self.age = age
        self.gender = gender
        self.reason_for_consultation = reason_for_consultation

class ConsultationApp:
    """Main application for managing the consultation queue."""
    def __init__(self, root):
        self.root = root
        self.root.title("PUP-STC Clinic")
        self.root.geometry("1024x768")
        self.patients = []
        self.prescriptions = {}  # Store prescriptions by patient
        self.removed_patients = []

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
        register_window.geometry("400x400")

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

        tk.Label(register_window, text="Reason for Consultation:", font=("Arial", 12)).pack(pady=5)
        reason_entry = tk.Entry(register_window, font=("Arial", 12))
        reason_entry.pack()

        def save_patient():
            name = name_entry.get()
            student_id = student_id_entry.get()
            age = age_entry.get()
            gender = gender_entry.get()
            reason = reason_entry.get()

            if name and student_id and age and gender and reason:
                try:
                    age = int(age)  # Validate age as an integer
                    self.patients.append(Patient(name, student_id, age, gender, reason))
                    messagebox.showinfo("Success", f"Patient {name} registered successfully!")
                    register_window.destroy()
                    self.display_consultation_queue()
                except ValueError:
                    messagebox.showerror("Error", "Invalid age. Please enter a valid number.")
            else:
                messagebox.showwarning("Error", "All fields are required!")

        tk.Button(register_window, text="Register", bg="#822659", fg="white", font=("Arial", 12), command=save_patient).pack(pady=20)

    def show_patient_details(self, patient, next_patient_name):
        """Show the detailed view of a patient's information and prescription form."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        header_font = ("Arial Rounded MT Bold", 24)
        subheader_font = ("Arial Rounded MT Bold", 20)
        text_font = ("Arial Rounded MT Bold", 16)
        button_font = ("Arial Rounded MT Bold", 14)
        gradient_bg_color = "#800000"
        text_color = "#FFFFFF"

        # Title
        title_frame = tk.Frame(self.main_frame, bg=gradient_bg_color)
        title_frame.pack(fill="x", pady=10)

        tk.Label(
            title_frame,
            text="Patient Information",
            font=header_font,
            bg=gradient_bg_color,
            fg=text_color,
        ).pack(side="left", padx=20)

        details_container = tk.Frame(self.main_frame, bg="#FFFFFF")
        details_container.pack(expand=True, fill="both", padx=20, pady=20)

        details_container.grid_rowconfigure(0, weight=1)
        details_container.grid_rowconfigure(1, weight=1)
        details_container.grid_columnconfigure(0, weight=1)
        details_container.grid_columnconfigure(1, weight=1)

        # Patient Info
        patient_info_frame = tk.Frame(details_container, bg=gradient_bg_color, padx=20, pady=20)
        patient_info_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

        tk.Label(
            patient_info_frame, text="Hello, this is", font=text_font, bg=gradient_bg_color, fg=text_color
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            patient_info_frame,
            text=patient.name,
            font=subheader_font,
            bg=gradient_bg_color,
            fg=text_color,
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            patient_info_frame,
            text="Reason for consultation:",
            font=text_font,
            bg=gradient_bg_color,
            fg=text_color,
        ).pack(anchor="w", pady=(0, 5))

        tk.Label(
            patient_info_frame,
            text=patient.reason_for_consultation,
            font=subheader_font,
            bg=gradient_bg_color,
            fg=text_color,
        ).pack(anchor="w")

        student_info_frame = tk.Frame(details_container, bg=gradient_bg_color, padx=20, pady=20)
        student_info_frame.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        tk.Label(student_info_frame, text="Student ID:", font=text_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w")
        tk.Label(student_info_frame, text=patient.student_id, font=subheader_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w", pady=(0, 10))

        tk.Label(student_info_frame, text="Age:", font=text_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w")
        tk.Label(student_info_frame, text=patient.age, font=subheader_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w", pady=(0, 10))

        tk.Label(student_info_frame, text="Gender:", font=text_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w")
        tk.Label(student_info_frame, text=patient.gender, font=subheader_font, bg=gradient_bg_color, fg=text_color).pack(anchor="w")

        prescription_frame = tk.Frame(details_container, bg=gradient_bg_color, padx=20, pady=20)
        prescription_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)

        tk.Label(
            prescription_frame, text="Prescription:", font=text_font, bg=gradient_bg_color, fg=text_color
        ).pack(anchor="w", pady=(0, 10))

        prescription_entry = tk.Text(prescription_frame, font=("Arial", 12), width=40, height=8, bg="#FFFFFF", fg="#000000")
        prescription_entry.pack(fill="x")

        next_patient_frame = tk.Frame(details_container, bg=gradient_bg_color, padx=20, pady=20)
        next_patient_frame.grid(row=1, column=1, sticky="nsew", padx=10, pady=10)

        tk.Label(
            next_patient_frame, text="Next Patient", font=text_font, bg=gradient_bg_color, fg=text_color
        ).pack(anchor="w", pady=(0, 10))

        tk.Label(
            next_patient_frame,
            text=next_patient_name,
            font=subheader_font,
            bg=gradient_bg_color,
            fg=text_color,
        ).pack(anchor="w")

        save_btn = tk.Button(
            self.main_frame,
            text="Save Prescription",
            font=button_font,
            bg="#800000",
            fg="#FFFFFF",
            command=lambda: self.save_prescription(prescription_entry.get("1.0", "end-1c"), patient),
        )
        save_btn.pack(pady=20)

        back_btn = tk.Button(
            self.main_frame,
            text="<",
            font=button_font,
            bg="#822659",
            fg="#F2F2F2",
            command=self.display_consultation_queue,
        )
        back_btn.place(x=30, y=54)

    def display_consultation_queue(self):
        """Displays the consultation queue in the main area."""
        for widget in self.main_frame.winfo_children():
            widget.destroy()

        if not self.patients:
            tk.Label(self.main_frame, text="No patients in the queue.", font=("Arial", 14), bg="#ffffff").pack(pady=20)
            return

        # Create a grid of patient cards
        for i, patient in enumerate(self.patients):
            frame = tk.Frame(self.main_frame, bg="#d97706", bd=2, relief="ridge", width=500, height=350)
            frame.grid(row=i // 5, column=i % 5, padx=10, pady=10)


            tk.Label(frame, text=patient.name, font=("Arial", 12, "bold"), bg="#d97706", fg="white").pack(pady=5)
            tk.Label(frame, text=f"Student ID: {patient.student_id}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Age: {patient.age}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Gender: {patient.gender}", bg="#d97706", fg="white").pack()

            next_patient_name = self.patients[i + 1].name if i + 1 < len(self.patients) else "No more patients"
            tk.Button(
                frame, text="+ Add Prescription", font=("Arial", 10), bg="#822659", fg="white",
                command=lambda patient=patient, next_patient_name=next_patient_name: self.show_patient_details(patient, next_patient_name)
            ).pack(pady=10)

    def save_prescription(self, prescription_text, patient):
        """Save the entered prescription text and remove the patient from the queue."""
        if prescription_text.strip():
            if patient in self.patients:  # Check to prevent crashes
                # Save prescription and patient data
                self.prescriptions[patient.student_id] = prescription_text
                self.removed_patients.append(patient)  # Keep patient details for history
                self.patients.remove(patient)
                messagebox.showinfo("Success", f"Prescription for {patient.name} saved successfully!")
                self.display_consultation_queue()
            else:
                messagebox.showwarning("Error", f"Patient {patient.name} is not in the queue!")
        else:
            messagebox.showwarning("Warning", "Prescription cannot be empty!")

    def show_prescription_history_details(self, prescription_text, patient):
        
        """Save the entered prescription text and remove the patient from the queue."""
        if not prescription_text.strip():
            messagebox.showwarning("Warning", "Prescription cannot be empty!")
            return  # Prevent empty prescription from being saved

        if patient in self.patients:
        # Save prescription and patient data
            self.prescriptions[patient.student_id] = prescription_text.strip()
            self.removed_patients.append(patient)  # Keep patient details for history
            self.patients.remove(patient)  # Remove patient from the queue
            messagebox.showinfo("Success", f"Prescription for {patient.name} saved successfully!")
            self.display_consultation_queue()
        else:
        # If the patient is not in the queue, check if they have a prescription
            if patient.student_id in self.prescriptions:
            # Create a new window to display the prescription history
                prescription_window = tk.Toplevel(self.root)
                prescription_window.title(f"Prescription History for {patient.name}")
        
                # Set window size
                window_width = 490
                window_height = 450
                screen_width = prescription_window.winfo_screenwidth()
                screen_height = prescription_window.winfo_screenheight()
                position_top = int((screen_height - window_height) / 2)
                position_left = int((screen_width - window_width) / 2)
                prescription_window.geometry(f"{window_width}x{window_height}+{position_left}+{position_top}")

                # Create a frame for better organization
                frame = tk.Frame(prescription_window, padx=15, pady=15)
                frame.place (x=15, y=200)
                frame.pack(expand=True)

                # Load the image to display above the login label
                image_path = "/Users/Jerome Mercado/Downloads/login image.png"  # Update with your image path
                try:
                    img = Image.open(image_path)  # Open image
                    img = img.resize((91, 87), Image.LANCZOS)  # Resize image (use LANCZOS for better quality)
                    photo = ImageTk.PhotoImage(img)  # Convert image for tkinter

                    # Create an image label and pack it above the login form
                    img_label = tk.Label(frame, image=photo, bg="#f2f2f2")
                    img_label.image = photo  # Keep a reference to avoid garbage collection
                    img_label.pack(pady=(10, 5))  # Add some padding for spacing
                    img_label.place(x=218, y=30)
                except Exception as e:
                    print(f"Error loading image: {e}")  # Print the error message for debugging
                    tk.Label(frame, text="[Image Error]", font=("Helvetica", 10), fg="red", bg="#f2f2f2").pack(pady=(10, 5))


                # Create a label to display the prescription
                prescription_text = self.prescriptions[patient.student_id]
                label = tk.Label(frame, text=f"{patient.name}", font=("Hevelitica", 14, "bold"))
                frame.place(y=70)

                label.pack(pady=(0, 10))  # Add some space below the label

                # Create a text widget to display the prescription text
                text_widget = tk.Text(frame, wrap=tk.WORD, height=8, width=50, font=("Havelitica", 12))
                text_widget.insert(tk.END, prescription_text)
                text_widget.config(state=tk.DISABLED)  # Make it read-only
                text_widget.pack(pady=(0, 10))  # Add some space below the text widget

            else:
                # If no prescription history exists
                error_window = tk.Toplevel(self.root)
                error_window.title("Error")
        
        # Set window size
        error_window.geometry("300x100")
        
        error_label = tk.Label(error_window, text=f"Patient {patient.name} is not in the queue and has no prescription history.", padx=20, pady=20)
        error_label.pack()

        # Add a button to close the error window
        close_button = tk.Button(error_window, text="Close", command=error_window.destroy)
        close_button.pack(pady=10)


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

        if not self.removed_patients:
            tk.Label(
                self.main_frame, 
                text="No prescription history available.", 
                font=("Arial", 14), 
                bg="#ffffff"
            ).pack(pady=20)
            return

        # Display removed patients with their prescriptions
        for i, patient in enumerate(self.removed_patients):
            frame = tk.Frame(self.main_frame, bg="#d97706", bd=2, relief="ridge", width=800, height=450)
            frame.grid(row=i // 2, column=i % 2, padx=10, pady=10)

            tk.Label(frame, text=patient.name, font=("Helvetica", 13, "bold"), bg="#d97706", fg="white").pack(pady=5)
            tk.Label(frame, text=f"Student ID: {patient.student_id}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Age: {patient.age}", bg="#d97706", fg="white").pack()
            tk.Label(frame, text=f"Gender: {patient.gender}", bg="#d97706", fg="white").pack()
            
            # Show prescription
            prescription_text = self.prescriptions.get(patient.student_id, "No prescription recorded.")
            tk.Button(
                frame, text="Prescription History", font=("Arial", 10), bg="#822659", fg="white",
                command=lambda patient=patient: self.show_prescription_history_details(prescription_text, patient)
            ).pack(pady=10)

# Run the application
if __name__ == "__main__":
    root = tk.Tk()
    app = ConsultationApp(root)
    root.mainloop()