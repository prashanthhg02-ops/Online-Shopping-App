from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import sqlite3
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = "online-shopping-secret-key"

DATABASE = "shopping.db"


# =========================================================
# DATABASE CONNECTION
# =========================================================
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


# =========================================================
# DATABASE INITIALIZATION
# =========================================================
def init_db():
    conn = get_db_connection()
    cursor = conn.cursor()

    # Users Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT DEFAULT 'user'
        )
    """)

    # Products Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS products (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            description TEXT,
            price REAL NOT NULL,
            category TEXT,
            image TEXT,
            stock INTEGER DEFAULT 0
        )
    """)

    # Orders Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            customer_name TEXT,
            phone TEXT,
            address TEXT,
            city TEXT,
            pincode TEXT,
            payment_method TEXT,
            total REAL,
            status TEXT DEFAULT 'Order Placed',
            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    """)

    # Order Items Table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS order_items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            order_id INTEGER,
            product_id INTEGER,
            product_name TEXT,
            quantity INTEGER,
            price REAL,
            FOREIGN KEY (order_id) REFERENCES orders(id),
            FOREIGN KEY (product_id) REFERENCES products(id)
        )
    """)

    # Default Admin
    cursor.execute("""
        INSERT OR IGNORE INTO users
        (id, name, email, password, role)
        VALUES
        (1, 'Admin', 'admin@gmail.com', 'admin123', 'admin')
    """)

    # Check whether products exist
    cursor.execute("SELECT COUNT(*) FROM products")
    product_count = cursor.fetchone()[0]

    if product_count == 0:

        products = [
            (
                "Premium Smartphone",
                "Powerful smartphone with excellent camera and battery life.",
                24999,
                "Electronics",
                "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9",
                20
            ),
            (
                "Wireless Headphones",
                "High quality wireless headphones with immersive sound.",
                2999,
                "Electronics",
                "https://images.unsplash.com/photo-1505740420928-5e560c06d30e",
                30
            ),
            (
                "Smart Watch",
                "Track fitness, heart rate, notifications and daily activities.",
                4999,
                "Electronics",
                "https://images.unsplash.com/photo-1523275335684-37898b6baf30",
                15
            ),
            (
                "Men Casual Shirt",
                "Comfortable and stylish casual shirt for everyday wear.",
                999,
                "Fashion",
                "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf",
                25
            ),
            (
                "Running Shoes",
                "Lightweight running shoes designed for comfort.",
                1999,
                "Footwear",
                "https://images.unsplash.com/photo-1542291026-7eec264c27ff",
                18
            ),
            (
                "Laptop",
                "High performance laptop suitable for students and professionals.",
                54999,
                "Electronics",
                "https://images.unsplash.com/photo-1496181133206-80ce9b88a853",
                10
            ),
            (
                "Backpack",
                "Spacious backpack suitable for college, office and travel.",
                1299,
                "Accessories",
                "https://images.unsplash.com/photo-1553062407-98eeb64c6a62",
                22
            ),
            (
                "Sunglasses",
                "Stylish sunglasses with UV protection.",
                799,
                "Accessories",
                "https://images.unsplash.com/photo-1511499767150-a48a237f0083",
                35
            )
        ]

        cursor.executemany("""
            INSERT INTO products
            (name, description, price, category, image, stock)
            VALUES (?, ?, ?, ?, ?, ?)
        """, products)

    conn.commit()
    conn.close()


# =========================================================
# LOGIN REQUIRED DECORATOR
# =========================================================
def login_required(function):
    @wraps(function)
    def decorated_function(*args, **kwargs):
        if "user_id" not in session:
            flash("Please login first.", "error")
            return redirect(url_for("login"))

        return function(*args, **kwargs)

    return decorated_function


# =========================================================
# HOME PAGE
# =========================================================
@app.route("/")
def home():

    search = request.args.get("search", "")
    category = request.args.get("category", "")

    conn = get_db_connection()

    if search and category:

        products = conn.execute("""
            SELECT * FROM products
            WHERE name LIKE ?
            AND category = ?
        """, (f"%{search}%", category)).fetchall()

    elif search:

        products = conn.execute("""
            SELECT * FROM products
            WHERE name LIKE ?
        """, (f"%{search}%",)).fetchall()

    elif category:

        products = conn.execute("""
            SELECT * FROM products
            WHERE category = ?
        """, (category,)).fetchall()

    else:

        products = conn.execute(
            "SELECT * FROM products"
        ).fetchall()

    categories = conn.execute("""
        SELECT DISTINCT category
        FROM products
    """).fetchall()

    conn.close()

    return render_template(
        "index.html",
        products=products,
        categories=categories,
        search=search,
        selected_category=category
    )


