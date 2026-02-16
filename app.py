from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = 'manutd_fergie_time'  # Secret key for session management

# Mock Data for Products
products = [
    {
        "id": 1,
        "name": "Manchester United Home Kit 23/24",
        "price": 110.00,
        "image": "home_kit.jpg",
        "description": "The iconic red jersey, symbol of Old Trafford glory. Features the geometric rose pattern.",
        "category": "Home"
    },
    {
        "id": 2,
        "name": "Manchester United Away Kit 23/24",
        "price": 110.00,
        "image": "away_kit.jpg",
        "description": "Vertical stripes in green and white, a nod to the club's early history.",
        "category": "Away"
    },
    {
        "id": 3,
        "name": "Manchester United Third Kit 23/24",
        "price": 110.00,
        "image": "third_kit.jpg",
        "description": "Clean white design with red accents, focusing on minimal elegance.",
        "category": "Third"
    },
    {
        "id": 4,
        "name": "Onana GK Kit 23/24",
        "price": 120.00,
        "image": "gk_kit.jpg",
        "description": "The command of the box. Green goalkeeper kit worn by Andre Onana.",
        "category": "Goalkeeper"
    }
]

@app.route('/')
def index():
    # Feature the first 3 products
    featured_products = products[:3]
    return render_template('index.html', title="Home", products=featured_products)

@app.route('/shop')
def shop():
    return render_template('products.html', title="Shop All", products=products)

@app.route('/product/<int:product_id>')
def product_detail(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if product:
        return render_template('detail.html', title=product['name'], product=product)
    return "Product not found", 404

@app.route('/cart')
def cart():
    # Calculate total quantity and price
    cart_items = session.get('cart', [])
    total_price = sum(item['price'] * item['quantity'] for item in cart_items)
    return render_template('cart.html', title="Your Cart", cart=cart_items, total=total_price)

@app.route('/add_to_cart/<int:product_id>')
def add_to_cart(product_id):
    product = next((p for p in products if p['id'] == product_id), None)
    if not product:
        return "Product not found", 404
    
    if 'cart' not in session:
        session['cart'] = []
    
    cart = session['cart']
    
    # Check if item already in cart
    found = False
    for item in cart:
        if item['id'] == product_id:
            item['quantity'] += 1
            found = True
            break
    
    if not found:
        cart.append({
            "id": product['id'],
            "name": product['name'],
            "price": product['price'],
            "image": product['image'],
            "quantity": 1
        })
    
    session['cart'] = cart
    return redirect(url_for('cart'))

@app.route('/clear_cart')
def clear_cart():
    session.pop('cart', None)
    return redirect(url_for('cart'))

if __name__ == '__main__':
    app.run(debug=True)
