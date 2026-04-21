from flask import Flask, render_template, request, redirect, session
from datetime import datetime

app = Flask(__name__)
app.secret_key = "south_spice_secret"

# ================= MENU =================
menu = {
    "Idli": {"price": 30, "img": "idli.jpg", "rating": 4.2},
    "Dosa": {"price": 50, "img": "dosa.jpg", "rating": 4.5},
    "Vada": {"price": 20, "img": "vada.jpg", "rating": 4.0},
    "Pongal": {"price": 40, "img": "pongal.jpg", "rating": 4.3},
    "Poori": {"price": 60, "img": "poori.jpg", "rating": 4.4},
    "Coffee": {"price": 25, "img": "coffe.jpg", "rating": 4.6}
}

# ================= HOME =================
@app.route('/')
def home():
    return render_template("index.html", menu=menu)

# ================= ADD TO CART =================
@app.route('/add/<item>')
def add(item):
    if item not in menu:
        return "Item not found ❌"

    cart = session.get('cart', {})
    cart[item] = cart.get(item, 0) + 1
    session['cart'] = cart

    return redirect('/')

# ================= REMOVE ITEM =================
@app.route('/remove/<item>')
def remove(item):
    cart = session.get('cart', {})

    if item in cart:
        cart[item] -= 1
        if cart[item] <= 0:
            del cart[item]

    session['cart'] = cart
    return redirect('/')

# ================= CART =================
@app.route('/cart')
def cart():
    cart = session.get('cart', {})
    items = []
    total = 0

    for item, qty in cart.items():
        if item in menu:
            price = menu[item]['price']
            subtotal = price * qty
            total += subtotal

            items.append({
                "name": item,
                "qty": qty,
                "price": price,
                "subtotal": subtotal
            })

    # DISCOUNT
    discount = 0
    if total > 500:
        discount = 100
    elif total > 300:
        discount = 50
    elif total > 150:
        discount = 20

    final_total = total - discount

    return render_template(
        "cart.html",
        items=items,
        total=total,
        discount=discount,
        final=final_total
    )

# ================= LOGIN =================
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = request.form['username']
        pwd = request.form['password']

        if user == "admin" and pwd == "1234":
            session['user'] = user
            return redirect('/')
        return "Invalid Login ❌"

    return render_template("login.html")

# ================= LOGOUT =================
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

# ================= ABOUT =================
@app.route('/about')
def about():
    return render_template("about.html")

# ================= CONTACT =================
@app.route('/contact')
def contact():
    return render_template("contact.html")

# ================= CHECKOUT =================
@app.route('/checkout', methods=['POST'])
def checkout():
    name = request.form['name']
    phone = request.form['phone']

    cart = session.get('cart', {})
    total = 0

    for item, qty in cart.items():
        if item in menu:
            total += menu[item]['price'] * qty

    discount = 0
    if total > 300:
        discount = 50
    elif total > 150:
        discount = 20

    final_total = total - discount

    session.pop('cart', None)

    return render_template(
        "checkout.html",
        name=name,
        phone=phone,
        total=total,
        discount=discount,
        final_total=final_total
    )

# ================= RUN =================
if __name__ == "__main__":
    app.run(debug=True)