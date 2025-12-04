import streamlit as st
import qrcode
from PIL import Image
import io
import json
from datetime import datetime
import os

# Page configuration
st.set_page_config(page_title="BUBites Food Services", page_icon="🍔", layout="wide")

# Custom CSS for animations
st.markdown("""
<style>
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

@keyframes slideInDown {
    from { 
        opacity: 0;
        transform: translateY(-20px);
    }
    to { 
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes slideInUp {
    from { 
        opacity: 0;
        transform: translateY(20px);
    }
    to { 
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes bounce {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-10px); }
}

@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.7; }
}

@keyframes glow {
    0%, 100% { 
        box-shadow: 0 0 5px rgba(255, 107, 107, 0.5), 0 0 10px rgba(255, 107, 107, 0.3);
    }
    50% { 
        box-shadow: 0 0 20px rgba(255, 107, 107, 0.8), 0 0 30px rgba(255, 107, 107, 0.6);
    }
}

@keyframes slideInLeft {
    from {
        opacity: 0;
        transform: translateX(-50px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes slideInRight {
    from {
        opacity: 0;
        transform: translateX(50px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

@keyframes scale-pop {
    0% { 
        transform: scale(0.5);
        opacity: 0;
    }
    50% {
        transform: scale(1.1);
    }
    100% { 
        transform: scale(1);
        opacity: 1;
    }
}

@keyframes float {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-20px);
    }
}

@keyframes spin {
    0% { transform: rotate(0deg); }
    100% { transform: rotate(360deg); }
}

@keyframes shake {
    0%, 100% { transform: translateX(0); }
    25% { transform: translateX(-5px); }
    75% { transform: translateX(5px); }
}

@keyframes jiggle {
    0%, 100% { transform: rotate(0deg); }
    25% { transform: rotate(-1deg); }
    75% { transform: rotate(1deg); }
}

@keyframes heartBeat {
    0%, 100% { transform: scale(1); }
    10%, 30% { transform: scale(0.9); }
    20%, 40%, 60%, 80% { transform: scale(1.1); }
    50%, 70% { transform: scale(1.05); }
}

@keyframes swingIn {
    0% { 
        transform: rotateY(100deg);
        opacity: 0;
    }
    100% { 
        transform: rotateY(0deg);
        opacity: 1;
    }
}

@keyframes rotateIn {
    0% {
        transform: rotate(-200deg);
        opacity: 0;
    }
    100% {
        transform: rotate(0);
        opacity: 1;
    }
}

@keyframes blinkingGlow {
    0%, 100% { 
        box-shadow: 0 0 5px rgba(102, 126, 234, 0.3);
    }
    50% { 
        box-shadow: 0 0 20px rgba(102, 126, 234, 0.8), 0 0 30px rgba(255, 85, 0, 0.6);
    }
}

@keyframes stretchX {
    0%, 100% { transform: scaleX(1); }
    50% { transform: scaleX(1.1); }
}

@keyframes stretchY {
    0%, 100% { transform: scaleY(1); }
    50% { transform: scaleY(1.1); }
}

@keyframes wobble {
    0%, 100% { transform: translateX(0); }
    15% { transform: translateX(-5px) rotate(-5deg); }
    30% { transform: translateX(5px) rotate(3deg); }
    45% { transform: translateX(-5px) rotate(-3deg); }
    60% { transform: translateX(3px) rotate(2deg); }
    75% { transform: translateX(-2px) rotate(-1deg); }
}

@keyframes flip {
    0% { transform: perspective(400px) rotateY(0); }
    100% { transform: perspective(400px) rotateY(360deg); }
}

@keyframes gradientShift {
    0% { background-position: 0% 50%; }
    50% { background-position: 100% 50%; }
    100% { background-position: 0% 50%; }
}

@keyframes rainbowText {
    0% { color: #ff006e; }
    20% { color: #ff5500; }
    40% { color: #ffbe0b; }
    60% { color: #00d2d3; }
    80% { color: #667eea; }
    100% { color: #ff006e; }
}

@keyframes zigzagFall {
    0% {
        transform: translateY(-100px) translateX(0) rotate(0deg);
        opacity: 1;
    }
    25% {
        transform: translateY(25vh) translateX(40px) rotate(180deg);
    }
    50% {
        transform: translateY(50vh) translateX(-40px) rotate(360deg);
    }
    75% {
        transform: translateY(75vh) translateX(40px) rotate(540deg);
    }
    100% {
        transform: translateY(100vh) translateX(0) rotate(720deg);
        opacity: 0;
    }
}

.falling-roll {
    position: fixed;
    font-size: 2rem;
    animation: zigzagFall 6s linear infinite;
    pointer-events: none;
    z-index: 1000;
}

.falling-tea {
    position: fixed;
    font-size: 3rem;
    animation: zigzagFall 5s linear infinite;
    pointer-events: none;
    z-index: 1000;
    top: -100px;
}

.animated-header {
    animation: slideInDown 0.8s ease-out;
    font-weight: bold;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.rainbow-header {
    animation: rainbowText 3s ease infinite, slideInDown 0.8s ease-out;
    font-weight: bold;
    font-size: 2.5rem;
}

.animated-card {
    animation: scale-pop 0.6s ease-out;
    border-radius: 10px;
    padding: 15px;
    transition: all 0.3s ease;
    border: 2px solid #ff006e;
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f4b 100%);
}

.animated-card:hover {
    animation: glow 1.5s infinite;
    transform: translateY(-8px) scale(1.02);
    box-shadow: 0 15px 30px rgba(0,0,0,0.2);
    border-color: #667eea;
}

.bounce-element {
    animation: bounce 1.5s infinite;
    font-size: 1.5rem;
}

.outlet-btn {
    animation: fadeIn 0.5s ease-out;
    transition: all 0.3s ease;
    border: none;
    background: linear-gradient(135deg, #ff006e 0%, #ff5500 100%);
    color: white;
    border-radius: 8px;
    padding: 10px 20px;
    font-weight: bold;
}

.outlet-btn:hover {
    animation: heartBeat 0.6s infinite;
    transform: scale(1.08) translateY(-3px);
    box-shadow: 0 10px 25px rgba(102, 126, 234, 0.4);
}

.outlet-btn-active {
    animation: blinkingGlow 2s infinite;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
}

.cart-item {
    animation: slideInLeft 0.4s ease-out;
    transition: all 0.3s ease;
    padding: 10px;
    border-left: 4px solid #ff006e;
    border-radius: 5px;
    background: #0a0e27;
}

.cart-item:hover {
    animation: wobble 0.6s ease-in-out;
    background-color: #1a1f4b;
    transform: translateX(10px);
    box-shadow: 0 5px 15px rgba(255, 0, 110, 0.6);
}

.order-success {
    animation: scale-pop 0.8s ease-out, rotateIn 0.6s ease-out;
}

.price-tag {
    animation: float 2s ease-in-out infinite;
    font-weight: bold;
    color: #ff006e;
}

.menu-item-icon {
    animation: jiggle 1s infinite;
    display: inline-block;
}

.success-badge {
    animation: pulse 1.5s infinite, scale-pop 0.6s ease-out;
}

.delivery-agent-badge {
    animation: slideInRight 0.6s ease-out, blinkingGlow 2s infinite;
}

.total-amount {
    animation: heartBeat 1s infinite, rainbowText 3s ease infinite;
    font-weight: bold;
    font-size: 1.3rem;
}

.payment-method-card {
    animation: swingIn 0.8s ease-out;
    border: 2px solid #667eea;
    padding: 15px;
    border-radius: 8px;
    background: linear-gradient(135deg, rgba(10, 14, 39, 0.8) 0%, rgba(102, 126, 234, 0.1) 100%);
}

.qr-code-container {
    animation: zoom 0.6s ease-out;
}

@keyframes zoom {
    0% { 
        transform: scale(0);
        opacity: 0;
    }
    100% { 
        transform: scale(1);
        opacity: 1;
    }
}

.icon-spin {
    animation: spin 2s linear infinite;
    display: inline-block;
}

.menu-header {
    animation: rainbowText 3s ease infinite, slideInDown 0.8s ease-out;
    font-weight: bold;
}

/* Custom divider styling */
hr {
    border: 0;
    height: 3px;
    background: linear-gradient(90deg, #ff006e 0%, #ff5500 50%, #ffbe0b 100%);
    border-radius: 2px;
    box-shadow: 0 2px 8px rgba(255, 0, 110, 0.7);
}

/* Background styling */
body {
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f4b 50%, #2d1b4e 100%);
    background-attachment: fixed;
}

.main {
    background-image: 
        radial-gradient(circle at 20% 50%, rgba(255, 0, 110, 0.1) 0%, transparent 50%),
        radial-gradient(circle at 80% 80%, rgba(255, 85, 0, 0.1) 0%, transparent 50%);
    background-attachment: fixed;
}

[data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, rgba(10, 14, 39, 0.95) 0%, rgba(26, 31, 75, 0.95) 50%, rgba(45, 27, 78, 0.95) 100%);
}
</style>
""", unsafe_allow_html=True)

