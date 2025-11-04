import customtkinter as ctk
from customtkinter import CTkImage
from PIL import Image, ImageDraw, ImageFont
import random
import time

class CameraFeedPage(ctk.CTkFrame):
    def __init__(self, parent):
        super().__init__(parent)
        
        # Use pack layout for better control
        # Page title with better styling and minimal padding
        title_frame = ctk.CTkFrame(self, corner_radius=10)
        title_frame.pack(fill="x", padx=10, pady=(10, 3))
        
        title_label = ctk.CTkLabel(
            title_frame,
            text="Camera Feeds",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        title_label.pack(side="left", padx=30, pady=15)
        
        # Camera count selector with better styling - minimal gap
        count_frame = ctk.CTkFrame(self, corner_radius=10)
        count_frame.pack(fill="x", padx=10, pady=(0, 3))
        
        label_container = ctk.CTkFrame(count_frame, fg_color="transparent")
        label_container.pack(side="left", padx=25, pady=10)
        
        ctk.CTkLabel(
            label_container,
            text="Number of Cameras:",
            font=ctk.CTkFont(size=15, weight="bold")
        ).pack(side="left", padx=(0, 15))
        
        self.camera_count_var = ctk.StringVar(value="4")
        camera_count_menu = ctk.CTkOptionMenu(
            label_container,
            values=["1", "2", "3", "4", "6"],
            variable=self.camera_count_var,
            command=self.update_camera_count,
            width=120,
            height=35,
            corner_radius=8,
            font=ctk.CTkFont(size=14)
        )
        camera_count_menu.pack(side="left")
        
        # Camera feeds container - no gap, starts immediately
        self.camera_container = ctk.CTkScrollableFrame(self)
        self.camera_container.pack(fill="both", expand=True, padx=10, pady=(0, 10))
        self.camera_container.grid_columnconfigure(0, weight=1)
        self.camera_container.grid_columnconfigure(1, weight=1)
        
        # Initialize cameras
        self.cameras = []
        self.running = True
        self.update_camera_count()
        
        # Start updating camera feeds
        self.update_feeds()
        
    def update_camera_count(self, *args):
        """Update the number of camera feeds"""
        count = int(self.camera_count_var.get())
        
        # Clear existing cameras
        for camera in self.cameras:
            camera.destroy()
        self.cameras.clear()
        
        # Create new cameras
        for i in range(count):
            camera = CameraWidget(self.camera_container, camera_id=i+1)
            self.cameras.append(camera)
            
            # Position in grid
            row = i // 2
            col = i % 2
            camera.grid(row=row, column=col, padx=10, pady=5, sticky="nsew")
        
        # Configure grid rows - no weight to prevent expansion
        for i in range((count + 1) // 2):
            self.camera_container.grid_rowconfigure(i, weight=0)
    
    def update_feeds(self):
        """Continuously update camera feeds"""
        if self.running:
            for camera in self.cameras:
                camera.update_feed()
            self.after(100, self.update_feeds)  # Update every 100ms
    
    def destroy(self):
        """Clean up when page is destroyed"""
        self.running = False
        super().destroy()


class CameraWidget(ctk.CTkFrame):
    def __init__(self, parent, camera_id):
        super().__init__(parent, width=500, height=420, corner_radius=15)
        self.camera_id = camera_id
        self.grid_propagate(False)
        
        # Initialize counters
        self.in_count = random.randint(0, 50)
        self.out_count = random.randint(0, 50)
        
        # Camera header with better styling
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.pack(fill="x", padx=15, pady=(15, 8))
        
        camera_label = ctk.CTkLabel(
            header,
            text=f"Camera {camera_id}",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        camera_label.pack(side="left", padx=5)
        
        status_label = ctk.CTkLabel(
            header,
            text="● Active",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="#4ade80"
        )
        status_label.pack(side="right", padx=5)
        
        # Camera feed display with border
        feed_container = ctk.CTkFrame(self, corner_radius=10)
        feed_container.pack(padx=15, pady=(0, 10))
        
        self.feed_label = ctk.CTkLabel(
            feed_container,
            text="",
            width=480,
            height=280
        )
        self.feed_label.pack(padx=2, pady=2)
        
        # Statistics frame with better styling
        stats_frame = ctk.CTkFrame(self, corner_radius=12)
        stats_frame.pack(fill="x", padx=15, pady=(0, 15))
        
        # In count with better styling
        in_frame = ctk.CTkFrame(stats_frame, fg_color="transparent")
        in_frame.pack(side="left", fill="both", expand=True, padx=8, pady=15)
        
        ctk.CTkLabel(
            in_frame,
            text="IN",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="gray"
        ).pack(pady=(0, 5))
        
        self.in_label = ctk.CTkLabel(
            in_frame,
            text=str(self.in_count),
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#4ade80"
        )
        self.in_label.pack()
        
        # Out count with better styling
        out_frame = ctk.CTkFrame(stats_frame, fg_color="transparent")
        out_frame.pack(side="left", fill="both", expand=True, padx=8, pady=15)
        
        ctk.CTkLabel(
            out_frame,
            text="OUT",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="gray"
        ).pack(pady=(0, 5))
        
        self.out_label = ctk.CTkLabel(
            out_frame,
            text=str(self.out_count),
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#f87171"
        )
        self.out_label.pack()
        
        # Net count with better styling
        net_frame = ctk.CTkFrame(stats_frame, fg_color="transparent")
        net_frame.pack(side="left", fill="both", expand=True, padx=8, pady=15)
        
        ctk.CTkLabel(
            net_frame,
            text="NET",
            font=ctk.CTkFont(size=13, weight="bold"),
            text_color="gray"
        ).pack(pady=(0, 5))
        
        self.net_label = ctk.CTkLabel(
            net_frame,
            text=str(self.in_count - self.out_count),
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#60a5fa"
        )
        self.net_label.pack()
        
        # Generate initial feed
        self.update_feed()
    
    def update_feed(self):
        """Update camera feed image"""
        # Create a mock camera feed image
        img = Image.new('RGB', (480, 280), color='#1a1a1a')
        draw = ImageDraw.Draw(img)
        
        # Draw some mock content
        # Background pattern
        for i in range(0, 480, 20):
            draw.line([(i, 0), (i, 280)], fill='#2a2a2a', width=1)
        for i in range(0, 280, 20):
            draw.line([(0, i), (480, i)], fill='#2a2a2a', width=1)
        
        # Draw some moving elements (simulate activity)
        t = int(time.time() * 2) % 100
        
        # Draw some "objects"
        for i in range(3):
            x = (t * 3 + i * 50) % 480
            y = 100 + i * 50
            draw.ellipse([x-15, y-15, x+15, y+15], fill='#3b82f6', outline='#60a5fa')
        
        # Draw camera ID
        try:
            font = ImageFont.truetype("arial.ttf", 24)
        except:
            font = ImageFont.load_default()
        
        draw.text((10, 10), f"Camera {self.camera_id}", fill='white', font=font)
        draw.text((10, 250), "LIVE", fill='#ef4444', font=font)
        
        # Convert to CTkImage
        img_tk = CTkImage(light_image=img, dark_image=img, size=(480, 280))
        self.feed_label.configure(image=img_tk)
        
        # Randomly update counts (simulate detection)
        if random.random() < 0.05:  # 5% chance per update
            if random.random() < 0.5:
                self.in_count += 1
            else:
                self.out_count += 1
            
            self.in_label.configure(text=str(self.in_count))
            self.out_label.configure(text=str(self.out_count))
            self.net_label.configure(text=str(self.in_count - self.out_count))