# =========================================================
# REGISTER
# =========================================================
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("register"))

        conn = get_db_connection()

        try:

            conn.execute("""
                INSERT INTO users
                (name, email, password)
                VALUES (?, ?, ?)
            """, (name, email, password))

            conn.commit()

            flash(
                "Registration successful. Please login.",
                "success"
            )

            return redirect(url_for("login"))

        except sqlite3.IntegrityError:

            flash(
                "Email already registered.",
                "error"
            )

        finally:
            conn.close()

    return render_template("register.html")


# =========================================================
# LOGIN
# =========================================================
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        conn = get_db_connection()

        user = conn.execute("""
            SELECT * FROM users
            WHERE email = ?
            AND password = ?
        """, (email, password)).fetchone()

        conn.close()

        if user:

            session["user_id"] = user["id"]
            session["user_name"] = user["name"]
            session["role"] = user["role"]

            flash(
                "Login successful!",
                "success"
            )

            if user["role"] == "admin":
                return redirect(url_for("admin"))

            return redirect(url_for("home"))

        flash(
            "Invalid email or password.",
            "error"
        )

    return render_template("login.html")


# =========================================================
# LOGOUT
# =========================================================
@app.route("/logout")
def logout():

    session.clear()

    flash(
        "You have been logged out.",
        "success"
    )

    return redirect(url_for("home"))


# =========================================================
# ADD TO CART
# =========================================================
@app.route("/add_to_cart/<int:product_id>")
def add_to_cart(product_id):

    cart = session.get("cart", {})

    product_id_string = str(product_id)

    if product_id_string in cart:
        cart[product_id_string] += 1
    else:
        cart[product_id_string] = 1

    session["cart"] = cart

    flash(
        "Product added to cart!",
        "success"
    )

    return redirect(url_for("home"))


# =========================================================
# CART PAGE
# =========================================================
@app.route("/cart")
def cart():

    cart_data = session.get("cart", {})

    cart_items = []

    total = 0

    conn = get_db_connection()

    for product_id, quantity in cart_data.items():

        product = conn.execute("""
            SELECT * FROM products
            WHERE id = ?
        """, (product_id,)).fetchone()

        if product:

            subtotal = product["price"] * quantity

            total += subtotal

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal
            })

    conn.close()

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


# =========================================================
# UPDATE CART
# =========================================================
@app.route("/update_cart/<int:product_id>/<action>")
def update_cart(product_id, action):

    cart = session.get("cart", {})

    product_id_string = str(product_id)

    if product_id_string in cart:

        if action == "increase":

            cart[product_id_string] += 1

        elif action == "decrease":

            cart[product_id_string] -= 1

            if cart[product_id_string] <= 0:
                del cart[product_id_string]

    session["cart"] = cart

    return redirect(url_for("cart"))


# =========================================================
# REMOVE FROM CART
# =========================================================
@app.route("/remove_from_cart/<int:product_id>")
def remove_from_cart(product_id):

    cart = session.get("cart", {})

    product_id_string = str(product_id)

    if product_id_string in cart:
        del cart[product_id_string]

    session["cart"] = cart

    flash(
        "Product removed from cart.",
        "success"
    )

    return redirect(url_for("cart"))