# Outlets and menu data
outlets = {
    "Snapeats": 
    {"Hot Coffee":45, "Masala Chai Kulhad":30, "Masala Chai Cup":10, "Veg Sandwich":69,
     "Veg Burger":59, "Malai Paneer Tikka":249, "Sweet Corn":99, "Tomato Soup":79,
     "Veg Momos Steamed":99, "Veg Momos Fried":119, "Noodle Roll":89, "Paneer Roll":119, "Ice Cream":45},

    "Kathi House": 
    {"Chilli Paneer":190, "Veg Hakka":150, "Chole Bhature":80, "Pav Bhaji":70,
     "Paneer Schezwan Rolls":110, "Soya Chaap":100, "Aloo Pyaz Pratha":60,
     "Samose Chole Chaat":50, "Veg Fried Rice":130, "Kathi Special Chaap + 2 Rumali Roti":150},

    "Chai Ok": 
    {"Cold Coffee":90, "Kala Khatta":45, "Samosa":15, "Panner Patties":30, "Veg Patties":25,
     "French Fries":60, "Veg Burger":50, "Cheese Burger":60, "Paneer Burger":90, "Tandoori Paneer Pizza":119},

    "Quench":
      {"Banana Shake": 60, "Mango Shake": 70, "Cold Coffee": 80, "Cocktail": 80, "Mint Mojito": 70,
       "Veg Paneer Wrap": 90, "Crunchy Paneer Burger": 85, "Peri Peri Fries": 60,
       "Choco Waffle": 70, "Nuttela Waffle": 95},

    "Southern Stories":
      {"Idli": 50, "Dosa": 80, "Vada": 40, "Upma": 60, "Pongal": 70},

    "Maggi Point":
      {"Plain Maggi": 40, "Cheese Maggi": 60, "Masala Maggi": 50, "Egg Maggi": 70}
}

