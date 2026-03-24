"""
main.py
-------
CLI entry point. Launches the Streamlit UI.
Run: python main.py
"""

import subprocess
import sys
import os


def main():
    ui_path = os.path.join(os.path.dirname(__file__), "ui", "app.py")
    print("🚀 Launching StartupOS...")
    print("📡 Opening at http://localhost:8501\n")
    subprocess.run([
        sys.executable, "-m", "streamlit", "run", ui_path,
        "--server.headless", "false",
        "--theme.base", "dark",
    ])


if __name__ == "__main__":
    main()