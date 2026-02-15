"""
Run the Travel Wellness Package Prediction System
"""

import subprocess
import sys
import os

def run_streamlit_app():
    """Run the Streamlit application"""
    
    # Get the current directory
    current_dir = os.path.dirname(os.path.abspath(__file__))
    
    print("=" * 60)
    print("🌍 Travel Wellness Package Prediction System")
    print("=" * 60)
    print()
    print("Starting Streamlit application...")
    print("The app will open at: http://localhost:8501")
    print()
    print("Press Ctrl+C to stop the server")
    print("-" * 60)
    print()
    
    # Run streamlit
    subprocess.run([sys.executable, "-m", "streamlit", "run", "app.py"], cwd=current_dir)

if __name__ == "__main__":
    run_streamlit_app()
