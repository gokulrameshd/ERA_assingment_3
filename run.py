#!/usr/bin/env python3
"""
Stock Analysis AI - Startup Script
Run this script to start the Flask application
"""

import os
import sys
from app import app

def check_environment():
    """Check if required environment variables are set"""
    required_vars = ['GEMINI_API_KEY']
    missing_vars = []
    
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print("❌ Missing required environment variables:")
        for var in missing_vars:
            print(f"   - {var}")
        print("\nPlease create a .env file with your API keys.")
        print("See README.md for setup instructions.")
        return False
    
    return True

def main():
    """Main startup function"""
    print("🚀 Starting Stock Analysis AI...")
    print("=" * 50)
    
    # Check environment variables
    if not check_environment():
        sys.exit(1)
    
    print("✅ Environment variables loaded successfully")
    print("🌐 Starting Flask server...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("=" * 50)
    
    # Start the Flask app
    app.run(debug=True, host='0.0.0.0', port=5000)

if __name__ == '__main__':
    main()
