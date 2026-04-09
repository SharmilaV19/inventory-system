from flask import Flask, request, jsonify

app = Flask(__name__)

# In-memory storage for products
products = []

# Home page
@app.route('/')
def home():
    return "<h1>Inventory v2 - Add & Update Products</h1><p>Use /add-product to add and /update-product to update quantity</p>"

# Add a new product
@app.route('/add-product', methods=['POST'])
def add_product():
    data = request.get_json()
    name = data.get('name')
    quantity = data.get('quantity')

    if not name or quantity is None:
        return jsonify({"message": "Name and quantity required"}), 400

    # Check if product already exists
    for p in products:
        if p['name'] == name:
            return jsonify({"message": "Product already exists, use /update-product"}), 400

    products.append({"name": name, "quantity": quantity})
    return jsonify({"message": "Product added", "products": products})

# Update product quantity
@app.route('/update-product', methods=['PUT'])
def update_product():
    data = request.get_json()
    name = data.get('name')
    quantity = data.get('quantity')

    if not name or quantity is None:
        return jsonify({"message": "Name and quantity required"}), 400

    for p in products:
        if p['name'] == name:
            p['quantity'] = quantity
            return jsonify({"message": "Product updated", "products": products})

    return jsonify({"message": "Product not found"}), 404

# List all products
@app.route('/products', methods=['GET'])
def list_products():
    return jsonify(products)

if __name__ == "__main__":
    # Run on port 5050 so it’s easy to open in browser
    app.run(host="0.0.0.0", port=5050)