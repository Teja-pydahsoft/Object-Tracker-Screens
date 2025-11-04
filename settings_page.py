import customtkinter as ctk
from tkinter import messagebox

class SettingsPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        # Configure grid
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(1, weight=1)
        
        # Page title
        title_frame = ctk.CTkFrame(self)
        title_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))
        
        title_label = ctk.CTkLabel(
            title_frame,
            text="Settings",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=15)
        
        # Main settings container
        settings_container = ctk.CTkScrollableFrame(self)
        settings_container.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        settings_container.grid_columnconfigure(0, weight=1)
        
        # Camera Settings Section
        camera_section = self.create_section(settings_container, "Camera Settings")
        
        # Detection sensitivity
        ctk.CTkLabel(
            camera_section,
            text="Detection Sensitivity:",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.sensitivity_var = ctk.StringVar(value="Medium")
        sensitivity_menu = ctk.CTkOptionMenu(
            camera_section,
            values=["Low", "Medium", "High"],
            variable=self.sensitivity_var,
            width=200
        )
        sensitivity_menu.pack(anchor="w", padx=20, pady=(0, 10))
        
        # Detection threshold
        ctk.CTkLabel(
            camera_section,
            text="Detection Threshold:",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.threshold_var = ctk.DoubleVar(value=0.5)
        threshold_slider = ctk.CTkSlider(
            camera_section,
            from_=0.0,
            to=1.0,
            variable=self.threshold_var,
            width=400
        )
        threshold_slider.pack(fill="x", padx=20, pady=(0, 5))
        
        threshold_value_label = ctk.CTkLabel(
            camera_section,
            textvariable=ctk.StringVar(value=f"Value: {self.threshold_var.get():.2f}"),
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        threshold_value_label.pack(anchor="w", padx=20, pady=(0, 10))
        
        # Update threshold label when slider changes
        def update_threshold_label(*args):
            threshold_value_label.configure(text=f"Value: {self.threshold_var.get():.2f}")
        self.threshold_var.trace("w", update_threshold_label)
        
        # Frame rate
        ctk.CTkLabel(
            camera_section,
            text="Frame Rate (FPS):",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.fps_var = ctk.StringVar(value="30")
        fps_menu = ctk.CTkOptionMenu(
            camera_section,
            values=["15", "24", "30", "60"],
            variable=self.fps_var,
            width=200
        )
        fps_menu.pack(anchor="w", padx=20, pady=(0, 10))
        
        # Notification Settings Section
        notification_section = self.create_section(settings_container, "Notification Settings")
        
        # Enable notifications
        self.notifications_enabled = ctk.BooleanVar(value=True)
        notification_checkbox = ctk.CTkCheckBox(
            notification_section,
            text="Enable Notifications",
            variable=self.notifications_enabled,
            font=ctk.CTkFont(size=14)
        )
        notification_checkbox.pack(anchor="w", padx=20, pady=10)
        
        # Alert threshold
        ctk.CTkLabel(
            notification_section,
            text="Alert Threshold (count):",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.alert_threshold_var = ctk.IntVar(value=100)
        alert_slider = ctk.CTkSlider(
            notification_section,
            from_=0,
            to=500,
            variable=self.alert_threshold_var,
            width=400
        )
        alert_slider.pack(fill="x", padx=20, pady=(0, 5))
        
        alert_value_label = ctk.CTkLabel(
            notification_section,
            textvariable=ctk.StringVar(value=f"Threshold: {self.alert_threshold_var.get()}"),
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        alert_value_label.pack(anchor="w", padx=20, pady=(0, 10))
        
        def update_alert_label(*args):
            alert_value_label.configure(text=f"Threshold: {self.alert_threshold_var.get()}")
        self.alert_threshold_var.trace("w", update_alert_label)
        
        # Data Storage Settings Section
        storage_section = self.create_section(settings_container, "Data Storage Settings")
        
        # Auto save
        self.auto_save = ctk.BooleanVar(value=True)
        auto_save_checkbox = ctk.CTkCheckBox(
            storage_section,
            text="Auto-save data",
            variable=self.auto_save,
            font=ctk.CTkFont(size=14)
        )
        auto_save_checkbox.pack(anchor="w", padx=20, pady=10)
        
        # Retention period
        ctk.CTkLabel(
            storage_section,
            text="Data Retention Period (days):",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.retention_var = ctk.IntVar(value=30)
        retention_slider = ctk.CTkSlider(
            storage_section,
            from_=1,
            to=365,
            variable=self.retention_var,
            width=400
        )
        retention_slider.pack(fill="x", padx=20, pady=(0, 5))
        
        retention_value_label = ctk.CTkLabel(
            storage_section,
            textvariable=ctk.StringVar(value=f"Days: {self.retention_var.get()}"),
            font=ctk.CTkFont(size=12),
            text_color="gray"
        )
        retention_value_label.pack(anchor="w", padx=20, pady=(0, 10))
        
        def update_retention_label(*args):
            retention_value_label.configure(text=f"Days: {self.retention_var.get()}")
        self.retention_var.trace("w", update_retention_label)
        
        # Export format
        ctk.CTkLabel(
            storage_section,
            text="Default Export Format:",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.export_format_var = ctk.StringVar(value="CSV")
        export_format_menu = ctk.CTkOptionMenu(
            storage_section,
            values=["CSV", "JSON", "Excel"],
            variable=self.export_format_var,
            width=200
        )
        export_format_menu.pack(anchor="w", padx=20, pady=(0, 10))
        
        # Appearance Settings Section
        appearance_section = self.create_section(settings_container, "Appearance Settings")
        
        # Theme
        ctk.CTkLabel(
            appearance_section,
            text="Theme:",
            font=ctk.CTkFont(size=14),
            anchor="w"
        ).pack(fill="x", padx=20, pady=(10, 5))
        
        self.theme_var = ctk.StringVar(value="Dark")
        theme_menu = ctk.CTkOptionMenu(
            appearance_section,
            values=["Light", "Dark"],
            variable=self.theme_var,
            width=200,
            command=self.change_theme
        )
        theme_menu.pack(anchor="w", padx=20, pady=(0, 10))
        
        # Save button
        button_frame = ctk.CTkFrame(self)
        button_frame.grid(row=2, column=0, sticky="ew", padx=10, pady=10)
        
        save_btn = ctk.CTkButton(
            button_frame,
            text="Save Settings",
            command=self.save_settings,
            height=50,
            font=ctk.CTkFont(size=16, weight="bold"),
            width=200
        )
        save_btn.pack(side="left", padx=10)
        
        reset_btn = ctk.CTkButton(
            button_frame,
            text="Reset to Defaults",
            command=self.reset_settings,
            height=50,
            font=ctk.CTkFont(size=16),
            width=200,
            fg_color="transparent",
            border_width=2
        )
        reset_btn.pack(side="left", padx=10)
    
    def create_section(self, parent, title):
        """Create a settings section with title"""
        section = ctk.CTkFrame(parent)
        section.pack(fill="x", padx=10, pady=10)
        
        section_title = ctk.CTkLabel(
            section,
            text=title,
            font=ctk.CTkFont(size=20, weight="bold"),
            anchor="w"
        )
        section_title.pack(fill="x", padx=20, pady=(15, 10))
        
        return section
    
    def change_theme(self, theme):
        """Change application theme"""
        ctk.set_appearance_mode(theme.lower())
        messagebox.showinfo("Theme Changed", f"Theme changed to {theme} mode")
    
    def save_settings(self):
        """Save current settings"""
        settings = {
            "sensitivity": self.sensitivity_var.get(),
            "threshold": self.threshold_var.get(),
            "fps": self.fps_var.get(),
            "notifications": self.notifications_enabled.get(),
            "alert_threshold": self.alert_threshold_var.get(),
            "auto_save": self.auto_save.get(),
            "retention": self.retention_var.get(),
            "export_format": self.export_format_var.get(),
            "theme": self.theme_var.get()
        }
        
        # In a real application, save to file or database
        messagebox.showinfo("Settings Saved", "Settings have been saved successfully!")
    
    def reset_settings(self):
        """Reset settings to default values"""
        self.sensitivity_var.set("Medium")
        self.threshold_var.set(0.5)
        self.fps_var.set("30")
        self.notifications_enabled.set(True)
        self.alert_threshold_var.set(100)
        self.auto_save.set(True)
        self.retention_var.set(30)
        self.export_format_var.set("CSV")
        self.theme_var.set("Dark")
        
        messagebox.showinfo("Settings Reset", "Settings have been reset to default values!")

