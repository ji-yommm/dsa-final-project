import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk  # Import Pillow for image resizing

# Function to handle login
def login():
    username = username_entry.get()
    password = password_entry.get()
    if username == "doctor" and password == "password":  # Replace with real authentication
        messagebox.showinfo("Login Successful", "Welcome, Doctor!")
        login_window.destroy()  # Close the login window
    else:
        messagebox.showerror("Login Failed", "Invalid Username or Password")

# Function to open login window
def open_login_window():
    global login_window, username_entry, password_entry
    login_window = tk.Toplevel(root)
    login_window.title("Doctor Login")
    
    # Set the size of the new window
    window_width = 530
    window_height = 330
    login_window.geometry(f"{window_width}x{window_height}")
    
    # Center the window
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    position_top = int((screen_height - window_height) / 2)
    position_left = int((screen_width - window_width) / 2)
    login_window.geometry(f"{window_width}x{window_height}+{position_left}+{position_top}")
    
    # Background gradient-like styling
    bg_frame = tk.Frame(login_window, bg="#f2f2f2")
    bg_frame.pack(fill="both", expand=True)
    
    # Add the PUP logo image (Update the path to your logo image)
    image_path = "/Users/Jerome Mercado/Downloads/login image.png" 
    try:
        image = Image.open(image_path)
        resized_image = image.resize((91, 87))  # Resize logo
        photo = ImageTk.PhotoImage(resized_image)
        logo_label = tk.Label(bg_frame, image=photo, bg="#f2f2f2")
        logo_label.image = photo  # Keep a reference
        logo_label.place(x=220, y=30)
    except Exception as e:
        print(f"Error loading image: {e}")

    # Title text
    title_label = tk.Label(bg_frame, text="Login as Doctor", font=("Helvetica", 14, "bold"), bg="#f2f2f2", fg="maroon")
    title_label.place(x=195, y=125)

    # Username label and entry
    username_label = tk.Label(bg_frame, text="Username:", font=("Helvetica", 11, "bold"), bg="#f2f2f2", fg="dimgray")
    username_label.place(x=80, y=187)
    username_entry = tk.Entry(bg_frame, width=25, font=("Helvetica", 15, "bold"))
    username_entry.place(x=170, y=185)

    # Password label and entry
    password_label = tk.Label(bg_frame, text="Password:", font=("Helvetica", 11, "bold"), bg="#f2f2f2", fg="dimgray")
    password_label.place(x=80, y=232)
    password_entry = tk.Entry(bg_frame, show="*", width=25, font=("Helvetica", 15, "bold"))
    password_entry.place(x=170, y=230)

    # Login button
    login_button = tk.Button(bg_frame, text="Login", command=login, font=("Helvetica", 13, "bold"), bg="white", fg="#b22222", padx=50)
    login_button.place(x=187, y=277)

# Main window
root = tk.Tk()
root.title("PUP-STC Clinic")
root.geometry("1920x1080")

# Add a button to open the Prescription History section
tk.Button(root, text="Prescription History", command=open_login_window, font=("Helvetica", 14), bg="#b22222", fg="white").pack(pady=20)

root.mainloop()