# Discount structure
discounts = [
    (600, 30, "750 ml COKE Free"),
    (450, 20, "750 ml COKE Free"),
    (250, 10, "")
]

# Delivery agents
delivery_agents = {
    "c11":"Yuvraj Mob-9xxx", "c9":"Aditya Mob-8xxxx", "c10":"Dhruv Mob-98xxxx",
    "c8":"Vansh Mob-78xxx", "c7":"Gopal Mob-6xxxx", "c6":"Arjun Mob-634xxx",
    "c5":"Niraj Mob-725xxx", "c4":"Bhavesh Mob-79xxx", "c3":"Ayush Mob-98xxxx",
    "c2":"Anurag Mob-64xxxx", "c1":"Sambhav Mob-97xxxx", "d6":"Bhoomi Mob-826xxx",
    "d5":"Diksha Mob-91xxx", "d4":"Priya Mob-76xxx", "d3":"Versha Mob-74xxx",
    "d2":"Rashmi Mob-87xxxx", "d1":"Renuka Mob-93xxxx"
}

# Calculate bill with discount
def calculate_bill(order_items, menu):
    bill = sum(menu[item] * qty for item, qty in order_items.items())
    discount_applied = 0
    freebie = ""

    for min_amount, discount, freebie_option in discounts:
        if bill >= min_amount:
            discount_applied = discount
            freebie = freebie_option
            bill_after_discount = bill - (bill * discount / 100)
            return bill, bill_after_discount, discount_applied, freebie

    return bill, bill, discount_applied, freebie

