#!/usr/bin/env python3
"""
Comprehensive test script to verify all paths are working correctly
"""
import os
import sys
from path_manager import path_manager

def test_path_manager():
    """Test the path manager functionality"""
    print("=" * 70)
    print("IPO Manager - Comprehensive Path Testing")
    print("=" * 70)
    
    # Test script directory
    script_dir = path_manager.get_script_directory()
    print(f"✓ Script Directory: {script_dir}")
    print(f"  Exists: {os.path.exists(script_dir)}")
    print(f"  Writable: {os.access(script_dir, os.W_OK) if os.path.exists(script_dir) else 'N/A'}")
    
    # Test database path
    db_path = path_manager.get_database_path()
    print(f"✓ Database Path: {db_path}")
    print(f"  Exists: {os.path.exists(db_path)}")
    print(f"  Writable: {os.access(os.path.dirname(db_path), os.W_OK) if os.path.exists(os.path.dirname(db_path)) else 'N/A'}")
    
    # Test export folder
    export_folder = path_manager.get_exports_dir()
    print(f"✓ Export Folder: {export_folder}")
    print(f"  Exists: {os.path.exists(export_folder)}")
    print(f"  Writable: {os.access(export_folder, os.W_OK) if os.path.exists(export_folder) else 'N/A'}")
    
    # Test template folder
    template_folder = path_manager.get_templates_dir()
    print(f"✓ Template Folder: {template_folder}")
    print(f"  Exists: {os.path.exists(template_folder)}")
    print(f"  Readable: {os.access(template_folder, os.R_OK) if os.path.exists(template_folder) else 'N/A'}")
    
    # Test directory creation
    test_dir = os.path.join(script_dir, 'test_directory')
    print(f"✓ Test Directory Creation: {test_dir}")
    if path_manager.ensure_directory_exists(test_dir):
        print("  ✓ Directory created successfully")
        # Clean up
        try:
            os.rmdir(test_dir)
            print("  ✓ Test directory cleaned up")
        except:
            print("  ⚠ Could not clean up test directory")
    else:
        print("  ✗ Failed to create directory")
    
    # Test safe filename
    test_filenames = [
        "Normal File Name.xlsx",
        "File/With\\Invalid:Chars<>.xlsx",
        "File|With?*InvalidChars.xlsx",
        "File with spaces and special chars!@#$%.xlsx"
    ]
    print(f"✓ Safe Filename Testing:")
    for filename in test_filenames:
        safe_name = path_manager.get_safe_filename(filename)
        print(f"  '{filename}' -> '{safe_name}'")
    
    # Test path validation
    print(f"✓ Path Validation:")
    test_paths = [script_dir, export_folder, template_folder, db_path]
    for path in test_paths:
        is_valid = path_manager.validate_path(path)
        print(f"  {path}: {'✓ Valid' if is_valid else '✗ Invalid'}")
    
    # Test export path generation
    print(f"✓ Export Path Generation:")
    test_files = ["test1.xlsx", "test2.csv", "test3.pdf"]
    for filename in test_files:
        export_path = path_manager.get_export_path(filename)
        print(f"  {filename} -> {export_path}")
    
    # Test template path generation
    print(f"✓ Template Path Generation:")
    template_files = ["index.html", "dashboard.html", "reports.html"]
    for filename in template_files:
        template_path = path_manager.get_template_path(filename)
        print(f"  {filename} -> {template_path}")
    
    print("=" * 70)
    print("Path testing completed!")
    print("=" * 70)

def test_imports():
    """Test that all modules can be imported correctly"""
    print("\n" + "=" * 70)
    print("Testing Module Imports")
    print("=" * 70)
    
    modules_to_test = [
        'database',
        'simple_export', 
        'excel_export',
        'ipo_api',
        'app',
        'main'
    ]
    
    for module_name in modules_to_test:
        try:
            __import__(module_name)
            print(f"✓ {module_name} - Import successful")
        except ImportError as e:
            print(f"✗ {module_name} - Import failed: {e}")
        except Exception as e:
            print(f"⚠ {module_name} - Import warning: {e}")

def test_database_connection():
    """Test database connection"""
    print("\n" + "=" * 70)
    print("Testing Database Connection")
    print("=" * 70)
    
    try:
        from database import Database
        db = Database()
        conn = db.get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = cursor.fetchall()
        conn.close()
        print(f"✓ Database connection successful")
        print(f"  Tables found: {[table[0] for table in tables]}")
    except Exception as e:
        print(f"✗ Database connection failed: {e}")

def test_export_functionality():
    """Test export functionality"""
    print("\n" + "=" * 70)
    print("Testing Export Functionality")
    print("=" * 70)
    
    try:
        from database import Database
        from simple_export import SimpleExporter
        
        db = Database()
        exporter = SimpleExporter(db)
        
        print(f"✓ SimpleExporter initialized")
        print(f"  Export folder: {exporter.export_folder}")
        print(f"  Export folder exists: {os.path.exists(exporter.export_folder)}")
        
        # Test export path generation
        test_filename = "test_export.csv"
        export_path = exporter.get_export_path(test_filename)
        print(f"  Test export path: {export_path}")
        
    except Exception as e:
        print(f"✗ Export functionality test failed: {e}")

if __name__ == "__main__":
    test_path_manager()
    test_imports()
    test_database_connection()
    test_export_functionality()
    
    print("\n" + "=" * 70)
    print("All tests completed!")
    print("=" * 70)

