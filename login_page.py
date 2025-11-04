import customtkinter as ctk
from tkinter import messagebox

class LoginPage(ctk.CTkFrame):
    def __init__(self, parent, on_login_success):
        super().__init__(parent)
        self.on_login_success = on_login_success
        
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Create main container
        container = ctk.CTkFrame(self)
        container.grid(row=0, column=0, sticky="nsew")
        container.grid_columnconfigure(0, weight=1)
        container.grid_rowconfigure(0, weight=1)
        
        # Login frame with better styling
        login_frame = ctk.CTkFrame(container, width=450, height=550, corner_radius=20)
        login_frame.grid(row=0, column=0)
        login_frame.grid_propagate(False)
        
        # Title section with increased padding
        title_section = ctk.CTkFrame(login_frame, fg_color="transparent")
        title_section.pack(pady=(60, 40), fill="x", padx=20)
        
        title_label = ctk.CTkLabel(
            title_section,
            text="Object Tracker System",
            font=ctk.CTkFont(size=36, weight="bold")
        )
        title_label.pack(pady=(0, 10))
        
        subtitle_label = ctk.CTkLabel(
            title_section,
            text="Sign in to continue",
            font=ctk.CTkFont(size=16),
            text_color="gray"
        )
        subtitle_label.pack()
        
        # Input fields container
        input_container = ctk.CTkFrame(login_frame, fg_color="transparent")
        input_container.pack(fill="both", expand=True, padx=50, pady=(0, 20))
        
        # Username field with icon
        username_section = ctk.CTkFrame(input_container, fg_color="transparent")
        username_section.pack(fill="x", pady=(0, 15))
        
        username_label = ctk.CTkLabel(
            username_section,
            text="Username",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        username_label.pack(fill="x", pady=(0, 8))
        
        username_entry_frame = ctk.CTkFrame(username_section, fg_color="transparent")
        username_entry_frame.pack(fill="x")
        
        self.username_entry = ctk.CTkEntry(
            username_entry_frame,
            placeholder_text="Enter your username",
            height=50,
            font=ctk.CTkFont(size=15),
            corner_radius=12,
            border_width=2,
            border_color=("gray70", "gray30")
        )
        self.username_entry.pack(fill="x")
        
        # Add focus effect
        self.username_entry.bind("<FocusIn>", lambda e: self.username_entry.configure(border_color=("#3b8ed0", "#1f6aa5")))
        self.username_entry.bind("<FocusOut>", lambda e: self.username_entry.configure(border_color=("gray70", "gray30")))
        
        # Password field with icon
        password_section = ctk.CTkFrame(input_container, fg_color="transparent")
        password_section.pack(fill="x", pady=(0, 10))
        
        password_label = ctk.CTkLabel(
            password_section,
            text="Password",
            font=ctk.CTkFont(size=14, weight="bold"),
            anchor="w"
        )
        password_label.pack(fill="x", pady=(0, 8))
        
        password_entry_frame = ctk.CTkFrame(password_section, fg_color="transparent")
        password_entry_frame.pack(fill="x")
        
        self.password_entry = ctk.CTkEntry(
            password_entry_frame,
            placeholder_text="Enter your password",
            height=50,
            font=ctk.CTkFont(size=15),
            corner_radius=12,
            border_width=2,
            border_color=("gray70", "gray30"),
            show="*"
        )
        self.password_entry.pack(fill="x")
        
        # Add focus effect
        self.password_entry.bind("<FocusIn>", lambda e: self.password_entry.configure(border_color=("#3b8ed0", "#1f6aa5")))
        self.password_entry.bind("<FocusOut>", lambda e: self.password_entry.configure(border_color=("gray70", "gray30")))
        
        # Login button with better styling
        button_container = ctk.CTkFrame(login_frame, fg_color="transparent")
        button_container.pack(fill="x", padx=50, pady=(20, 0))
        
        login_button = ctk.CTkButton(
            button_container,
            text="Login",
            command=self.login,
            height=55,
            font=ctk.CTkFont(size=18, weight="bold"),
            corner_radius=12,
            fg_color=("#3b8ed0", "#1f6aa5"),
            hover_color=("#2d7bc4", "#1a5d8a")
        )
        login_button.pack(fill="x", pady=(0, 15))
        
        # Remember me checkbox
        checkbox_container = ctk.CTkFrame(login_frame, fg_color="transparent")
        checkbox_container.pack(pady=(0, 15))
        
        self.remember_var = ctk.BooleanVar(value=False)
        remember_checkbox = ctk.CTkCheckBox(
            checkbox_container,
            text="Remember me",
            variable=self.remember_var,
            font=ctk.CTkFont(size=13),
            corner_radius=6
        )
        remember_checkbox.pack()
        
        # Demo credentials hint with better styling
        demo_container = ctk.CTkFrame(login_frame, fg_color="transparent")
        demo_container.pack(pady=(0, 30))
        
        demo_label = ctk.CTkLabel(
            demo_container,
            text="Demo Credentials: admin / admin123",
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        demo_label.pack()
        
        # Bind Enter key to login
        self.password_entry.bind("<Return>", lambda e: self.login())
        
    def login(self):
        """Handle login authentication"""
        username = self.username_entry.get()
        password = self.password_entry.get()
        
        # Simple authentication (demo)
        if username == "admin" and password == "admin123":
            self.on_login_success()
        elif username and password:
            # Accept any credentials for demo purposes
            self.on_login_success()
        else:
            messagebox.showerror("Login Failed", "Please enter username and password")