# Generate UPI QR code
def generate_qr_code(total):
    upi_id = "ayushpratap026@okicici"
    upi_name = "BUBites Food Services"
    currency = "INR"
    upi_link = f"upi://pay?pa={upi_id}&pn={upi_name}&am={total}&cu={currency}"
    
    qr = qrcode.make(upi_link)
    buf = io.BytesIO()
    qr.save(buf, format='PNG')
    buf.seek(0)
    return buf

# Save bill payment data to file
def save_bill_payment(customer_name, outlet, items, subtotal, discount, discount_percent, freebie, total, payment_method, hostel_no, room_no, upi_id=""):
    """Save bill payment details to a JSON file"""
    bills_file = "bill_payments.json"
    
    # Create bill record
    bill_record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "customer_name": customer_name,
        "outlet": outlet,
        "items": items,
        "subtotal": float(subtotal),
        "discount_percent": int(discount_percent),
        "discount_amount": float(discount),
        "freebie": freebie,
        "total_amount": float(total),
        "payment_method": payment_method,
        "delivery_address": f"Hostel {hostel_no.upper()}, Room {room_no}",
        "upi_id": upi_id,
        "status": "Completed"
    }
    
    # Load existing bills or create new list
    if os.path.exists(bills_file):
        with open(bills_file, 'r') as f:
            try:
                bills = json.load(f)
            except json.JSONDecodeError:
                bills = []
    else:
        bills = []
    
    # Append new bill
    bills.append(bill_record)
    
    # Save back to file
    with open(bills_file, 'w') as f:
        json.dump(bills, f, indent=4)

