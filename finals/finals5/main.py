import tkinter as tk
from tkinter import ttk, messagebox


class GradingProgram:
    def __init__(self, root):
        self.root = root
        self.root.title("Grading Program")
        self.root.geometry("420x550")
        self.root.configure(bg="#f0f2f5")

        style = ttk.Style()
        style.configure("TLabel", font=("Segoe UI", 10))
        style.configure("TButton", font=("Segoe UI", 10), padding=6)
        style.configure("TEntry", padding=3)
        style.configure("Header.TLabel", font=("Segoe UI", 14, "bold"))

        self.card = tk.Frame(self.root, bg="white", bd=1, relief="solid")
        self.card.pack(padx=20, pady=20, fill="both")

        tk.Label(
            self.card,
            text="Grading Program",
            font=("Segoe UI", 14, "bold"),
            bg="white"
        ).pack(pady=10)

        self.input_frame = tk.Frame(self.card, bg="white")
        self.input_frame.pack(padx=15, pady=10, fill="x")

        labels = ["Prelim:", "Midterm:", "Pre-Finals:", "Final Grade:"]
        self.entries = []

        for i, text in enumerate(labels):
            ttk.Label(self.input_frame, text=text).grid(
                row=i, column=0, sticky="w", pady=5
            )
            entry = ttk.Entry(self.input_frame, width=20)
            entry.grid(row=i, column=1, pady=5)
            self.entries.append(entry)

        (
            self.prelim_entry,
            self.midterm_entry,
            self.pre_finals_entry,
            self.final_grade_entry
        ) = self.entries

        self.grade_type_frame = tk.Frame(self.card, bg="white")
        self.grade_type_frame.pack(padx=15, pady=5, fill="x")

        ttk.Label(self.grade_type_frame, text="Grade Type:").pack(
            side="left", padx=5
        )

        self.grade_type = tk.StringVar(value="Letter Grade")
        self.grade_type_combo = ttk.Combobox(
            self.grade_type_frame,
            textvariable=self.grade_type,
            values=("Letter Grade", "Numeric Grade"),
            state="readonly",
            width=18
        )
        self.grade_type_combo.pack(side="left", padx=5)

        self.button_frame = tk.Frame(self.card, bg="white")
        self.button_frame.pack(padx=15, pady=10)

        ttk.Button(
            self.button_frame,
            text="Compute",
            width=12,
            command=self.compute_grade
        ).grid(row=0, column=0, padx=5)

        ttk.Button(
            self.button_frame,
            text="Reset",
            width=12,
            command=self.reset_fields
        ).grid(row=0, column=1, padx=5)

        ttk.Button(
            self.button_frame,
            text="About",
            width=12,
            command=self.about
        ).grid(row=0, column=2, padx=5)

        tk.Label(
            self.card,
            text="Result",
            font=("Segoe UI", 11, "bold"),
            bg="white"
        ).pack()

        self.output_frame = tk.Frame(
            self.card, bg="#e9eef5", bd=1, relief="solid"
        )
        self.output_frame.pack(padx=15, pady=10, fill="both", expand=True)

        self.output_text = tk.Text(
            self.output_frame,
            height=10,
            width=45,
            bg="#f7f9fc",
            bd=0
        )
        self.output_text.pack(padx=10, pady=10)

    def compute_grade(self):
        try:
            prelim = float(self.prelim_entry.get())
            midterm = float(self.midterm_entry.get())
            pre_finals = float(self.pre_finals_entry.get())
            final_grade = float(self.final_grade_entry.get())

            gpa = (
                prelim
                + midterm
                + (pre_finals * 0.5)
                + (final_grade * 0.5)
            ) / 3

            # Letter grade
            if gpa >= 96:
                letter_grade = "A+"
            elif gpa >= 93:
                letter_grade = "A"
            elif gpa >= 88:
                letter_grade = "B"
            elif gpa >= 83:
                letter_grade = "B-"
            elif gpa >= 78:
                letter_grade = "C"
            elif gpa >= 76:
                letter_grade = "D"
            elif gpa >= 75:
                letter_grade = "E"
            else:
                letter_grade = "F"

            # Numeric grade
            if gpa >= 97:
                numeric_grade = "1.00"
            elif gpa >= 94:
                numeric_grade = "1.25"
            elif gpa >= 90:
                numeric_grade = "1.50"
            elif gpa >= 87:
                numeric_grade = "1.75"
            elif gpa >= 84:
                numeric_grade = "2.00"
            elif gpa >= 81:
                numeric_grade = "2.25"
            elif gpa >= 78:
                numeric_grade = "2.50"
            elif gpa >= 76:
                numeric_grade = "2.75"
            elif gpa >= 75:
                numeric_grade = "3.00"
            else:
                numeric_grade = "5.00"

            display_grade = (
                letter_grade
                if self.grade_type.get() == "Letter Grade"
                else numeric_grade
            )

            remarks = "PASSED" if gpa >= 75 else "FAILED"

            self.output_text.delete(1.0, "end")
            self.output_text.insert("end", "📌 Transaction Summary\n")
            self.output_text.insert("end", "-" * 32 + "\n")
            self.output_text.insert("end", f"Prelim Grade : {prelim:.2f}\n")
            self.output_text.insert("end", f"Midterm Grade : {midterm:.2f}\n")
            self.output_text.insert("end", f"Pre-Finals : {pre_finals:.2f}\n")
            self.output_text.insert("end", f"Final Grade : {final_grade:.2f}\n\n")
            self.output_text.insert("end", f"GPA : {gpa:.2f}\n")
            self.output_text.insert(
                "end", f"Displayed Grade : {display_grade}\n"
            )
            self.output_text.insert("end", f"Remarks : {remarks}\n")

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter valid numeric values."
            )

    def reset_fields(self):
        for entry in self.entries:
            entry.delete(0, "end")
        self.output_text.delete(1.0, "end")
        self.grade_type.set("Letter Grade")

    def about(self):
        messagebox.showinfo(
            "About",
            "Hello! I am Aj, I made this Grading Program"
        )


if __name__ == "__main__":
    root = tk.Tk()
    app = GradingProgram(root)
    root.mainloop()
