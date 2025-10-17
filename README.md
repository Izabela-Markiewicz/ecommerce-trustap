# ecommerce-trustap
Test single-seller ecommerce store API integration with Trustap secure payments.

## Surfing Equipment Store

A simple ecommerce store selling surfing equipment (Surfboard and Wetsuit).

### Features
- Landing page displaying all available products
- Product detail pages with name, price, and description
- SQLite database for product catalog
- "Pay Now" button on product pages
- Clean, modern UI with responsive design

### Products Available
1. **Surfboard** - $499.99
   - Professional-grade surfboard perfect for catching waves
2. **Wetsuit** - $149.99
   - Comfortable neoprene wetsuit designed for cold water surfing

### Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

3. Open your browser and navigate to:
```
http://localhost:5000
```

### Database
The application uses SQLite database (`store.db`) which is automatically created on first run with the product catalog.

### Project Structure
```
ecommerce-trustap/
├── app.py                 # Flask application
├── store.db              # SQLite database (auto-generated)
├── requirements.txt      # Python dependencies
├── templates/
│   ├── index.html       # Landing page
│   └── product.html     # Product detail page
└── README.md
```
