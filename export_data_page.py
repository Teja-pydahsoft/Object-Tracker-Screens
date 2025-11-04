import customtkinter as ctk
from tkinter import filedialog, messagebox
import csv
from datetime import datetime, timedelta
import random

class ExportDataPage(ctk.CTkFrame):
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
            text="Export Data",
            font=ctk.CTkFont(size=28, weight="bold")
        )
        title_label.pack(side="left", padx=20, pady=15)
        
        # Controls frame
        controls_frame = ctk.CTkFrame(self)
        controls_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=5)
        
        # Date range selector
        ctk.CTkLabel(
            controls_frame,
            text="Date Range:",
            font=ctk.CTkFont(size=14)
        ).pack(side="left", padx=10)
        
        self.start_date_entry = ctk.CTkEntry(
            controls_frame,
            placeholder_text="Start Date (YYYY-MM-DD)",
            width=150
        )
        self.start_date_entry.pack(side="left", padx=5)
        
        ctk.CTkLabel(
            controls_frame,
            text="to",
            font=ctk.CTkFont(size=14)
        ).pack(side="left", padx=5)
        
        self.end_date_entry = ctk.CTkEntry(
            controls_frame,
            placeholder_text="End Date (YYYY-MM-DD)",
            width=150
        )
        self.end_date_entry.pack(side="left", padx=5)
        
        # Camera filter
        ctk.CTkLabel(
            controls_frame,
            text="Camera:",
            font=ctk.CTkFont(size=14)
        ).pack(side="left", padx=(20, 5))
        
        self.camera_filter_var = ctk.StringVar(value="All")
        camera_menu = ctk.CTkOptionMenu(
            controls_frame,
            values=["All", "Camera 1", "Camera 2", "Camera 3", "Camera 4"],
            variable=self.camera_filter_var,
            width=120
        )
        camera_menu.pack(side="left", padx=5)
        
        # Refresh button
        refresh_btn = ctk.CTkButton(
            controls_frame,
            text="Refresh",
            command=self.refresh_data,
            width=100
        )
        refresh_btn.pack(side="left", padx=10)
        
        # Export button
        export_btn = ctk.CTkButton(
            controls_frame,
            text="Export to CSV",
            command=self.export_to_csv,
            width=120,
            fg_color="#22c55e",
            hover_color="#16a34a"
        )
        export_btn.pack(side="left", padx=10)
        
        # Data table
        table_frame = ctk.CTkFrame(self)
        table_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=10)
        table_frame.grid_columnconfigure(0, weight=1)
        table_frame.grid_rowconfigure(1, weight=1)
        
        # Table header
        header_frame = ctk.CTkFrame(table_frame)
        header_frame.grid(row=0, column=0, sticky="ew", padx=10, pady=(10, 5))
        
        headers = ["Date/Time", "Camera", "Type", "Count", "Total IN", "Total OUT"]
        header_widths = [180, 100, 80, 100, 120, 120]
        
        for i, (header, width) in enumerate(zip(headers, header_widths)):
            label = ctk.CTkLabel(
                header_frame,
                text=header,
                font=ctk.CTkFont(size=14, weight="bold"),
                width=width
            )
            label.grid(row=0, column=i, padx=2)
        
        # Scrollable table content
        self.table_scroll = ctk.CTkScrollableFrame(table_frame)
        self.table_scroll.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))
        
        # Generate sample data
        self.data = []
        self.generate_sample_data()
        self.display_data()
        
    def generate_sample_data(self):
        """Generate sample data for display"""
        self.data = []
        end_date = datetime.now()
        start_date = end_date - timedelta(days=7)
        
        cameras = ["Camera 1", "Camera 2", "Camera 3", "Camera 4"]
        types = ["IN", "OUT"]
        
        current_date = start_date
        while current_date <= end_date:
            for camera in cameras:
                for _ in range(random.randint(2, 8)):
                    dt = current_date + timedelta(
                        hours=random.randint(0, 23),
                        minutes=random.randint(0, 59)
                    )
                    event_type = random.choice(types)
                    count = random.randint(1, 5)
                    
                    # Calculate totals
                    total_in = random.randint(10, 200)
                    total_out = random.randint(5, 180)
                    
                    self.data.append({
                        "datetime": dt,
                        "camera": camera,
                        "type": event_type,
                        "count": count,
                        "total_in": total_in,
                        "total_out": total_out
                    })
            
            current_date += timedelta(days=1)
        
        # Sort by datetime
        self.data.sort(key=lambda x: x["datetime"], reverse=True)
    
    def display_data(self):
        """Display data in table"""
        # Clear existing rows
        for widget in self.table_scroll.winfo_children():
            widget.destroy()
        
        # Filter data
        filtered_data = self.data
        if self.camera_filter_var.get() != "All":
            filtered_data = [d for d in filtered_data if d["camera"] == self.camera_filter_var.get()]
        
        # Display rows
        for i, row_data in enumerate(filtered_data[:100]):  # Limit to 100 rows for performance
            row_frame = ctk.CTkFrame(self.table_scroll)
            row_frame.grid(row=i, column=0, sticky="ew", padx=2, pady=2)
            
            # Configure row frame columns
            for j in range(6):
                row_frame.grid_columnconfigure(j, weight=1)
            
            # Date/Time
            dt_str = row_data["datetime"].strftime("%Y-%m-%d %H:%M:%S")
            ctk.CTkLabel(
                row_frame,
                text=dt_str,
                font=ctk.CTkFont(size=12),
                width=180,
                anchor="w"
            ).grid(row=0, column=0, padx=5, pady=5, sticky="w")
            
            # Camera
            ctk.CTkLabel(
                row_frame,
                text=row_data["camera"],
                font=ctk.CTkFont(size=12),
                width=100
            ).grid(row=0, column=1, padx=5, pady=5)
            
            # Type
            type_color = "#4ade80" if row_data["type"] == "IN" else "#f87171"
            ctk.CTkLabel(
                row_frame,
                text=row_data["type"],
                font=ctk.CTkFont(size=12, weight="bold"),
                text_color=type_color,
                width=80
            ).grid(row=0, column=2, padx=5, pady=5)
            
            # Count
            ctk.CTkLabel(
                row_frame,
                text=str(row_data["count"]),
                font=ctk.CTkFont(size=12),
                width=100
            ).grid(row=0, column=3, padx=5, pady=5)
            
            # Total IN
            ctk.CTkLabel(
                row_frame,
                text=str(row_data["total_in"]),
                font=ctk.CTkFont(size=12),
                text_color="#4ade80",
                width=120
            ).grid(row=0, column=4, padx=5, pady=5)
            
            # Total OUT
            ctk.CTkLabel(
                row_frame,
                text=str(row_data["total_out"]),
                font=ctk.CTkFont(size=12),
                text_color="#f87171",
                width=120
            ).grid(row=0, column=5, padx=5, pady=5)
    
    def refresh_data(self):
        """Refresh data display"""
        self.generate_sample_data()
        self.display_data()
        messagebox.showinfo("Success", "Data refreshed successfully!")
    
    def export_to_csv(self):
        """Export data to CSV file"""
        if not self.data:
            messagebox.showwarning("Warning", "No data to export!")
            return
        
        # Ask for file location
        filename = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
        )
        
        if filename:
            try:
                with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
                    fieldnames = ["Date/Time", "Camera", "Type", "Count", "Total IN", "Total OUT"]
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                    
                    writer.writeheader()
                    for row in self.data:
                        writer.writerow({
                            "Date/Time": row["datetime"].strftime("%Y-%m-%d %H:%M:%S"),
                            "Camera": row["camera"],
                            "Type": row["type"],
                            "Count": row["count"],
                            "Total IN": row["total_in"],
                            "Total OUT": row["total_out"]
                        })
                
                messagebox.showinfo("Success", f"Data exported successfully to {filename}!")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to export data: {str(e)}")

