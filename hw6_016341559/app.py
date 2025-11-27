import tkinter as tk
from tkinter import ttk, messagebox
from database import Student, get_session


class StudentManagerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Record Manager")
        self.root.geometry("600x500")

        # setup the gui
        self.setup_gui()

        # load students when app starts
        self.view_students()

    def setup_gui(self):
        # main frame for inputs
        input_frame = tk.Frame(self.root, padx=20, pady=20)
        input_frame.pack(fill=tk.X)

        # name field
        tk.Label(input_frame, text="Name:", font=("Arial", 10)).grid(
            row=0, column=0, sticky=tk.W, pady=5)
        self.name_entry = tk.Entry(input_frame, width=30, font=("Arial", 10))
        self.name_entry.grid(row=0, column=1, pady=5, padx=10)

        # major field
        tk.Label(input_frame, text="Major:", font=("Arial", 10)).grid(
            row=1, column=0, sticky=tk.W, pady=5)
        self.major_entry = tk.Entry(input_frame, width=30, font=("Arial", 10))
        self.major_entry.grid(row=1, column=1, pady=5, padx=10)

        # button frame
        button_frame = tk.Frame(self.root, padx=20, pady=10)
        button_frame.pack(fill=tk.X)

        # add student button
        add_btn = tk.Button(button_frame, text="Add Student",
                           command=self.add_student, bg="#4CAF50", fg="white",
                           font=("Arial", 10), padx=15, pady=5)
        add_btn.pack(side=tk.LEFT, padx=5)

        # view students button
        view_btn = tk.Button(button_frame, text="View Students",
                            command=self.view_students, bg="#2196F3", fg="white",
                            font=("Arial", 10), padx=15, pady=5)
        view_btn.pack(side=tk.LEFT, padx=5)

        # delete button
        delete_btn = tk.Button(button_frame, text="Delete Selected",
                              command=self.delete_student, bg="#f44336", fg="white",
                              font=("Arial", 10), padx=15, pady=5)
        delete_btn.pack(side=tk.LEFT, padx=5)

        # treeview for displaying students
        tree_frame = tk.Frame(self.root, padx=20, pady=10)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        # scrollbar for the treeview
        scrollbar = ttk.Scrollbar(tree_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # create treeview with columns
        self.tree = ttk.Treeview(tree_frame, columns=(
            "ID", "Name", "Major"), show="headings", yscrollcommand=scrollbar.set)
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.tree.yview)

        # configure column headers
        self.tree.heading("ID", text="ID")
        self.tree.heading("Name", text="Name")
        self.tree.heading("Major", text="Major")

        # set column widths
        self.tree.column("ID", width=80, anchor=tk.CENTER)
        self.tree.column("Name", width=200, anchor=tk.W)
        self.tree.column("Major", width=200, anchor=tk.W)

    def add_student(self):
        # get input values
        name = self.name_entry.get().strip()
        major = self.major_entry.get().strip()

        # validate inputs
        if not name or not major:
            messagebox.showerror(
                "Error", "Please fill in both Name and Major fields.")
            return

        try:
            # create new session and add student
            session = get_session()
            new_student = Student(name=name, major=major)
            session.add(new_student)
            session.commit()
            session.close()

            # clear input fields
            self.name_entry.delete(0, tk.END)
            self.major_entry.delete(0, tk.END)

            # refresh the view
            self.view_students()

            messagebox.showinfo("Success", "Student added successfully!")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add student: {str(e)}")

    def view_students(self):
        # clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)

        try:
            # get all students from database
            session = get_session()
            students = session.query(Student).all()
            session.close()

            # populate treeview
            for student in students:
                self.tree.insert("", tk.END, values=(
                    student.id, student.name, student.major))
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load students: {str(e)}")

    def delete_student(self):
        # get selected item
        selected_item = self.tree.selection()

        if not selected_item:
            messagebox.showwarning(
                "Warning", "Please select a student to delete.")
            return

        # get the id from selected row
        item_values = self.tree.item(selected_item[0])['values']
        student_id = item_values[0]

        # confirm deletion
        confirm = messagebox.askyesno(
            "Confirm", f"Are you sure you want to delete student ID {student_id}?")
        if not confirm:
            return

        try:
            # delete from database
            session = get_session()
            student = session.query(Student).filter_by(id=student_id).first()
            if student:
                session.delete(student)
                session.commit()
                messagebox.showinfo("Success", "Student deleted successfully!")
            else:
                messagebox.showerror("Error", "Student not found.")
            session.close()

            # refresh the view
            self.view_students()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to delete student: {str(e)}")


# main function to run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = StudentManagerApp(root)
    root.mainloop()

