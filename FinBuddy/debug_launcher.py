import subprocess
import sys
import os
import time

def test_tool_launch():
    """Test individual tool launching"""
    
    # Test Excel Merger (simple GUI)
    tool_path = os.path.join(os.path.dirname(__file__), "excel-merger", "merge_excels.py")
    
    print(f"Testing: {tool_path}")
    print(f"File exists: {os.path.exists(tool_path)}")
    
    if os.path.exists(tool_path):
        print("Method 1: Normal launch")
        try:
            process = subprocess.Popen([sys.executable, tool_path], 
                                     cwd=os.path.dirname(tool_path))
            print(f"Process PID: {process.pid}")
            time.sleep(3)
            
            if process.poll() is None:
                print("✅ Process running")
            else:
                print(f"❌ Process ended with code: {process.returncode}")
        except Exception as e:
            print(f"❌ Error: {e}")
        
        print("\nMethod 2: With console")
        try:
            process2 = subprocess.Popen([sys.executable, tool_path], 
                                      cwd=os.path.dirname(tool_path),
                                      creationflags=subprocess.CREATE_NEW_CONSOLE)
            print(f"Process PID: {process2.pid}")
            time.sleep(3)
            
            if process2.poll() is None:
                print("✅ Process running with console")
            else:
                print(f"❌ Process ended with code: {process2.returncode}")
        except Exception as e:
            print(f"❌ Error: {e}")
            
        print("\nMethod 3: Direct execution")
        try:
            os.chdir(os.path.dirname(tool_path))
            os.system(f'start python "{os.path.basename(tool_path)}"')
            print("✅ Started with os.system")
        except Exception as e:
            print(f"❌ Error: {e}")

if __name__ == "__main__":
    test_tool_launch()