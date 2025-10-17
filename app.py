from flask import Flask, render_template
import sqlite3
import os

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

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
