import tkinter as tk
from tkinter import ttk, messagebox
import os
import json
from Admin import Admin
from Doctor import Doctor
from Patient import Patient
from Records import Records

class HospitalGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Hospital Management System")
        self.root.geometry("1100x650")
        self.root.configure(bg="#0f172a")  # Slate 900 (Dark)

        # Load data
        self.admins = Admin.load_admins()
        self.doctors = Doctor.load_doctors()
        self.patients = Patient.load_patients()
        self.discharged_patients = Patient.load_patients('discharged_patients.txt')
        self.current_admin = None

        # Style configuration
        self.setup_styles()

        # Main container
        self.container = tk.Frame(self.root, bg="#0f172a")
        self.container.pack(fill="both", expand=True)

        self.show_login()

    def setup_styles(self):
        self.style = ttk.Style()
        self.style.theme_use('clam')

        # Sidebar and Frame backgrounds
        self.style.configure("Sidebar.TFrame", background="#1e293b")  # Slate 800
        self.style.configure("Main.TFrame", background="#0f172a")

        # Buttons
        self.style.configure("Accent.TButton", 
                             background="#3b82f6", 
                             foreground="white", 
                             font=("Inter", 10, "bold"), 
                             padding=10)
        self.style.map("Accent.TButton", 
                       background=[('active', '#2563eb')])

        self.style.configure("Sidebar.TButton", 
                             background="#1e293b", 
                             foreground="#94a3b8", 
                             font=("Inter", 10), 
                             borderwidth=0,
                             padding=10)
        self.style.map("Sidebar.TButton", 
                       background=[('active', '#334155')],
                       foreground=[('active', 'white')])

        # Labels
        self.style.configure("Title.TLabel", 
                             background="#0f172a", 
                             foreground="white", 
                             font=("Inter", 18, "bold"))
        
        self.style.configure("Sub.TLabel", 
                             background="#0f172a", 
                             foreground="#94a3b8", 
                             font=("Inter", 10))

        # Entry
        self.style.configure("TEntry", fieldbackground="#334155", foreground="white")

    def clear_container(self):
        for widget in self.container.winfo_children():
            widget.destroy()

    def show_login(self):
        self.clear_container()
        
        login_frame = tk.Frame(self.container, bg="#1e293b", padx=40, pady=40)
        login_frame.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(login_frame, text="LOGIN", bg="#1e293b", fg="white", font=("Inter", 24, "bold")).pack(pady=(0, 30))

        tk.Label(login_frame, text="Username", bg="#1e293b", fg="#94a3b8", font=("Inter", 10)).pack(anchor="w")
        self.username_entry = tk.Entry(login_frame, bg="#334155", fg="white", insertbackground="white", relief="flat", font=("Inter", 11), width=30)
        self.username_entry.pack(pady=(5, 20))

        tk.Label(login_frame, text="Password", bg="#1e293b", fg="#94a3b8", font=("Inter", 10)).pack(anchor="w")
        self.password_entry = tk.Entry(login_frame, bg="#334155", fg="white", insertbackground="white", relief="flat", font=("Inter", 11), width=30, show="*")
        self.password_entry.pack(pady=(5, 30))

        login_btn = tk.Button(login_frame, text="Sign In", bg="#3b82f6", fg="white", activebackground="#2563eb", activeforeground="white", relief="flat", font=("Inter", 11, "bold"), width=26, command=self.handle_login, cursor="hand2")
        login_btn.pack()

    def handle_login(self):
        u = self.username_entry.get()
        p = self.password_entry.get()
        for admin in self.admins:
            if admin.get_username() == u and admin.get_password() == p:
                self.current_admin = admin
                self.setup_dashboard()
                return
        messagebox.showerror("Error", "Invalid credentials")

    def setup_dashboard(self):
        self.clear_container()

        # Sidebar
        self.sidebar = tk.Frame(self.container, bg="#1e293b", width=220)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        tk.Label(self.sidebar, text="Admin", bg="#1e293b", fg="white", font=("Inter", 18, "bold"), pady=20).pack()

        buttons = [
            ("Doctors", self.show_doctors_view),
            ("Patients", self.show_patients_view),
            ("Discharged", self.show_discharged_view),
            ("Analytics", self.show_reports_view),
            ("Settings", self.show_settings_view),
        ]

        for text, cmd in buttons:
            btn = tk.Button(self.sidebar, text=text, bg="#1e293b", fg="#94a3b8", activebackground="#334155", activeforeground="white", relief="flat", font=("Inter", 11), anchor="w", padx=20, pady=10, command=cmd, cursor="hand2", bd=0)
            btn.pack(fill="x")
            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg="#334155", fg="white"))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg="#1e293b", fg="#94a3b8"))

        tk.Frame(self.sidebar, bg="#334155", height=1).pack(fill="x", pady=20)
        
        logout_btn = tk.Button(self.sidebar, text="Logout", bg="#ef4444", fg="white", activebackground="#dc2626", activeforeground="white", relief="flat", font=("Inter", 10, "bold"), command=self.show_login, cursor="hand2")
        self.sidebar.pack_propagate(False)
        logout_btn.pack(side="bottom", fill="x", padx=20, pady=20)

        # Main Workspace
        self.workspace = tk.Frame(self.container, bg="#0f172a", padx=30, pady=30)
        self.workspace.pack(side="left", fill="both", expand=True)

        self.show_doctors_view()

    def show_settings_view(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Admin Settings", bg="#0f172a", fg="white", font=("Inter", 22, "bold")).pack(anchor="w")
        tk.Label(self.workspace, text="Update your profile information", bg="#0f172a", fg="#94a3b8", font=("Inter", 10)).pack(anchor="w", pady=(0, 30))

        form_frame = tk.Frame(self.workspace, bg="#1e293b", padx=30, pady=30)
        form_frame.pack(anchor="w")

        fields = [
            ("Full Name", self.current_admin.get_name()),
            ("Username", self.current_admin.get_username()),
            ("Password", self.current_admin.get_password()),
            ("Address", self.current_admin.get_address())
        ]
        
        entries = {}
        for label, val in fields:
            tk.Label(form_frame, text=label, bg="#1e293b", fg="#94a3b8").pack(anchor="w")
            e = tk.Entry(form_frame, bg="#334155", fg="white", insertbackground="white", relief="flat", width=40)
            e.insert(0, val)
            e.pack(pady=(5, 15))
            entries[label] = e

        def save_settings():
            self.current_admin.set_name(entries["Full Name"].get())
            self.current_admin.set_username(entries["Username"].get())
            self.current_admin.set_password(entries["Password"].get())
            self.current_admin.set_address(entries["Address"].get())
            Admin.save_admins(self.admins)
            messagebox.showinfo("Success", "Profile updated successfully")

        tk.Button(form_frame, text="Save Changes", bg="#3b82f6", fg="white", relief="flat", font=("Inter", 10, "bold"), padx=20, pady=10, command=save_settings).pack(pady=(10, 0))

    def clear_workspace(self):
        for widget in self.workspace.winfo_children():
            widget.destroy()

    def show_doctors_view(self):
        self.clear_workspace()
        
        tk.Label(self.workspace, text="Doctor Management", bg="#0f172a", fg="white", font=("Inter", 22, "bold")).pack(anchor="w")
        tk.Label(self.workspace, text="View and manage hospital medical staff", bg="#0f172a", fg="#94a3b8", font=("Inter", 10)).pack(anchor="w", pady=(0, 20))

        add_btn = tk.Button(self.workspace, text="+ Add Doctor", bg="#3b82f6", fg="white", relief="flat", font=("Inter", 10, "bold"), padx=15, pady=8, command=self.add_doctor_dialog)
        add_btn.pack(anchor="e", pady=(0, 10))

        # Table-like display
        canvas = tk.Canvas(self.workspace, bg="#0f172a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.workspace, orient="vertical", command=canvas.yview)
        scroll_frame = tk.Frame(canvas, bg="#0f172a")

        scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas_window = canvas.create_window((0, 0), window=scroll_frame, anchor="nw")
        
        def on_canvas_configure(e):
            canvas.itemconfig(canvas_window, width=e.width)
        
        canvas.bind("<Configure>", on_canvas_configure)
        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Header
        header = tk.Frame(scroll_frame, bg="#1e293b", pady=10)
        header.pack(fill="x", pady=(0, 5))
        tk.Label(header, text="ID", bg="#1e293b", fg="#94a3b8", width=5).pack(side="left", padx=10)
        tk.Label(header, text="NAME", bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")
        tk.Label(header, text="SPECIALITY", bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")

        for doc in self.doctors:
            row = tk.Frame(scroll_frame, bg="#1e293b", pady=12)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=str(doc.get_id()), bg="#1e293b", fg="white", width=5).pack(side="left", padx=10)
            tk.Label(row, text=doc.full_name(), bg="#1e293b", fg="white", anchor="w", font=("Inter", 10, "bold")).pack(side="left", padx=10, expand=True, fill="x")
            tk.Label(row, text=doc.get_speciality(), bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")

            act_btn_frame = tk.Frame(row, bg="#1e293b")
            act_btn_frame.pack(side="right", padx=15)

            tk.Button(act_btn_frame, text="Edit", bg="#1e293b", fg="#3b82f6", relief="flat", font=("Inter", 9), command=lambda d=doc: self.edit_doctor_dialog(d)).pack(side="left", padx=5)
            tk.Button(act_btn_frame, text="Delete", bg="#1e293b", fg="#ef4444", relief="flat", font=("Inter", 9), command=lambda d=doc: self.delete_doctor(d)).pack(side="left", padx=5)

    def add_doctor_dialog(self):
        # Using a custom dialog since standard simpledialog is ugly
        top = tk.Toplevel(self.root)
        top.title("Add Doctor")
        top.geometry("400x450")
        top.configure(bg="#1e293b")

        tk.Label(top, text="Register New Doctor", bg="#1e293b", fg="white", font=("Inter", 14, "bold")).pack(pady=20)
        
        fields = ["First Name", "Surname", "Speciality"]
        entries = []
        for field in fields:
            tk.Label(top, text=field, bg="#1e293b", fg="#94a3b8").pack(anchor="w", padx=40)
            e = tk.Entry(top, bg="#334155", fg="white", insertbackground="white", relief="flat", width=35)
            e.pack(pady=(5, 15), padx=40)
            entries.append(e)

        def save():
            vals = [e.get().strip() for e in entries]
            if all(vals):
                new_id = max([d.get_id() for d in self.doctors]) + 1 if self.doctors else 1
                new_doc = Doctor(new_id, vals[0], vals[1], vals[2])
                self.doctors.append(new_doc)
                Doctor.save_doctors(self.doctors)
                self.show_doctors_view()
                top.destroy()
            else:
                messagebox.showwarning("Warning", "All fields are required")

        tk.Button(top, text="Save Doctor", bg="#3b82f6", fg="white", relief="flat", width=20, pady=8, command=save).pack(pady=20)

    def edit_doctor_dialog(self, doctor):
        top = tk.Toplevel(self.root)
        top.title("Edit Doctor")
        top.geometry("400x450")
        top.configure(bg="#1e293b")

        tk.Label(top, text=f"Edit Dr. {doctor.full_name()}", bg="#1e293b", fg="white", font=("Inter", 14, "bold")).pack(pady=20)
        
        fields = [
            ("First Name", doctor.get_first_name()),
            ("Surname", doctor.get_surname()),
            ("Speciality", doctor.get_speciality())
        ]
        entries = {}
        for label, val in fields:
            tk.Label(top, text=label, bg="#1e293b", fg="#94a3b8").pack(anchor="w", padx=40)
            e = tk.Entry(top, bg="#334155", fg="white", insertbackground="white", relief="flat", width=35)
            e.insert(0, val)
            e.pack(pady=(5, 15), padx=40)
            entries[label] = e

        def update():
            doctor.set_first_name(entries["First Name"].get())
            doctor.set_surname(entries["Surname"].get())
            doctor.set_speciality(entries["Speciality"].get())
            Doctor.save_doctors(self.doctors)
            self.show_doctors_view()
            top.destroy()

        tk.Button(top, text="Update Doctor", bg="#3b82f6", fg="white", relief="flat", width=20, pady=8, command=update).pack(pady=20)

    def delete_doctor(self, doctor):
        if messagebox.askyesno("Confirm", f"Remove Dr. {doctor.full_name()}?"):
            self.doctors.remove(doctor)
            Doctor.save_doctors(self.doctors)
            self.show_doctors_view()

    def show_patients_view(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Patient Records", bg="#0f172a", fg="white", font=("Inter", 22, "bold")).pack(anchor="w")
        
        controls = tk.Frame(self.workspace, bg="#0f172a")
        controls.pack(fill="x", pady=10)

        sort_btn = tk.Button(controls, text="Sort by Illness", bg="#334155", fg="#d1d5db", relief="flat", font=("Inter", 9), padx=10, command=self.sort_patients)
        sort_btn.pack(side="left")

        add_btn = tk.Button(controls, text="+ New Patient", bg="#3b82f6", fg="white", relief="flat", font=("Inter", 10, "bold"), padx=15, pady=8, command=self.add_patient_dialog)
        add_btn.pack(side="right")

        canvas = tk.Canvas(self.workspace, bg="#0f172a", highlightthickness=0)
        scrollbar = ttk.Scrollbar(self.workspace, orient="vertical", command=canvas.yview)
        self.patient_frame = tk.Frame(canvas, bg="#0f172a")

        self.patient_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas_window = canvas.create_window((0, 0), window=self.patient_frame, anchor="nw")
        
        def on_canvas_configure(e):
            canvas.itemconfig(canvas_window, width=e.width)
            
        canvas.bind("<Configure>", on_canvas_configure)
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        self.refresh_patient_list()

    def refresh_patient_list(self):
        for widget in self.patient_frame.winfo_children():
            widget.destroy()

        header = tk.Frame(self.patient_frame, bg="#1e293b", pady=10)
        header.pack(fill="x", pady=(0, 5))
        tk.Label(header, text="NAME", bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")
        tk.Label(header, text="DOCTOR", bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")
        tk.Label(header, text="ILLNESS", bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")

        for p in self.patients:
            row = tk.Frame(self.patient_frame, bg="#1e293b", pady=12)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=p.full_name(), bg="#1e293b", fg="white", anchor="w", font=("Inter", 10, "bold")).pack(side="left", padx=10, expand=True, fill="x")
            tk.Label(row, text=p.get_doctor(), bg="#1e293b", fg="#3b82f6", anchor="w").pack(side="left", padx=10, expand=True, fill="x")
            tk.Label(row, text=p.get_illness_type(), bg="#1e293b", fg="#94a3b8", anchor="w").pack(side="left", padx=10, expand=True, fill="x")

            act_frame = tk.Frame(row, bg="#1e293b")
            act_frame.pack(side="right", padx=10)
            
            tk.Button(act_frame, text="Assign", bg="#1e293b", fg="#3b82f6", relief="flat", font=("Inter", 9), command=lambda pat=p: self.assign_doctor_dialog(pat)).pack(side="left", padx=5)
            tk.Button(act_frame, text="Edit", bg="#1e293b", fg="#10b981", relief="flat", font=("Inter", 9), command=lambda pat=p: self.edit_patient_dialog(pat)).pack(side="left", padx=5)
            tk.Button(act_frame, text="Discharge", bg="#1e293b", fg="#ef4444", relief="flat", font=("Inter", 9), command=lambda pat=p: self.discharge_patient(pat)).pack(side="left", padx=5)

    def sort_patients(self):
        rec = Records(self.doctors, [], self.patients)
        self.patients = rec.get_patients_sorted_by_illness()
        self.refresh_patient_list()

    def add_patient_dialog(self):
        top = tk.Toplevel(self.root)
        top.title("Register Patient")
        top.geometry("450x600")
        top.configure(bg="#1e293b")

        tk.Label(top, text="Patient Registration", bg="#1e293b", fg="white", font=("Inter", 14, "bold")).pack(pady=20)
        
        fields = ["First Name", "Surname", "Age", "Mobile", "Postcode", "Illness Type"]
        entries = {}
        for f in fields:
            tk.Label(top, text=f, bg="#1e293b", fg="#94a3b8").pack(anchor="w", padx=50)
            e = tk.Entry(top, bg="#334155", fg="white", insertbackground="white", relief="flat", width=40)
            e.pack(pady=(2, 12), padx=50)
            entries[f] = e

        def save():
            try:
                all_patients = self.patients + self.discharged_patients
                new_id = max([p.get_id() for p in all_patients]) + 1 if all_patients else 1
                new_pat = Patient(
                    entries["First Name"].get(), entries["Surname"].get(),
                    int(entries["Age"].get()), entries["Mobile"].get(),
                    [], entries["Postcode"].get(),
                    new_id,
                    entries["Illness Type"].get()
                )
                self.patients.append(new_pat)
                Patient.save_patients(self.patients)
                self.show_patients_view()
                top.destroy()
            except Exception as ex:
                messagebox.showerror("Error", f"Failed to save: {ex}")

        tk.Button(top, text="Register", bg="#3b82f6", fg="white", relief="flat", width=25, pady=10, command=save).pack(pady=20)

    def edit_patient_dialog(self, patient):
        top = tk.Toplevel(self.root)
        top.title("Edit Patient")
        top.geometry("450x650")
        top.configure(bg="#1e293b")

        tk.Label(top, text=f"Edit Patient: {patient.full_name()}", bg="#1e293b", fg="white", font=("Inter", 14, "bold")).pack(pady=20)
        
        fields = [
            ("First Name", patient.get_first_name()),
            ("Surname", patient.get_surname()),
            ("Age", str(patient.get_age())),
            ("Mobile", patient.get_mobile()),
            ("Postcode", patient.get_postcode()),
            ("Illness Type", patient.get_illness_type())
        ]
        entries = {}
        for f, val in fields:
            tk.Label(top, text=f, bg="#1e293b", fg="#94a3b8").pack(anchor="w", padx=50)
            e = tk.Entry(top, bg="#334155", fg="white", insertbackground="white", relief="flat", width=40)
            e.insert(0, val)
            e.pack(pady=(2, 12), padx=50)
            entries[f] = e

        def update():
            try:
                patient.set_first_name(entries["First Name"].get())
                patient.set_surname(entries["Surname"].get())
                patient.set_age(int(entries["Age"].get()))
                patient.set_mobile(entries["Mobile"].get())
                patient.set_postcode(entries["Postcode"].get())
                patient.set_illness_type(entries["Illness Type"].get())
                
                Patient.save_patients(self.patients)
                self.show_patients_view()
                top.destroy()
            except Exception as ex:
                messagebox.showerror("Error", f"Failed to update: {ex}")

        tk.Button(top, text="Update Record", bg="#3b82f6", fg="white", relief="flat", width=25, pady=10, command=update).pack(pady=20)

    def assign_doctor_dialog(self, patient):
        top = tk.Toplevel(self.root)
        top.title("Assign Doctor")
        top.geometry("350x400")
        top.configure(bg="#1e293b")

        tk.Label(top, text=f"Assigning Doctor for\n{patient.full_name()}", bg="#1e293b", fg="white", font=("Inter", 12, "bold")).pack(pady=20)
        
        for d in self.doctors:
            btn = tk.Button(top, text=f"Dr. {d.full_name()} ({d.get_speciality()})", 
                           bg="#334155", fg="white", relief="flat", pady=8, width=35,
                           command=lambda doc=d: self.do_assign(patient, doc, top))
            btn.pack(pady=5, padx=20)

    def do_assign(self, patient, doctor, window):
        patient.link(doctor.full_name())
        doctor.add_patient(patient)
        Patient.save_patients(self.patients)
        # In a full app, we'd save doctors too if patient count matters for storage
        self.show_patients_view()
        window.destroy()

    def discharge_patient(self, patient):
        if messagebox.askyesno("Confirm", "Discharge this patient?"):
            self.patients.remove(patient)
            self.discharged_patients.append(patient)
            Patient.save_patients(self.patients)
            Patient.save_patients(self.discharged_patients, 'discharged_patients.txt')
            self.show_patients_view()

    def show_discharged_view(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Discharged Patients", bg="#0f172a", fg="white", font=("Inter", 22, "bold")).pack(anchor="w", pady=(0, 20))
        
        for p in self.discharged_patients:
            row = tk.Frame(self.workspace, bg="#1e293b", pady=12, padx=20)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=p.full_name(), bg="#1e293b", fg="white", font=("Inter", 10, "bold")).pack(side="left")
            tk.Label(row, text=f"Was treated by {p.get_doctor()}", bg="#1e293b", fg="#94a3b8").pack(side="right")

    def show_reports_view(self):
        self.clear_workspace()
        tk.Label(self.workspace, text="Analytics Dashboard", bg="#0f172a", fg="white", font=("Inter", 22, "bold")).pack(anchor="w")
        tk.Label(self.workspace, text="Hospital performance and demographic metrics", bg="#0f172a", fg="#94a3b8", font=("Inter", 10)).pack(anchor="w", pady=(0, 30))

        rec = Records(self.doctors, [], self.patients)

        metrics_frame = tk.Frame(self.workspace, bg="#0f172a")
        metrics_frame.pack(fill="x")

        # Metric Cards
        cards = [
            ("Patient to Doctor Ratio", rec.get_patient_doctor_ratio(), "#3b82f6"),
            ("Active Capacity", f"{len(self.patients)} Patients", "#10b981"),
            ("Medical Coverage", f"{len(self.doctors)} Doctors", "#f59e0b")
        ]

        for i, (title, val, color) in enumerate(cards):
            card = tk.Frame(metrics_frame, bg="#1e293b", padx=20, pady=20, highlightthickness=1, highlightbackground=color)
            card.grid(row=0, column=i, padx=10, sticky="nsew")
            tk.Label(card, text=title, bg="#1e293b", fg="#94a3b8", font=("Inter", 9)).pack(anchor="w")
            tk.Label(card, text=val, bg="#1e293b", fg="white", font=("Inter", 16, "bold"), pady=10).pack(anchor="w")

        # Illness distribution
        tk.Label(self.workspace, text="Cases by Illness", bg="#0f172a", fg="white", font=("Inter", 14, "bold"), pady=20).pack(anchor="w")
        
        dist = rec.get_patients_due_illness()
        for illness, count in dist.items():
            row = tk.Frame(self.workspace, bg="#1e293b", pady=10, padx=20)
            row.pack(fill="x", pady=2)
            tk.Label(row, text=illness, bg="#1e293b", fg="white").pack(side="left")
            
            # Simple bar
            bar_bg = tk.Frame(row, bg="#334155", width=200, height=10)
            bar_bg.pack(side="left", padx=20)
            bar_fill = tk.Frame(bar_bg, bg="#3b82f6", width=min(200, count*20), height=10)
            bar_fill.place(x=0, y=0)
            
            tk.Label(row, text=str(count), bg="#1e293b", fg="#94a3b8").pack(side="right")

if __name__ == "__main__":
    root = tk.Tk()
    app = HospitalGUI(root)
    root.mainloop()
