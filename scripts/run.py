#!/usr/bin/env python3
"""
Cross-platform run script for Multimodal Document Intelligence
"""

import os
import sys
import subprocess
import platform
import time
import signal
from pathlib import Path

def print_msg(message, prefix="ℹ️"):
    print(f"{prefix} {message}")

def check_ollama():
    """Check if Ollama is accessible"""
    try:
        import urllib.request
        urllib.request.urlopen("http://localhost:11434/api/tags", timeout=2)
        return True
    except:
        return False

def get_python_command():
    """Get the correct Python command for the platform"""
    if platform.system() == "Windows":
        return os.path.join("venv", "Scripts", "python.exe")
    else:
        return os.path.join("venv", "bin", "python")

def main():
    print_msg("Starting Multimodal Document Intelligence", "🚀")
    
    # Check virtual environment
    venv_path = Path("venv")
    if not venv_path.exists():
        print_msg("Virtual environment not found. Run setup script first.", "❌")
        sys.exit(1)
    
    # Check Ollama
    if not check_ollama():
        print_msg("Ollama might not be running. Make sure it's started.", "⚠️")
        print_msg("Visit http://localhost:11434 in your browser to check", "ℹ️")
    
    python_cmd = get_python_command()
    
    # Start backend
    print_msg("Starting backend server...", "🔧")
    backend_process = subprocess.Popen(
        [python_cmd, "-m", "uvicorn", "app.main:app", "--reload", "--port", "8000"],
        cwd="backend"
    )
    
    # Wait for backend to start
    print_msg("Waiting for backend to start...", "⏳")
    time.sleep(5)
    
    # Start frontend
    print_msg("Starting frontend...", "🎨")
    print_msg("Frontend will open at http://localhost:8501", "📝")
    print_msg("Press Ctrl+C to stop all services", "⚠️")
    print("=" * 60)
    
    try:
        frontend_process = subprocess.Popen(
            [python_cmd, "-m", "streamlit", "run", "app.py", "--server.port", "8501"],
            cwd="frontend"
        )
        
        # Wait for frontend process
        frontend_process.wait()
        
    except KeyboardInterrupt:
        print_msg("\nStopping services...", "🛑")
    finally:
        # Cleanup
        backend_process.terminate()
        try:
            backend_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            backend_process.kill()
        
        print_msg("Services stopped", "✅")

if __name__ == "__main__":
    main()