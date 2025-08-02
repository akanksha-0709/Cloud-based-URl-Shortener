"""
Application runner script for the URL Shortener
"""
import os
from app import app

if __name__ == "__main__":
    # Get port from environment variable or default to 5000
    port = int(os.environ.get('PORT', 5000))
    
    # Run the application
    app.run(
        host='0.0.0.0',  # Allow external connections
        port=port,
        debug=os.environ.get('FLASK_ENV') == 'development'
    )
