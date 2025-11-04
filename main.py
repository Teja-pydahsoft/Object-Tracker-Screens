import customtkinter as ctk
from login_page import LoginPage
from camera_feed_page import CameraFeedPage
from export_data_page import ExportDataPage
from settings_page import SettingsPage

class ObjectTrackerApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title("Object Tracker System")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Set appearance mode and color theme
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        # Initialize login page
        self.login_page = LoginPage(self, on_login_success=self.show_main_app)
        self.login_page.pack(fill="both", expand=True)
        
        # Main app container (hidden initially)
        self.main_container = None
        self.current_page = None
        
    def show_main_app(self):
        """Show main application after successful login"""
        self.login_page.pack_forget()
        
        # Create main container
        self.main_container = ctk.CTkFrame(self)
        self.main_container.pack(fill="both", expand=True)
        
        # Create sidebar navigation
        self.create_sidebar()
        
        # Create content area
        self.content_area = ctk.CTkFrame(self.main_container)
        self.content_area.pack(side="right", fill="both", expand=True, padx=10, pady=10)
        
        # Show camera feed page by default
        self.show_page("camera")
        
    def create_sidebar(self):
        """Create sidebar navigation menu"""
        sidebar = ctk.CTkFrame(self.main_container, width=200)
        sidebar.pack(side="left", fill="y", padx=10, pady=10)
        sidebar.pack_propagate(False)
        
        # Logo/Title
        title_label = ctk.CTkLabel(
            sidebar, 
            text="Object Tracker",
            font=ctk.CTkFont(size=24, weight="bold")
        )
        title_label.pack(pady=(20, 30))
        
        # Navigation buttons
        nav_buttons = [
            ("Camera Feeds", "camera"),
            ("Export Data", "export"),
            ("Settings", "settings"),
        ]
        
        self.nav_buttons = {}
        for text, page_name in nav_buttons:
            btn = ctk.CTkButton(
                sidebar,
                text=text,
                command=lambda p=page_name: self.show_page(p),
                height=40,
                font=ctk.CTkFont(size=14),
                corner_radius=10
            )
            btn.pack(fill="x", padx=10, pady=5)
            self.nav_buttons[page_name] = btn
        
        # Logout button
        logout_btn = ctk.CTkButton(
            sidebar,
            text="Logout",
            command=self.logout,
            height=40,
            font=ctk.CTkFont(size=14),
            corner_radius=10,
            fg_color="transparent",
            border_width=2,
            border_color="#ff4444",
            text_color="#ff4444"
        )
        logout_btn.pack(side="bottom", fill="x", padx=10, pady=20)
        
    def show_page(self, page_name):
        """Show selected page"""
        # Hide current page
        if self.current_page:
            self.current_page.pack_forget()
        
        # Highlight active button
        for name, btn in self.nav_buttons.items():
            if name == page_name:
                btn.configure(fg_color=("#3b8ed0", "#1f6aa5"))
            else:
                btn.configure(fg_color=("gray75", "gray25"))
        
        # Show selected page
        if page_name == "camera":
            self.current_page = CameraFeedPage(self.content_area)
        elif page_name == "export":
            self.current_page = ExportDataPage(self.content_area)
        elif page_name == "settings":
            self.current_page = SettingsPage(self.content_area)
        
        self.current_page.pack(fill="both", expand=True)
        
    def logout(self):
        """Logout and return to login page"""
        if self.main_container:
            self.main_container.pack_forget()
        self.main_container = None
        self.current_page = None
        self.login_page.pack(fill="both", expand=True)

if __name__ == "__main__":
    app = ObjectTrackerApp()
    app.mainloop()

