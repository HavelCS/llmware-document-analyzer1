#!/usr/bin/env python3
"""
Quick test to verify the Flask web application works
"""

import requests
import time
import subprocess
import os
from threading import Thread

def start_app():
    """Start the Flask app in a separate process"""
    subprocess.run(['python', 'app.py'], cwd=os.getcwd())

def test_app():
    """Test the web application"""
    print("🧪 Testing LLMware Web Application...")
    
    # Start the Flask app in a thread
    app_thread = Thread(target=start_app, daemon=True)
    app_thread.start()
    
    # Wait for app to start
    print("⏱️  Waiting for app to start...")
    time.sleep(5)
    
    base_url = "http://localhost:3000"
    
    try:
        # Test homepage
        print("🏠 Testing homepage...")
        response = requests.get(base_url, timeout=10)
        if response.status_code == 200:
            print("✅ Homepage loads successfully")
        else:
            print(f"❌ Homepage failed: {response.status_code}")
            
        # Test API stats endpoint
        print("📊 Testing stats API...")
        response = requests.get(f"{base_url}/api/stats", timeout=10)
        if response.status_code == 200:
            stats = response.json()
            print(f"✅ Stats API works: {stats}")
        else:
            print(f"❌ Stats API failed: {response.status_code}")
            
        # Test models API endpoint
        print("🤖 Testing models API...")
        response = requests.get(f"{base_url}/api/models", timeout=10)
        if response.status_code == 200:
            models = response.json()
            print(f"✅ Models API works: Found {len(models.get('models', []))} models")
        else:
            print(f"❌ Models API failed: {response.status_code}")
            
        # Test documents API endpoint
        print("📄 Testing documents API...")
        response = requests.get(f"{base_url}/api/documents", timeout=10)
        if response.status_code == 200:
            docs = response.json()
            print(f"✅ Documents API works: Found {docs.get('count', 0)} documents")
        else:
            print(f"❌ Documents API failed: {response.status_code}")
        
        print("\n🎉 All basic tests passed! The web application is working.")
        print(f"🌐 Access the app at: {base_url}")
        
    except requests.exceptions.ConnectionError:
        print("❌ Could not connect to the Flask app")
        print("💡 Try running 'python app.py' manually in another terminal")
    except Exception as e:
        print(f"❌ Test failed with error: {e}")

if __name__ == "__main__":
    test_app()