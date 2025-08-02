import os
import string
import random
import json
from flask import Flask, request, redirect, render_template, flash, url_for, jsonify
import hashlib
import validators
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'url-shortener-secret-key-2025'

# Base URL for shortened links
base_url = 'http://localhost:5000'

# In-memory storage for URL mappings (you can also use JSON file)
url_mappings = {}

# File to persist data
DATA_FILE = 'url_data.json'

# Load existing data if file exists
def load_data():
    global url_mappings
    try:
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, 'r') as f:
                url_mappings = json.load(f)
            print(f"✅ Loaded {len(url_mappings)} URL mappings from storage!")
        else:
            print("✅ Starting with fresh URL storage!")
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        url_mappings = {}

# Save data to file
def save_data():
    try:
        with open(DATA_FILE, 'w') as f:
            json.dump(url_mappings, f, indent=2)
    except Exception as e:
        print(f"❌ Error saving data: {e}")

# Initialize data
load_data()

def generate_short_code(length=6):
    """Generate a random short code for URLs"""
    characters = string.ascii_letters + string.digits
    return ''.join(random.choice(characters) for _ in range(length))

def is_valid_url(url):
    """Validate URL format"""
    return validators.url(url)


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/shorten', methods=['POST'])
def shorten():
    try:
        long_url = request.form['long_url'].strip()
        
        # Validate URL
        if not long_url:
            flash('Please enter a URL', 'error')
            return redirect(url_for('index'))
        
        # Add http:// if not present
        if not long_url.startswith(('http://', 'https://')):
            long_url = 'http://' + long_url
        
        # Validate URL format
        if not is_valid_url(long_url):
            flash('Please enter a valid URL', 'error')
            return redirect(url_for('index'))
        
        # Check if URL already exists
        existing_short = check_existing_url(long_url)
        if existing_short:
            short_url = f"{base_url}/{existing_short}"
            return render_template('result.html', short_url=short_url, long_url=long_url)
        
        # Generate unique short code
        short_code = generate_unique_short_code()
        
        # Store mapping in local storage
        url_mappings[short_code] = {
            'long_url': long_url,
            'created_at': datetime.now().isoformat(),
            'click_count': 0
        }
        
        # Save to file
        save_data()
        
        short_url = f"{base_url}/{short_code}"
        return render_template('result.html', short_url=short_url, long_url=long_url)
        
    except Exception as e:
        print(f"Error in shorten: {e}")
        flash('An error occurred while shortening the URL', 'error')
        return redirect(url_for('index'))

def check_existing_url(long_url):
    """Check if URL already exists in local storage"""
    try:
        for short_code, data in url_mappings.items():
            if data['long_url'] == long_url:
                return short_code
        return None
    except Exception as e:
        print(f"Error checking existing URL: {e}")
        return None

def generate_unique_short_code():
    """Generate a unique short code that doesn't exist in storage"""
    max_attempts = 10
    for _ in range(max_attempts):
        short_code = generate_short_code()
        if short_code not in url_mappings:
            return short_code
    
    # Fallback to hash-based generation
    import time
    return hashlib.md5(f"{time.time()}".encode()).hexdigest()[:8]

@app.route('/<short_url>')
def redirect_url(short_url):
    try:
        # Retrieve long URL from local storage
        if short_url in url_mappings:
            item = url_mappings[short_url]
            
            # Update click count
            url_mappings[short_url]['click_count'] += 1
            save_data()
            
            return redirect(item['long_url'])
        else:
            return render_template('not_found.html'), 404
            
    except Exception as e:
        print(f"Error in redirect: {e}")
        return render_template('not_found.html'), 404

@app.route('/api/stats/<short_code>')
def get_stats(short_code):
    """API endpoint to get URL statistics"""
    try:
        if short_code in url_mappings:
            item = url_mappings[short_code]
            return jsonify({
                'short_url': short_code,
                'long_url': item['long_url'],
                'created_at': item.get('created_at', 'N/A'),
                'click_count': item.get('click_count', 0)
            })
        else:
            return jsonify({'error': 'URL not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/admin')
def admin():
    """Admin page to view all shortened URLs"""
    return render_template('admin.html', urls=url_mappings)

@app.route('/api/all')
def get_all_urls():
    """API endpoint to get all URLs"""
    return jsonify(url_mappings)

@app.errorhandler(404)
def not_found(error):
    return render_template('not_found.html'), 404

@app.errorhandler(500)
def internal_error(error):
    return render_template('not_found.html'), 500


if __name__ == '__main__':
    app.run(debug=True)
