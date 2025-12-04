import streamlit as st
import qrcode
from PIL import Image
import io
import json
from datetime import datetime
import os

# Page configuration
st.set_page_config(page_title="BUBites - Order Food", page_icon="🍔", layout="wide")

# Custom CSS for animations
st.markdown("""
<style>
@keyframes fadeIn {
    from { opacity: 0; }
    to { opacity: 1; }
}

.animated-header {
    animation: fadeIn 0.8s ease-out;
    font-weight: bold;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.rainbow-header {
    animation: fadeIn 0.8s ease-out;
    font-weight: bold;
    font-size: 2.5rem;
    background: linear-gradient(90deg, #ff006e, #ff5500, #ffbe0b, #00d2d3, #667eea);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.animated-card {
    border-radius: 10px;
    padding: 15px;
    transition: all 0.3s ease;
    border: 2px solid #ff006e;
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f4b 100%);
}

.cart-item {
    transition: all 0.3s ease;
    padding: 10px;
    border-left: 4px solid #ff006e;
    border-radius: 5px;
    background: #0a0e27;
}
</style>
""", unsafe_allow_html=True)

# Menu data
outlets = {
    "Snapeats": 
    {"Hot Coffee":45, "Masala Chai Kulhad":30, "Veg Sandwich":69,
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

def save_bill_payment(customer_name, outlet, items, subtotal, discount, discount_percent, freebie, total, payment_method, hostel_no, room_no, upi_id=""):
    """Save bill payment details to a JSON file"""
    bills_file = "bill_payments.json"
    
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
    
    if os.path.exists(bills_file):
        with open(bills_file, 'r') as f:
            try:
                bills = json.load(f)
            except json.JSONDecodeError:
                bills = []
    else:
        bills = []
    
    bills.append(bill_record)
    
    with open(bills_file, 'w') as f:
        json.dump(bills, f, indent=4)

# Initialize session state
if 'cart' not in st.session_state:
    st.session_state.cart = {}
if 'customer_name' not in st.session_state:
    st.session_state.customer_name = ""
if 'selected_outlet' not in st.session_state:
    st.session_state.selected_outlet = None
if 'order_placed' not in st.session_state:
    st.session_state.order_placed = False

# Header
st.markdown('<h1 class="rainbow-header">🍔 BUBites Food Services 🍔</h1>', unsafe_allow_html=True)
st.markdown("---")

# Sidebar for customer info
with st.sidebar:
    st.markdown('<h2 class="animated-header">👤 Customer Information</h2>', unsafe_allow_html=True)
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

# Animated welcome message
with st.container():
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown('<h3 class="animated-header">👋 Welcome to Your Favorite Food Delivery App! 👋</h3>', unsafe_allow_html=True)

if not st.session_state.order_placed:
    # Outlet selection
    st.markdown('<h2 class="animated-header">🏪 Select an Outlet</h2>', unsafe_allow_html=True)
    cols = st.columns(3)
    
    for idx, outlet in enumerate(outlets.keys()):
        with cols[idx % 3]:
            if st.button(f"🍽️ {outlet}", key=f"outlet_{outlet}", use_container_width=True):
                if st.session_state.selected_outlet and st.session_state.selected_outlet != outlet:
                    st.session_state.cart = {}
                st.session_state.selected_outlet = outlet
                st.balloons()
    
    # Menu and ordering
    if st.session_state.selected_outlet:
        outlet_name = st.session_state.selected_outlet
        menu = outlets[outlet_name]
        
        st.markdown("---")
        st.markdown(f'<h2 class="animated-header">📋 Menu - {outlet_name}</h2>', unsafe_allow_html=True)
        
        cols = st.columns(2)
        for idx, (item, price) in enumerate(menu.items()):
            with cols[idx % 2]:
                st.markdown('<div class="animated-card">', unsafe_allow_html=True)
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.markdown(f'**{item}** - ₹{price}')
                with col2:
                    qty = st.number_input("Qty", min_value=0, max_value=10, value=0, 
                                         key=f"qty_{item}", label_visibility="collapsed")
                with col3:
                    if st.button("➕", key=f"add_{item}"):
                        if qty > 0:
                            st.session_state.cart[item] = qty
                            st.success(f"✨ Added {qty}x {item}")
                st.markdown('</div>', unsafe_allow_html=True)
        
        # Display cart
        if st.session_state.cart:
            st.markdown("---")
            st.markdown('<h2 class="animated-header">🛒 Your Cart</h2>', unsafe_allow_html=True)
            
            for item, qty in st.session_state.cart.items():
                price = menu[item]
                col1, col2, col3 = st.columns([3, 1, 1])
                with col1:
                    st.markdown(f'<div class="cart-item">🍴 {item} x{qty} - ₹{price} each = ₹{price * qty}</div>', unsafe_allow_html=True)
                with col2:
                    st.write("")
                with col3:
                    if st.button("🗑️", key=f"remove_{item}"):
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
                st.markdown(f'<div style="font-size: 24px; color: #00d2d3;"><b>💰 Total: ₹{bill_after:.2f}</b></div>', unsafe_allow_html=True)
            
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
                    st.markdown(f'<div style="background: #1a1f4b; padding: 10px; border-radius: 5px;">✅ <b>Your delivery agent:</b> {delivery_agents[hostel_no.lower()]}</div>', unsafe_allow_html=True)
                else:
                    st.warning("⚠️ Sorry, we don't deliver to your hostel.")
            
            # Payment method
            st.markdown("---")
            st.markdown('<h2 class="animated-header">💳 Payment Method</h2>', unsafe_allow_html=True)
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
                    
                    st.balloons()
                    st.rerun()

else:
    # Order confirmation page
    st.markdown('<div style="background: linear-gradient(135deg, #0a0e27 0%, #1a1f4b 100%); padding: 20px; border-radius: 10px;">', unsafe_allow_html=True)
    st.success("🎉✨ Order Placed Successfully! ✨🎉")
    st.balloons()
    
    st.markdown('<h2 class="rainbow-header">📄 Order Receipt</h2>', unsafe_allow_html=True)
    st.write(f"👤 **Customer:** {st.session_state.customer_name}")
    st.write(f"🏪 **Outlet:** {st.session_state.selected_outlet}")
    st.write(f"📍 **Delivery Address:** Hostel {st.session_state.hostel_no.upper()}, Room {st.session_state.room_no}")
    
    st.markdown("---")
    st.markdown('<h3 class="animated-header">📋 Order Items:</h3>', unsafe_allow_html=True)
    menu = outlets[st.session_state.selected_outlet]
    for item, qty in st.session_state.cart.items():
        st.markdown(f'<div class="cart-item">🍴 {item} x{qty} - ₹{menu[item] * qty}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    st.write(f"💵 **Subtotal:** ₹{st.session_state.bill_before:.2f}")
    if st.session_state.discount_percent > 0:
        st.write(f"🎉 **Discount Applied:** {st.session_state.discount_percent}%")
    if st.session_state.freebie:
        st.write(f"🎁 **Freebie:** {st.session_state.freebie}")
    st.markdown(f'<div style="font-size: 24px; color: #00d2d3;"><b>💰 Total Payable: ₹{st.session_state.bill_after:.2f}</b></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Show payment method
    if "Online Payment" in st.session_state.payment_method:
        st.markdown('<h2 class="animated-header">💳 Complete Your Payment</h2>', unsafe_allow_html=True)
        st.write("Scan the QR code below to pay:")
        qr_image = generate_qr_code(st.session_state.bill_after)
        col1, col2, col3 = st.columns([1, 1, 1])
        with col2:
            st.image(qr_image, width=250)
        st.info("✅ After payment, your order will be processed!")
    else:
        st.markdown('<h2 class="animated-header">💰 Cash on Delivery</h2>', unsafe_allow_html=True)
        st.info("💵 Please keep cash ready. Pay when you receive your order!")
    
    # Delivery agent info
    if st.session_state.hostel_no.lower() in delivery_agents:
        st.markdown(f'<div style="background: #1a1f4b; padding: 10px; border-radius: 5px;">🚴 <b>Delivery Agent:</b> {delivery_agents[st.session_state.hostel_no.lower()]}</div>', unsafe_allow_html=True)
    
    st.markdown("---")
    if st.button("🔄 Place Another Order", type="primary", use_container_width=True):
        st.balloons()
        st.session_state.cart = {}
        st.session_state.selected_outlet = None
        st.session_state.order_placed = False
        st.rerun()
    
    st.markdown('</div>', unsafe_allow_html=True)
