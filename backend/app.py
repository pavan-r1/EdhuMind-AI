"""
EduMind AI Backend - Entry point
"""

import os
import sys
from app import create_app
from dotenv import load_dotenv

load_dotenv()

if __name__ == '__main__':
    app = create_app()
    port = int(os.getenv('SERVER_PORT', 5000))
    host = os.getenv('SERVER_HOST', '0.0.0.0')
    
    print(f"Starting EduMind AI Backend on {host}:{port}")
    app.run(debug=True, host=host, port=port)
