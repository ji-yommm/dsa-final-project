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
    # Set the size of the new window
    window_width = 550
    window_height = 400
    login_window.geometry(f"{window_width}x{window_height}")
    
    # Get the screen width and height
    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()

    # Calculate the x and y position to center the window
    position_top = int((screen_height - window_height) / 2)
    position_left = int((screen_width - window_width) / 2)
    
    # Set the new window's position to the center of the screen
    login_window.geometry(f"{window_width}x{window_height}+{position_left}+{position_top}")

    # Resize the image using Pillow
    image_path = "/Users/Jerome Mercado/Downloads/2.png"  # Update with the correct path
    image = Image.open(image_path)
    resized_image = image.resize((900, 900))  # Resize to 100x100 pixels
    photo = ImageTk.PhotoImage(resized_image)

    # Add the resized image to the window
    image_label = tk.Label(login_window, image=photo)
    image_label.image = photo  # Keep a reference to the image
    image_label.pack(pady=2)

    # Username label and entry
    tk.Label(login_window, text="Username:").pack(pady=5)
    username_entry = tk.Entry(login_window, width=30)
    username_entry.pack(pady=2)

    # Password label and entry
    tk.Label(login_window, text="Password:").pack(pady=5)
    password_entry = tk.Entry(login_window, show="*", width=30)
    password_entry.pack(pady=2)

    # Login button
    tk.Button(login_window, text="Login", command=login).pack(pady=5)

# Main window
root = tk.Tk()
root.title("PUP-STC Clinic")
root.geometry("1920x1080")

# Add a button to open the Prescription History section
tk.Button(root, text="Prescription History", command=open_login_window).pack(pady=20)

root.mainloop()
