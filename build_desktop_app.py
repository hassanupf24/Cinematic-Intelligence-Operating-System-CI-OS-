import os
import subprocess
import platform

print("📦 CI-OS Desktop Packager (Pywebview + PyInstaller)")
print("==================================================")

# To achieve a true Offline-First local desktop app, we wrap the 
# FastAPI backend and Streamlit frontend inside a local webview window.

WRAPPER_CODE = """import webview
import threading
import subprocess
import time
import sys
import os

def start_backend():
    print("Starting CI-OS Backend...")
    # Adjust path depending on compiled context
    subprocess.Popen([sys.executable, "-m", "uvicorn", "main:app", "--port", "8000"], cwd="ci-os-backend")

def start_frontend():
    print("Starting CI-OS Frontend...")
    subprocess.Popen([sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true"], cwd="ci-os-frontend")

if __name__ == '__main__':
    backend_thread = threading.Thread(target=start_backend)
    backend_thread.daemon = True
    backend_thread.start()
    
    frontend_thread = threading.Thread(target=start_frontend)
    frontend_thread.daemon = True
    frontend_thread.start()
    
    # Wait for servers to spin up locally
    time.sleep(5)
    
    # Launch Native Desktop GUI Window pointing to the local Streamlit port
    webview.create_window('CI-OS: Cinematic Intelligence Operating System', 'http://localhost:8501', width=1280, height=800)
    webview.start()
"""

def generate_packaging_files():
    print("1. Generating desktop launcher (ci_os_desktop_launcher.py)...")
    with open("ci_os_desktop_launcher.py", "w") as f:
        f.write(WRAPPER_CODE)
        
    print("\n2. To compile the system into a single offline executable, run:")
    print("   pip install pywebview pyinstaller")
    if platform.system() == "Windows":
        print("   pyinstaller --noconsole --onefile ci_os_desktop_launcher.py")
    else:
        print("   pyinstaller --windowed --onefile ci_os_desktop_launcher.py")

if __name__ == "__main__":
    generate_packaging_files()
    print("\n✅ Packaging scaffolding complete.")
    print("Run `python build_desktop_app.py` to generate the launcher script.")
