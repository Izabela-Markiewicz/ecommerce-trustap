from flask import Flask, render_template,redirect, request
from dotenv import load_dotenv
import sqlite3
import os
import requests

load_dotenv()

API_KEY = os.getenv("TRUSTAP_API_KEY")
CLIENT_ID = os.getenv("TRUSTAP_CLIENT_ID")
CLIENT_SECRET = os.getenv("TRUSTAP_CLIENT_SECRET")


print(API_KEY)  # just to test

app = Flask(__name__)

DATABASE = 'store.db'

def get_db():
    """Get database connection"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    """Initialize the database with products table and sample data"""
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        cursor = conn.cursor()
        
        # Create products table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                price REAL NOT NULL,
                description TEXT NOT NULL
            )
        ''')
        
        # Insert sample products
        products = [
            ('Surfboard', 499.99, 'Professional-grade surfboard perfect for catching waves. Made from high-quality materials with excellent buoyancy and maneuverability.'),
            ('Wetsuit', 149.99, 'Comfortable neoprene wetsuit designed for cold water surfing. Provides thermal insulation and flexibility for optimal performance.')
        ]
        
        cursor.executemany('INSERT INTO products (name, price, description) VALUES (?, ?, ?)', products)
        conn.commit()
        conn.close()

def get_access_token(auth_code):
    url = "https://sso.trustap.com/auth/realms/trustap-stage/protocol/openid-connect/token"
    payload = {
        "client_id": CLIENT_ID,
        "client_secret": CLIENT_SECRET,
        "grant_type": "authorization_code",
        "code": auth_code,
        "redirect_uri": REDIRECT_URI
    }
    headers = {"Content-Type": "application/x-www-form-urlencoded"}

    response = requests.post(url, data=payload, headers=headers)
    return response.json()

@app.route('/')
def index():
    """Landing page showing all products"""
    conn = get_db()
    products = conn.execute('SELECT * FROM products').fetchall()
    conn.close()
    return render_template('index.html', products=products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    """Product detail page"""
    conn = get_db()
    product = conn.execute('SELECT * FROM products WHERE id = ?', (product_id,)).fetchone()
    conn.close()
    
    if product is None:
        return "Product not found", 404
    
    return render_template('product.html', product=product)

@app.route("/callback")
def callback():
    # 1. Get the code and state from the URL query parameters
    auth_code = request.args.get("code")
    state = request.args.get("state")

    # 2. Verify the state matches your stored state
    if state != "random_state_string":
        return "State mismatch! Potential CSRF attack.", 400

    # 3. Exchange code for access token
    token_response = get_access_token(auth_code)
    access_token = token_response.get("access_token")
    refresh_token = token_response.get("refresh_token")

    return f"Access Token: {access_token}<br>Refresh Token: {refresh_token}"

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