# =========================================================
# CHECKOUT
# =========================================================
@app.route("/checkout", methods=["GET", "POST"])
@login_required
def checkout():

    cart_data = session.get("cart", {})

    if not cart_data:

        flash(
            "Your cart is empty.",
            "error"
        )

        return redirect(url_for("home"))

    conn = get_db_connection()

    cart_items = []

    total = 0

    for product_id, quantity in cart_data.items():

        product = conn.execute("""
            SELECT * FROM products
            WHERE id = ?
        """, (product_id,)).fetchone()

        if product:

            subtotal = product["price"] * quantity

            total += subtotal

            cart_items.append({
                "product": product,
                "quantity": quantity,
                "subtotal": subtotal
            })

    if request.method == "POST":

        customer_name = request.form["customer_name"]
        phone = request.form["phone"]
        address = request.form["address"]
        city = request.form["city"]
        pincode = request.form["pincode"]
        payment_method = request.form["payment_method"]

        cursor = conn.cursor()

        cursor.execute("""
            INSERT INTO orders
            (
                user_id,
                customer_name,
                phone,
                address,
                city,
                pincode,
                payment_method,
                total
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            session["user_id"],
            customer_name,
            phone,
            address,
            city,
            pincode,
            payment_method,
            total
        ))

        order_id = cursor.lastrowid

        for item in cart_items:

            cursor.execute("""
                INSERT INTO order_items
                (
                    order_id,
                    product_id,
                    product_name,
                    quantity,
                    price
                )
                VALUES (?, ?, ?, ?, ?)
            """, (
                order_id,
                item["product"]["id"],
                item["product"]["name"],
                item["quantity"],
                item["product"]["price"]
            ))

        conn.commit()

        session["cart"] = {}

        conn.close()

        flash(
            "Order placed successfully!",
            "success"
        )

        return redirect(url_for("orders"))

    conn.close()

    return render_template(
        "checkout.html",
        cart_items=cart_items,
        total=total
    )


# =========================================================
# USER ORDERS
# =========================================================
@app.route("/orders")
@login_required
def orders():

    conn = get_db_connection()

    orders = conn.execute("""
        SELECT * FROM orders
        WHERE user_id = ?
        ORDER BY id DESC
    """, (session["user_id"],)).fetchall()

    conn.close()

    return render_template(
        "orders.html",
        orders=orders
    )


# =========================================================
# ADMIN DASHBOARD
# =========================================================
@app.route("/admin")
@login_required
def admin():

    if session.get("role") != "admin":

        flash(
            "Admin access required.",
            "error"
        )

        return redirect(url_for("home"))

    conn = get_db_connection()

    products = conn.execute("""
        SELECT * FROM products
        ORDER BY id DESC
    """).fetchall()

    orders = conn.execute("""
        SELECT * FROM orders
        ORDER BY id DESC
    """).fetchall()

    users = conn.execute("""
        SELECT * FROM users
        ORDER BY id DESC
    """).fetchall()

    conn.close()

    return render_template(
        "admin.html",
        products=products,
        orders=orders,
        users=users
    )


# =========================================================
# ADMIN ADD PRODUCT
# =========================================================
@app.route("/admin/add_product", methods=["POST"])
@login_required
def add_product():

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    name = request.form["name"]
    description = request.form["description"]
    price = request.form["price"]
    category = request.form["category"]
    image = request.form["image"]
    stock = request.form["stock"]

    conn = get_db_connection()

    conn.execute("""
        INSERT INTO products
        (
            name,
            description,
            price,
            category,
            image,
            stock
        )
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        name,
        description,
        price,
        category,
        image,
        stock
    ))

    conn.commit()

    conn.close()

    flash(
        "Product added successfully.",
        "success"
    )

    return redirect(url_for("admin"))


# =========================================================
# ADMIN DELETE PRODUCT
# =========================================================
@app.route("/admin/delete_product/<int:product_id>")
@login_required
def delete_product(product_id):

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    conn = get_db_connection()

    conn.execute("""
        DELETE FROM products
        WHERE id = ?
    """, (product_id,))

    conn.commit()

    conn.close()

    flash(
        "Product deleted successfully.",
        "success"
    )

    return redirect(url_for("admin"))


# =========================================================
# UPDATE ORDER STATUS
# =========================================================
@app.route(
    "/admin/update_order/<int:order_id>",
    methods=["POST"]
)
@login_required
def update_order(order_id):

    if session.get("role") != "admin":
        return redirect(url_for("home"))

    status = request.form["status"]

    conn = get_db_connection()

    conn.execute("""
        UPDATE orders
        SET status = ?
        WHERE id = ?
    """, (status, order_id))

    conn.commit()

    conn.close()

    flash(
        "Order status updated.",
        "success"
    )

    return redirect(url_for("admin"))


# =========================================================
# RUN APPLICATION
# =========================================================
if __name__ == "__main__":

    init_db()

    app.run(
        debug=True
    )