import mysql.connector
import tkinter as tk
from tkinter import messagebox, simpledialog
from tkinter import ttk
from PIL import Image, ImageTk

# Function to connect to the MySQL database
def connect_to_database():
    try:
        mydb = mysql.connector.connect(
            host="127.0.0.1",
            user="root",
            password="project",
            database="voting",
            port=3306,
            connection_timeout=10,
            use_pure=True
        )
        return mydb
    except mysql.connector.Error as err:
        messagebox.showerror("Connection Error", f"❌ Error: {err}")
        return None

# Function to get voter details
def get_voter_details(cursor, voter_id):
    cursor.execute("SELECT * FROM students WHERE StudentCode = %s", (voter_id,))
    return cursor.fetchone()

# Function to get candidates
def get_candidates(cursor):
    cursor.execute("SELECT * FROM candidates")
    return cursor.fetchall()

# Function to update votes
def update_votes(cursor, candidate_name):
    cursor.execute("UPDATE candidates SET votes = votes + 1 WHERE name = %s", (candidate_name,))

# Function to mark voter as voted
def mark_voter_as_voted(cursor, voter_id):
    cursor.execute("UPDATE students SET Voted = 'Yes' WHERE StudentCode = %s", (voter_id,))

# Function to reset votes
def reset_votes(cursor):
    cursor.execute("UPDATE candidates SET votes = 0")
    cursor.execute("UPDATE students SET Voted = 'No'")

# Function to handle voter login
def voter_login():
    voter_id = simpledialog.askstring("Voter Login", "Enter your Student Code:")
    if voter_id:
        cursor = mydb.cursor()
        voter = get_voter_details(cursor, voter_id)
        if voter:
            student_name = voter[3]  # Correct column for Student Name
            password = simpledialog.askstring("Password", f"Welcome {student_name}, enter your password:", show='*')
            if password == voter[4]:  # Correct column for Password
                if voter[5] == 'Yes':
                    messagebox.showinfo("Info", "🟢 You have already voted.")
                else:
                    candidates = get_candidates(cursor)
                    candidate_names = [candidate[1] for candidate in candidates]
                    vote_choice = simpledialog.askinteger(
                        "Vote", 
                        f"Welcome {student_name}!\n\nChoose your candidate number:\n" + "\n".join(
                            [f"{i + 1}. {name}" for i, name in enumerate(candidate_names)]
                        )
                    )
                    if vote_choice and 1 <= vote_choice <= len(candidate_names):
                        candidate_name = candidate_names[vote_choice - 1]
                        update_votes(cursor, candidate_name)
                        mark_voter_as_voted(cursor, voter_id)
                        mydb.commit()
                        messagebox.showinfo("Success", "✅ Your vote has been recorded successfully!")
                    else:
                        messagebox.showerror("Error", "❌ Invalid choice! Please try again.")
            else:
                messagebox.showerror("Error", "❌ Incorrect Password. Access Denied.")
        else:
            messagebox.showerror("Error", "❌ Invalid Student Code. Please try again.")
        cursor.close()

# Function to handle admin login
def admin_login():
    admin_password = simpledialog.askstring("Admin Login", "Enter the admin password:", show='*')
    if admin_password == "TCETAdmin":
        admin_panel()
    else:
        messagebox.showerror("Error", "❌ Invalid Admin Password")

# Function for the admin panel
def admin_panel():
    while True:
        admin_choice = simpledialog.askstring(
            "Admin Menu", "Choose an option:\n1. View Votes\n2. Clear All Votes\n3. Declare Results and End Voting\n4. Logout")
        cursor = mydb.cursor()
        if admin_choice == "1":
            candidates = get_candidates(cursor)
            votes_info = "\n".join([f"{candidate[1]}: {candidate[2]} votes" for candidate in candidates])
            total_votes = sum(candidate[2] for candidate in candidates)
            messagebox.showinfo("Votes", f"📊 Voting Results:\n{votes_info}\n\n🗳️ Total votes cast: {total_votes}")

        elif admin_choice == "2":
            confirm = messagebox.askyesno("Confirm Reset", "⚠️ Are you sure you want to reset all votes?")
            if confirm:
                reset_votes(cursor)
                mydb.commit()
                messagebox.showinfo("Success", "✅ All votes have been reset successfully!")

        elif admin_choice == "3":
            candidates = get_candidates(cursor)
            votes_info = "\n".join([f"{candidate[1]}: {candidate[2]} votes" for candidate in candidates])
            total_votes = sum(candidate[2] for candidate in candidates)
            max_votes = max(candidate[2] for candidate in candidates)
            winners = [candidate[1] for candidate in candidates if candidate[2] == max_votes]

            if len(winners) > 1:
                messagebox.showinfo("Results", f"🏆 It's a tie! \nWinners: {', '.join(winners)} with {max_votes} votes each!\n🛑 Voting has ended.")
            else:
                messagebox.showinfo("Results", f"🏆 Winner: {winners[0]} with {max_votes} votes!\n🛑 Voting has ended.")
            break

        elif admin_choice == "4":
            break

        else:
            messagebox.showerror("Error", "❌ Invalid choice! Please try again.")
        cursor.close()

# Create the main application window
root = tk.Tk()
root.title("Voting System")
root.geometry("600x400")
root.configure(bg="#40c7aa")

# Load and set the header image
header_image = Image.open(r"C:\\Users\\Admin\\Desktop\\py\\tcetheader.jpg")
header_image = header_image.resize((600, 100), Image.LANCZOS)
header_photo = ImageTk.PhotoImage(header_image)
header_label = tk.Label(root, image=header_photo)
header_label.pack()

# Add a welcome message
welcome_label = tk.Label(root, text="🗳️ Welcome to Mini Voting System", bg="#40c7aa", font=("Arial", 16))
welcome_label.pack(pady=10)

# Create buttons with enhanced size and design
voter_button = ttk.Button(root, text="Voter Login", command=voter_login, style="TButton")
voter_button.pack(pady=20, ipadx=20, ipady=10)

admin_button = ttk.Button(root, text="Admin Login", command=admin_login, style="TButton")
admin_button.pack(pady=20, ipadx=20, ipady=10)

# Connect to the database
mydb = connect_to_database()

# Start the Tkinter event loop
root.mainloop()

# Close the database connection when the application exits
if mydb:
    mydb.close()
