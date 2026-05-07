"""
Path Manager for IPO Manager Application
Handles all path-related operations with proper error handling
"""
import os
import sys

class PathManager:
    def __init__(self):
        # Get the absolute path of the current script directory
        self.script_dir = os.path.dirname(os.path.abspath(__file__))
        self.ensure_directories()
    
    def ensure_directories(self):
        """Ensure all required directories exist"""
        directories = [
            self.get_exports_dir(),
            self.get_templates_dir(),
            self.get_database_dir()
        ]
        
        for directory in directories:
            try:
                if not os.path.exists(directory):
                    os.makedirs(directory)
                    print(f"Created directory: {directory}")
            except Exception as e:
                print(f"Warning: Could not create directory {directory}: {e}")
    
    def get_script_directory(self):
        """Get the absolute path of the script directory"""
        return self.script_dir
    
    def get_database_path(self, db_name="ipo_manager.db"):
        """Get the absolute path for the database file"""
        return os.path.join(self.script_dir, db_name)
    
    def get_exports_dir(self):
        """Get the absolute path for the exports directory"""
        return os.path.join(self.script_dir, 'exports')
    
    def get_templates_dir(self):
        """Get the absolute path for the templates directory"""
        return os.path.join(self.script_dir, 'templates')
    
    def get_database_dir(self):
        """Get the absolute path for the database directory (same as script dir)"""
        return self.script_dir
    
    def get_export_path(self, filename):
        """Get the full path for an export file"""
        return os.path.join(self.get_exports_dir(), filename)
    
    def get_template_path(self, filename):
        """Get the full path for a template file"""
        return os.path.join(self.get_templates_dir(), filename)
    
    def ensure_directory_exists(self, directory_path):
        """Ensure a directory exists, create it if it doesn't"""
        try:
            if not os.path.exists(directory_path):
                os.makedirs(directory_path)
            return True
        except Exception as e:
            print(f"Error creating directory {directory_path}: {e}")
            return False
    
    def get_safe_filename(self, filename):
        """Get a safe filename by removing invalid characters"""
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        return filename
    
    def validate_path(self, path):
        """Validate if a path exists and is accessible"""
        try:
            return os.path.exists(path) and os.access(path, os.R_OK)
        except Exception:
            return False
    
    def get_relative_path(self, target_path, from_path=None):
        """Get relative path from one location to another"""
        if from_path is None:
            from_path = self.script_dir
        try:
            return os.path.relpath(target_path, from_path)
        except Exception:
            return target_path

# Global path manager instance
path_manager = PathManager()