# Load and display bill history
def load_bill_history():
    """Load all bills from JSON file"""
    bills_file = "bill_payments.json"
    
    if not os.path.exists(bills_file):
        return []
    
    with open(bills_file, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


# Initialize session state
if 'cart' not in st.session_state:
    st.session_state.cart = {}
if 'customer_name' not in st.session_state:
    st.session_state.customer_name = ""
if 'selected_outlet' not in st.session_state:
    st.session_state.selected_outlet = None
if 'order_placed' not in st.session_state:
    st.session_state.order_placed = False
if 'page' not in st.session_state:
    st.session_state.page = "Order"

# Header with animation
st.markdown('<h1 class="rainbow-header">🍔 BUBites Food Services 🍔</h1>', unsafe_allow_html=True)
st.markdown("---")

# Page navigation in sidebar
with st.sidebar:
    st.markdown('<h2 class="animated-header">📱 Navigation</h2>', unsafe_allow_html=True)
    page = st.radio("Select Page:", ["Order", "📊 View Bill History"], key="page_nav")
    if page == "Order":
        st.session_state.page = "Order"
    else:
        st.session_state.page = "History"
    st.markdown("---")
    customer_name = st.text_input("Your Name", value=st.session_state.customer_name, placeholder="Enter your name...")
    if customer_name:
        st.session_state.customer_name = customer_name
    
    st.markdown("---")
    st.markdown('<h2 class="animated-header">🎉 Special Offers</h2>', unsafe_allow_html=True)
    for min_amount, discount, freebie in discounts:
        if freebie:
            st.success(f"**{discount}% OFF** on orders ₹{min_amount}+\n\n{freebie}")
        else:
            st.success(f"**{discount}% OFF** on orders ₹{min_amount}+")

# Page routing
if st.session_state.page == "History":
    # Bill History Page
    st.markdown('<h2 class="animated-header">📊 Bill Payment History</h2>', unsafe_allow_html=True)
    
    bills = load_bill_history()
    
    if not bills:
        st.info("❌ No bill history found. No orders have been placed yet.")
    else:
        # Summary statistics
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("📋 Total Bills", len(bills))
        with col2:
            total_revenue = sum(bill['total_amount'] for bill in bills)
            st.metric("💰 Total Revenue", f"₹{total_revenue:.2f}")
        with col3:
            avg_order = total_revenue / len(bills) if bills else 0
            st.metric("📊 Avg Order Value", f"₹{avg_order:.2f}")
        
        st.markdown("---")
        
        # Display each bill
        for idx, bill in enumerate(bills, 1):
            with st.expander(f"📋 Bill #{idx} - {bill['customer_name']} ({bill['timestamp']})", expanded=False):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**👤 Customer:** {bill['customer_name']}")
                    st.write(f"**🏪 Outlet:** {bill['outlet']}")
                    st.write(f"**📍 Address:** {bill['delivery_address']}")
                    st.write(f"**💳 Payment Method:** {bill['payment_method']}")
                    if bill.get('upi_id'):
                        st.write(f"**📱 UPI ID:** {bill['upi_id']}")
                
                with col2:
                    st.write(f"**📅 Time:** {bill['timestamp']}")
                    st.write(f"**✅ Status:** {bill['status']}")
                    st.write(f"**📦 Items Count:** {sum(bill['items'].values())}")
                
                st.markdown("**Items Ordered:**")
                items_text = ""
                for item, qty in bill['items'].items():
                    items_text += f"• {item} x{qty}\n"
                st.markdown(items_text)
                
                col_a, col_b = st.columns(2)
                with col_a:
                    st.markdown(f"**Subtotal:** ₹{bill['subtotal']:.2f}")
                    if bill['discount_percent'] > 0:
                        st.markdown(f"**Discount:** {bill['discount_percent']}% (-₹{bill['discount_amount']:.2f})")
                    if bill['freebie']:
                        st.markdown(f"**Freebie:** {bill['freebie']}")
                
                with col_b:
                    st.markdown(f"**<span style='font-size: 20px; color: #00d2d3;'>💰 Total: ₹{bill['total_amount']:.2f}</span>**", unsafe_allow_html=True)

else:
    # Order Page
    # Animated welcome message
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.markdown('<h3 class="animated-header">👋 Welcome to Your Favorite Food Delivery App! 👋</h3>', unsafe_allow_html=True)

# Main content
if not st.session_state.order_placed and st.session_state.page == "Order":
    # Outlet selection with animations
    st.markdown('<h2 class="animated-header">🏪 Select an Outlet</h2>', unsafe_allow_html=True)
    cols = st.columns(3)
    
    for idx, outlet in enumerate(outlets.keys()):
        with cols[idx % 3]:
            if st.button(f"🍽️ {outlet}", key=f"outlet_{outlet}", use_container_width=True):
                # Clear cart when switching to a different outlet to avoid KeyError
                if st.session_state.selected_outlet and st.session_state.selected_outlet != outlet:
                    st.session_state.cart = {}
                st.session_state.selected_outlet = outlet
                # Ice cream animation for Snapeats
                if outlet == "Snapeats":
                    st.snow()  # Ice cream-like animation
                # Rolls falling animation for Kathi House
                elif outlet == "Kathi House":
                    st.balloons()  # Rolls animation
                # Tea cups falling for Chai Ok
                elif outlet == "Chai Ok":
                    # Custom tea cup falling animation
                    tea_html = '<div style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; pointer-events: none; z-index: 999; overflow: hidden;">'
                    for i in range(15):
                        tea_html += f'<div class="falling-tea" style="left: {i*6.67}%; animation-delay: {i*0.3}s;">☕</div>'
                    tea_html += '</div>'
                    st.markdown(tea_html, unsafe_allow_html=True)
                else:
                    st.balloons()  # Animation effect
    
    # Menu and ordering
    if st.session_state.selected_outlet:
        outlet_name = st.session_state.selected_outlet
        menu = outlets[outlet_name]
        
        st.markdown("---")
        # Special header for Snapeats with ice cream emoji
        if outlet_name == "Snapeats":
            st.markdown(f'<h2 class="menu-header">🍦 Menu - {outlet_name} 🍦</h2>', unsafe_allow_html=True)
            st.info("🍦 **Famous for Ice Cream!** Try our delicious ice cream varieties!")
        # Special header for Kathi House with rolls emoji
        elif outlet_name == "Kathi House":
            st.markdown(f'<h2 class="menu-header">🌯 Menu - {outlet_name} 🌯</h2>', unsafe_allow_html=True)
            st.info("🌯 **Famous for Rolls!** Our crispy and delicious rolls are a must-try!")
        # Special header for Chai Ok with tea emoji
        elif outlet_name == "Chai Ok":
            st.markdown(f'<h2 class="menu-header">☕ Menu - {outlet_name} ☕</h2>', unsafe_allow_html=True)
            st.info("☕ **Famous for Tea & Coffee!** Our hot beverages are the best!")
        else:
            st.markdown(f'<h2 class="menu-header">📋 Menu - {outlet_name}</h2>', unsafe_allow_html=True)
        
        # Display menu with add to cart options
        cols = st.columns(2)
        for idx, (item, price) in enumerate(menu.items()):
            with cols[idx % 2]:
                st.markdown('<div class="animated-card">', unsafe_allow_html=True)
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.markdown(f'<span class="price-tag">**{item}** - ₹{price}</span>', unsafe_allow_html=True)
                with col2:
                    qty = st.number_input("Qty", min_value=0, max_value=10, value=0, 
                                         key=f"qty_{item}", label_visibility="collapsed")
                with col3:
                    if st.button("➕", key=f"add_{item}", help=f"Add {item}"):
                        if qty > 0:
                            st.session_state.cart[item] = qty
                            st.success(f"✨ Added {qty}x {item}")
                st.markdown('</div>', unsafe_allow_html=True)
        
        # Display cart
        if st.session_state.cart:
            st.markdown("---")
            st.markdown('<h2 class="menu-header">🛒 Your Cart</h2>', unsafe_allow_html=True)
            
            cart_items = []
            for item, qty in st.session_state.cart.items():
                price = menu[item]
                cart_items.append({"Item": item, "Quantity": qty, "Price": f"₹{price}", "Total": f"₹{price * qty}"})
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.markdown(f'<div class="cart-item">🍴 <span class="menu-item-icon">{item}</span> x{qty} - ₹{price} each = ₹{price * qty}</div>', unsafe_allow_html=True)
                with col2:
                    st.write("")
                with col3:
                    if st.button("🗑️", key=f"remove_{item}", help=f"Remove {item}"):
                        del st.session_state.cart[item]
                        st.rerun()
            
            # Calculate totals
            bill_before, bill_after, discount_percent, freebie = calculate_bill(st.session_state.cart, menu)
            
            st.markdown("---")
            col1, col2 = st.columns(2)
            with col1:
                st.metric("💵 Subtotal", f"₹{bill_before:.2f}")
                if discount_percent > 0:
                    st.metric("🎉 Discount", f"- {discount_percent}%", delta=f"-₹{bill_before - bill_after:.2f}")
                if freebie:
                    st.info(f"🎁 **Free:** {freebie}")
            with col2:
                st.markdown(f'<div class="total-amount"><h3>💰 Total: ₹{bill_after:.2f}</h3></div>', unsafe_allow_html=True)
            
            # Delivery details
            st.markdown("---")
            st.markdown('<h2 class="animated-header">📍 Delivery Details</h2>', unsafe_allow_html=True)
            col1, col2 = st.columns(2)
            with col1:
                hostel_no = st.text_input("🏠 Hostel Number (e.g., c11, d5)")
            with col2:
                room_no = st.text_input("🚪 Room Number")
            
            # Show delivery agent
            if hostel_no:
                if hostel_no.lower() in delivery_agents:
                    st.markdown(f'<div class="delivery-agent-badge">✅ <b>Your delivery agent:</b> {delivery_agents[hostel_no.lower()]}</div>', unsafe_allow_html=True)
                else:
                    st.warning("⚠️ Sorry, we don't deliver to your hostel. Please pick up from the outlet.")
            
            # Payment method
            st.markdown("---")
            st.markdown('<h2 class="menu-header">💳 Payment Method</h2>', unsafe_allow_html=True)
            payment_method = st.radio("Choose payment method", ["💰 Cash on Delivery", "🏦 Online Payment"], horizontal=True)
            
            # UPI ID input for online payment
            upi_id = ""
            if "Online Payment" in payment_method:
                upi_id = st.text_input("📱 Enter Your UPI ID", placeholder="e.g., yourname@okaxis")
            
            # Place order button
            if st.button("🎉 Place Order", type="primary", use_container_width=True):
                if not st.session_state.customer_name:
                    st.error("❌ Please enter your name in the sidebar")
                elif not hostel_no or not room_no:
                    st.error("❌ Please enter hostel and room number")
                else:
                    st.session_state.order_placed = True
                    st.session_state.payment_method = payment_method
                    st.session_state.hostel_no = hostel_no
                    st.session_state.room_no = room_no
                    st.session_state.bill_before = bill_before
                    st.session_state.bill_after = bill_after
                    st.session_state.discount_percent = discount_percent
                    st.session_state.freebie = freebie
                    
                    # Save bill payment data
                    save_bill_payment(
                        customer_name=st.session_state.customer_name,
                        outlet=outlet_name,
                        items=dict(st.session_state.cart),
                        subtotal=bill_before,
                        discount=bill_before - bill_after,
                        discount_percent=discount_percent,
                        freebie=freebie,
                        total=bill_after,
                        payment_method=payment_method,
                        hostel_no=hostel_no,
                        room_no=room_no,
                        upi_id=upi_id
                    )
                    
                    st.balloons()  # Celebration animation
                    st.rerun()

else:
    # Order confirmation page with animation
    if st.session_state.page == "Order":
        st.markdown('<div class="order-success">', unsafe_allow_html=True)
        st.success("🎉✨ Order Placed Successfully! ✨🎉")
        st.balloons()
        
        st.markdown('<h2 class="rainbow-header">📄 Order Receipt</h2>', unsafe_allow_html=True)
        st.write(f"👤 **Customer:** {st.session_state.customer_name}")
        st.write(f"🏪 **Outlet:** {st.session_state.selected_outlet}")
        st.write(f"📍 **Delivery Address:** Hostel {st.session_state.hostel_no.upper()}, Room {st.session_state.room_no}")
        
        st.markdown("---")
        st.markdown('<h3 class="menu-header">📋 Order Items:</h3>', unsafe_allow_html=True)
        menu = outlets[st.session_state.selected_outlet]
        for item, qty in st.session_state.cart.items():
            st.markdown(f'<div class="cart-item">🍴 <span class="menu-item-icon">{item}</span> x{qty} - ₹{menu[item] * qty}</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.write(f"💵 **Subtotal:** ₹{st.session_state.bill_before:.2f}")
        if st.session_state.discount_percent > 0:
            st.write(f"🎉 **Discount Applied:** {st.session_state.discount_percent}%")
        if st.session_state.freebie:
            st.write(f"🎁 **Freebie:** {st.session_state.freebie}")
        st.markdown(f'<div class="total-amount"><h3>💰 Total Payable: ₹{st.session_state.bill_after:.2f}</h3></div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Show payment method
        if "Online Payment" in st.session_state.payment_method:
            st.markdown('<h2 class="menu-header">💳 Complete Your Payment</h2>', unsafe_allow_html=True)
            st.write("Scan the QR code below to pay:")
            qr_image = generate_qr_code(st.session_state.bill_after)
            col1, col2, col3 = st.columns([1, 1, 1])
            with col2:
                st.markdown('<div class="qr-code-container">', unsafe_allow_html=True)
                st.image(qr_image, width=250)
                st.markdown('</div>', unsafe_allow_html=True)
            st.info("✅ After payment, your order will be processed!")
        else:
            st.markdown('<h2 class="menu-header">💰 Cash on Delivery</h2>', unsafe_allow_html=True)
            st.info("💵 Please keep cash ready. Pay when you receive your order!")
        
        # Delivery agent info
        if st.session_state.hostel_no.lower() in delivery_agents:
            st.markdown(f'<div class="delivery-agent-badge">🚴 <b>Delivery Agent:</b> {delivery_agents[st.session_state.hostel_no.lower()]}</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        if st.button("🔄 Place Another Order", type="primary", use_container_width=True):
            st.balloons()
            st.session_state.cart = {}
            st.session_state.selected_outlet = None
            st.session_state.order_placed = False
            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
