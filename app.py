import tkinter as tk
from tkinter import ttk, messagebox
import db_manager

class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Bhagsons Engineers and Consultants Pvt. Ltd.")
        self.geometry("900x600")

        # Initialize DB
        db_manager.initialize_db()

        self.create_widgets()

    def create_widgets(self):
        # Notebook for tabs
        self.notebook = ttk.Notebook(self)
        self.notebook.pack(expand=True, fill='both')

        # Frames for each section
        self.tab_records = ttk.Frame(self.notebook)
        self.tab_attendance = ttk.Frame(self.notebook)
        self.tab_salary = ttk.Frame(self.notebook)

        self.notebook.add(self.tab_records, text='Records')
        self.notebook.add(self.tab_attendance, text='Attendance')
        self.notebook.add(self.tab_salary, text='Salary (WIP)')

        # We will populate these tabs in the following steps
        self._init_records_tab()
        self._init_attendance_tab()
        self._init_salary_tab()

    def _init_records_tab(self):
        # Top frame for search/filter controls
        top_frame = ttk.Frame(self.tab_records)
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        # Search Type Dropdown
        self.search_type_var = tk.StringVar(value="All Records")
        search_types = ["All Records", "eCode", "Name", "Mobile No", "PAN No", "Aadhar No"]
        self.search_type_cb = ttk.Combobox(top_frame, textvariable=self.search_type_var, values=search_types, state="readonly")
        self.search_type_cb.pack(side=tk.LEFT, padx=5)
        self.search_type_cb.bind("<<ComboboxSelected>>", self.on_search_type_change)

        # Search Entry
        self.search_entry_var = tk.StringVar()
        self.search_entry = ttk.Entry(top_frame, textvariable=self.search_entry_var, state="disabled")
        self.search_entry.pack(side=tk.LEFT, padx=5)

        # Search Button
        self.search_btn = ttk.Button(top_frame, text="Search", command=self.search_records)
        self.search_btn.pack(side=tk.LEFT, padx=5)

        # Bottom frame for Treeview
        bottom_frame = ttk.Frame(self.tab_records)
        bottom_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=10)

        columns = ("eCode", "name", "fname", "DOA", "DOJPF", "DOJESI", "designation", "UAN", "pfNo", "esicNo", "gender", "DOB", "MOBno", "PANno", "Aadharno")
        self.tree_records = ttk.Treeview(bottom_frame, columns=columns, show="headings", selectmode="browse")

        # Define headings and column widths
        for col in columns:
            self.tree_records.heading(col, text=col)
            self.tree_records.column(col, width=100, anchor=tk.W)

        # Scrollbars
        vsb = ttk.Scrollbar(bottom_frame, orient="vertical", command=self.tree_records.yview)
        hsb = ttk.Scrollbar(bottom_frame, orient="horizontal", command=self.tree_records.xview)
        self.tree_records.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        self.tree_records.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')

        bottom_frame.grid_columnconfigure(0, weight=1)
        bottom_frame.grid_rowconfigure(0, weight=1)

        # Initial load
        self.search_records()

    def on_search_type_change(self, event):
        if self.search_type_var.get() == "All Records":
            self.search_entry_var.set("")
            self.search_entry.config(state="disabled")
        else:
            self.search_entry.config(state="normal")

    def search_records(self):
        search_type = self.search_type_var.get()
        search_val = self.search_entry_var.get().strip()

        query = "SELECT * FROM employee"
        params = ()

        if search_type != "All Records" and search_val:
            if search_type == "eCode":
                query += " WHERE eCode = ?"
                params = (search_val.upper(),)
            elif search_type == "Name":
                query += " WHERE name LIKE ?"
                params = (f"%{search_val}%",)
            elif search_type == "Mobile No":
                query += " WHERE MOBno = ?"
                params = (search_val,)
            elif search_type == "PAN No":
                query += " WHERE PANno = ?"
                params = (search_val.upper(),)
            elif search_type == "Aadhar No":
                query += " WHERE Aadharno = ?"
                params = (search_val,)

        conn = db_manager.get_connection()
        c = conn.cursor()
        c.execute(query, params)
        rows = c.fetchall()
        conn.close()

        # Clear existing items
        for item in self.tree_records.get_children():
            self.tree_records.delete(item)

        # Insert new items
        for row in rows:
            self.tree_records.insert('', tk.END, values=row)


    def _init_attendance_tab(self):
        # Top level controls for Attendance
        top_frame = ttk.Frame(self.tab_attendance)
        top_frame.pack(side=tk.TOP, fill=tk.X, padx=10, pady=10)

        # Actions Dropdown
        self.attendance_action_var = tk.StringVar(value="Take Attendance")
        actions = ["Take Attendance", "Review Attendance (Daily)", "Review Attendance (Monthly)", "Delete Attendance"]
        self.attendance_action_cb = ttk.Combobox(top_frame, textvariable=self.attendance_action_var, values=actions, state="readonly", width=30)
        self.attendance_action_cb.pack(side=tk.LEFT, padx=5)
        self.attendance_action_cb.bind("<<ComboboxSelected>>", self.on_attendance_action_change)

        # Date Entry fields
        ttk.Label(top_frame, text="Day:").pack(side=tk.LEFT, padx=2)
        self.att_day_var = tk.StringVar()
        self.att_day_cb = ttk.Combobox(top_frame, textvariable=self.att_day_var, values=[str(i).zfill(2) for i in range(1, 32)], state="readonly", width=5)
        self.att_day_cb.pack(side=tk.LEFT, padx=2)

        ttk.Label(top_frame, text="Month:").pack(side=tk.LEFT, padx=2)
        self.att_month_var = tk.StringVar()
        months = ["01", "02", "03", "04", "05", "06", "07", "08", "09", "10", "11", "12"]
        self.att_month_cb = ttk.Combobox(top_frame, textvariable=self.att_month_var, values=months, state="readonly", width=5)
        self.att_month_cb.pack(side=tk.LEFT, padx=2)

        ttk.Label(top_frame, text="Year:").pack(side=tk.LEFT, padx=2)
        self.att_year_var = tk.StringVar()
        self.att_year_entry = ttk.Entry(top_frame, textvariable=self.att_year_var, width=6)
        self.att_year_entry.pack(side=tk.LEFT, padx=2)

        self.att_go_btn = ttk.Button(top_frame, text="Go", command=self.run_attendance_action)
        self.att_go_btn.pack(side=tk.LEFT, padx=10)

        # Container for dynamic content
        self.att_content_frame = ttk.Frame(self.tab_attendance)
        self.att_content_frame.pack(side=tk.BOTTOM, fill=tk.BOTH, expand=True, padx=10, pady=10)

    def on_attendance_action_change(self, event):
        action = self.attendance_action_var.get()
        if action == "Review Attendance (Monthly)":
            self.att_day_cb.set("")
            self.att_day_cb.config(state="disabled")
        else:
            self.att_day_cb.config(state="readonly")

        # Clear content frame
        for widget in self.att_content_frame.winfo_children():
            widget.destroy()

    def run_attendance_action(self):
        action = self.attendance_action_var.get()
        day = self.att_day_var.get()
        month = self.att_month_var.get()
        year_str = self.att_year_var.get().strip()

        if not month or not year_str:
            messagebox.showerror("Error", "Month and Year are required.")
            return

        try:
            year = int(year_str)
        except ValueError:
            messagebox.showerror("Error", "Year must be a valid number.")
            return

        if action != "Review Attendance (Monthly)" and not day:
            messagebox.showerror("Error", "Day is required for this action.")
            return

        # Clear previous content
        for widget in self.att_content_frame.winfo_children():
            widget.destroy()

        if action == "Take Attendance":
            self.render_take_attendance(f"{year}-{month}-{day}")
        elif action == "Review Attendance (Daily)":
            self.render_daily_attendance(f"{year}-{month}-{day}")
        elif action == "Review Attendance (Monthly)":
            self.render_monthly_attendance(str(year), month)
        elif action == "Delete Attendance":
            self.delete_attendance(f"{year}-{month}-{day}")

    def render_take_attendance(self, date_str):
        conn = db_manager.get_connection()
        c = conn.cursor()

        # check if attendance already exists
        c.execute("SELECT COUNT(*) FROM attendance WHERE date = ?", (date_str,))
        if c.fetchone()[0] > 0:
            messagebox.showinfo("Info", f"Attendance for {date_str} already exists. Please delete it first if you want to retake.")
            conn.close()
            return

        c.execute("SELECT eCode, name FROM employee ORDER BY name")
        employees = c.fetchall()
        conn.close()

        # Create canvas for scrolling if there are many employees
        canvas = tk.Canvas(self.att_content_frame)
        scrollbar = ttk.Scrollbar(self.att_content_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = ttk.Frame(canvas)

        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.attendance_vars = {}
        ttk.Label(scrollable_frame, text="Employee", font=('Helvetica', 10, 'bold')).grid(row=0, column=0, padx=5, pady=5, sticky='w')
        ttk.Label(scrollable_frame, text="Status (P, A, CL, EL, SL)", font=('Helvetica', 10, 'bold')).grid(row=0, column=1, padx=5, pady=5, sticky='w')

        for i, emp in enumerate(employees, start=1):
            ttk.Label(scrollable_frame, text=f"{emp[0]} - {emp[1]}").grid(row=i, column=0, padx=5, pady=2, sticky='w')
            var = tk.StringVar(value="P")
            self.attendance_vars[emp[0]] = var
            cb = ttk.Combobox(scrollable_frame, textvariable=var, values=["P", "A", "CL", "EL", "SL"], state="readonly", width=5)
            cb.grid(row=i, column=1, padx=5, pady=2, sticky='w')

        save_btn = ttk.Button(scrollable_frame, text="Save Attendance", command=lambda: self.save_attendance(date_str))
        save_btn.grid(row=len(employees)+1, column=0, columnspan=2, pady=10)

    def save_attendance(self, date_str):
        records = []
        for ecode, var in self.attendance_vars.items():
            records.append((ecode, date_str, var.get()))

        conn = db_manager.get_connection()
        c = conn.cursor()
        try:
            c.executemany("INSERT INTO attendance (eCode, date, status) VALUES (?, ?, ?)", records)
            conn.commit()
            messagebox.showinfo("Success", f"Attendance for {date_str} saved successfully.")
            # Clear screen
            for widget in self.att_content_frame.winfo_children():
                widget.destroy()
        except Exception as e:
            messagebox.showerror("Error", f"Could not save attendance: {e}")
        finally:
            conn.close()

    def render_daily_attendance(self, date_str):
        conn = db_manager.get_connection()
        c = conn.cursor()
        c.execute("""
            SELECT e.eCode, e.name, a.status
            FROM employee e
            LEFT JOIN attendance a ON e.eCode = a.eCode AND a.date = ?
            ORDER BY e.name
        """, (date_str,))
        rows = c.fetchall()
        conn.close()

        columns = ("eCode", "Name", "Status")
        tree = ttk.Treeview(self.att_content_frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=150)

        for row in rows:
            # If no attendance record, show '-'
            status = row[2] if row[2] else "-"
            tree.insert('', tk.END, values=(row[0], row[1], status))

        tree.pack(fill=tk.BOTH, expand=True)

    def render_monthly_attendance(self, year, month):
        import calendar
        _, num_days = calendar.monthrange(int(year), int(month))

        conn = db_manager.get_connection()
        c = conn.cursor()

        c.execute("SELECT eCode, name FROM employee ORDER BY name")
        employees = c.fetchall()

        c.execute("SELECT eCode, date, status FROM attendance WHERE date LIKE ?", (f"{year}-{month}-%",))
        att_records = c.fetchall()
        conn.close()

        # Build lookup dict: lookup[ecode][day_str] = status
        lookup = {}
        for r in att_records:
            ecode = r[0]
            day_str = r[1].split("-")[2] # Extract day
            status = r[2]
            if ecode not in lookup:
                lookup[ecode] = {}
            lookup[ecode][day_str] = status

        columns = ["eCode", "Name"] + [str(d).zfill(2) for d in range(1, num_days + 1)]

        # Scrollbars and Treeview setup
        tree_frame = ttk.Frame(self.att_content_frame)
        tree_frame.pack(fill=tk.BOTH, expand=True)

        tree = ttk.Treeview(tree_frame, columns=columns, show="headings")

        vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal", command=tree.xview)
        tree.configure(yscrollcommand=vsb.set, xscrollcommand=hsb.set)

        tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')

        tree_frame.grid_columnconfigure(0, weight=1)
        tree_frame.grid_rowconfigure(0, weight=1)

        tree.heading("eCode", text="eCode")
        tree.column("eCode", width=80, anchor=tk.W)
        tree.heading("Name", text="Name")
        tree.column("Name", width=150, anchor=tk.W)

        for d in range(1, num_days + 1):
            day_str = str(d).zfill(2)
            tree.heading(day_str, text=day_str)
            tree.column(day_str, width=30, anchor=tk.CENTER)

        for emp in employees:
            ecode, name = emp
            row_data = [ecode, name]
            for d in range(1, num_days + 1):
                day_str = str(d).zfill(2)
                status = lookup.get(ecode, {}).get(day_str, "-")
                row_data.append(status)
            tree.insert('', tk.END, values=row_data)

    def delete_attendance(self, date_str):
        if messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete all attendance records for {date_str}?"):
            conn = db_manager.get_connection()
            c = conn.cursor()
            c.execute("DELETE FROM attendance WHERE date = ?", (date_str,))
            conn.commit()
            conn.close()
            messagebox.showinfo("Success", f"Attendance for {date_str} deleted successfully.")
            # Clear screen
            for widget in self.att_content_frame.winfo_children():
                widget.destroy()

    def _init_salary_tab(self):
        ttk.Label(self.tab_salary, text="This section is under progress.").pack(pady=20)

if __name__ == "__main__":
    app = App()
    app.mainloop()
