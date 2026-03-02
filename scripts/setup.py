#!/usr/bin/env python3
"""
Cross-platform setup script for Multimodal Document Intelligence
Works on Windows, macOS, and Linux
"""

import os
import sys
import subprocess
import platform
from pathlib import Path

def print_step(message, color="blue"):
    colors = {
        "red": "\033[91m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "blue": "\033[94m",
        "cyan": "\033[96m",
        "reset": "\033[0m"
    }
    
    # Windows doesn't support ANSI colors in cmd by default
    if platform.system() == "Windows":
        print(f"[{message}]")
    else:
        print(f"{colors.get(color, '')}{message}{colors['reset']}")

def run_command(command, shell=False):
    """Run a command and return success status"""
    try:
        subprocess.run(command, check=True, shell=shell)
        return True
    except subprocess.CalledProcessError:
        return False

def check_python_version():
    """Check if Python version is 3.10+"""
    print_step("📋 Checking Python version...", "cyan")
    
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 10):
        print_step(f"❌ Python 3.10+ required. Current: {version.major}.{version.minor}", "red")
        return False
    
    print_step(f"✅ Python version: {version.major}.{version.minor}.{version.micro}", "green")
    return True

def check_ollama():
    """Check if Ollama is installed"""
    print_step("📋 Checking Ollama installation...", "cyan")
    
    try:
        result = subprocess.run(["ollama", "--version"], 
                              capture_output=True, 
                              text=True)
        if result.returncode == 0:
            print_step("✅ Ollama is installed", "green")
            return True
    except FileNotFoundError:
        pass
    
    print_step("❌ Ollama not found", "red")
    print_step("   Install from: https://ollama.ai", "yellow")
    return False

def create_venv():
    """Create virtual environment"""
    print_step("\n📦 Creating virtual environment...", "cyan")
    
    if not run_command([sys.executable, "-m", "venv", "venv"]):
        print_step("❌ Failed to create virtual environment", "red")
        return False
    
    print_step("✅ Virtual environment created", "green")
    return True

def get_pip_command():
    """Get the correct pip command for the platform"""
    if platform.system() == "Windows":
        return os.path.join("venv", "Scripts", "pip.exe")
    else:
        return os.path.join("venv", "bin", "pip")

def install_dependencies():
    """Install Python dependencies"""
    pip_cmd = get_pip_command()
    
    # Upgrade pip
    print_step("\n📦 Upgrading pip...", "cyan")
    run_command([pip_cmd, "install", "--upgrade", "pip"])
    
    # Install backend dependencies
    print_step("\n📦 Installing backend dependencies...", "cyan")
    if not run_command([pip_cmd, "install", "-r", "backend/requirements.txt"]):
        print_step("❌ Failed to install backend dependencies", "red")
        return False
    
    # Install frontend dependencies
    print_step("\n📦 Installing frontend dependencies...", "cyan")
    if not run_command([pip_cmd, "install", "-r", "frontend/requirements.txt"]):
        print_step("❌ Failed to install frontend dependencies", "red")
        return False
    
    print_step("✅ Dependencies installed", "green")
    return True

def download_models():
    """Download Ollama models"""
    print_step("\n🤖 Downloading AI models (this may take a few minutes)...", "cyan")
    
    models = ["llama3.1:8b", "llava:latest"]
    
    for model in models:
        print_step(f"   Downloading {model}...", "yellow")
        if not run_command(["ollama", "pull", model]):
            print_step(f"⚠️  Warning: Failed to download {model}", "yellow")
            print_step("   You can download it later with: ollama pull " + model, "yellow")
        else:
            print_step(f"✅ Downloaded {model}", "green")

def create_env_file():
    """Create .env file from example"""
    print_step("\n📝 Setting up environment file...", "cyan")
    
    if not os.path.exists(".env"):
        if os.path.exists(".env.example"):
            import shutil
            shutil.copy(".env.example", ".env")
            print_step("✅ Created .env file", "green")
        else:
            print_step("⚠️  .env.example not found", "yellow")
    else:
        print_step("✅ .env file already exists", "green")

def main():
    print_step("🚀 Setting up Multimodal Document Intelligence", "green")
    print_step("=" * 60, "blue")
    
    # Change to project root directory
    script_dir = Path(__file__).parent
    project_root = script_dir.parent
    os.chdir(project_root)
    
    # Run setup steps
    if not check_python_version():
        sys.exit(1)
    
    if not check_ollama():
        print_step("\n⚠️  Setup will continue, but you need to install Ollama", "yellow")
    
    if not create_venv():
        sys.exit(1)
    
    if not install_dependencies():
        sys.exit(1)
    
    if check_ollama():
        download_models()
    
    create_env_file()
    
    # Print next steps
    print_step("\n" + "=" * 60, "blue")
    print_step("✅ Setup complete!", "green")
    print_step("\nNext steps:", "yellow")
    
    if platform.system() == "Windows":
        print_step("1. Run: .\\venv\\Scripts\\activate", "cyan")
        print_step("2. Run: python scripts\\run.py", "cyan")
        print_step("\nOr use PowerShell: .\\scripts\\run.ps1", "cyan")
    else:
        print_step("1. Run: source venv/bin/activate", "cyan")
        print_step("2. Run: python scripts/run.py", "cyan")
        print_step("\nOr use bash: ./scripts/run.sh", "cyan")

if __name__ == "__main__":
    main()