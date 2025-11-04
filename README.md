# Object Tracker Desktop Application

A modern, beautiful desktop application for object tracking with multiple camera feeds, real-time counting, data export, and comprehensive settings.

## Features

- **Login Page**: Secure authentication with remember me functionality
- **Camera Feeds Page**: 
  - Multiple camera views (1-6 cameras)
  - Real-time in/out counts for each camera
  - Net count calculation
  - Live status indicators
- **Export Data Page**:
  - Filterable data table with date range and camera filters
  - Export to CSV functionality
  - Real-time data refresh
- **Settings Page**:
  - Camera detection settings
  - Notification preferences
  - Data storage configuration
  - Appearance/theme options

## Installation

1. Install Python 3.8 or higher

2. Install required packages:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

### Login Credentials
- **Username**: `admin`
- **Password**: `admin123`

Or use any credentials for demo purposes.

## Application Structure

- `main.py` - Main application entry point
- `login_page.py` - Login page with authentication
- `camera_feed_page.py` - Camera feeds and counting display
- `export_data_page.py` - Data export and viewing
- `settings_page.py` - Application settings

## Features in Detail

### Camera Feeds
- Configurable number of cameras (1-6)
- Each camera shows:
  - Live feed visualization
  - IN count (green)
  - OUT count (red)
  - NET count (blue)
- Real-time updates with simulated object detection

### Export Data
- View tracking data in a searchable table
- Filter by date range and camera
- Export data to CSV format
- Sample data generated for demonstration

### Settings
- **Camera Settings**: Detection sensitivity, threshold, frame rate
- **Notifications**: Enable/disable alerts, threshold configuration
- **Data Storage**: Auto-save, retention period, export format
- **Appearance**: Light/Dark theme selection

## Technology Stack

- **Python 3.8+**
- **CustomTkinter** - Modern UI framework
- **Pillow** - Image processing for camera feeds

## Notes

- This application uses simulated/mock data for demonstration purposes
- Camera feeds are generated programmatically
- All data is randomly generated for demo
- In a production environment, you would integrate with actual camera feeds and detection systems

## License

This project is for demonstration purposes.

