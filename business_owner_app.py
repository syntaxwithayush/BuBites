import streamlit as st
import json
import os
from datetime import datetime
import pandas as pd

# Page configuration
st.set_page_config(page_title="BUBites - Business Dashboard", page_icon="📊", layout="wide")

# Custom CSS
st.markdown("""
<style>
.dashboard-header {
    font-weight: bold;
    font-size: 2.5rem;
    background: linear-gradient(90deg, #667eea, #764ba2);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.stat-card {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: 20px;
    border-radius: 10px;
    color: white;
    text-align: center;
}

.bill-container {
    background: #0a0e27;
    padding: 15px;
    border-radius: 10px;
    border-left: 4px solid #667eea;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)

# Password for business owner
OWNER_PASSWORD = "bubites123"

# Initialize session state
if 'authenticated' not in st.session_state:
    st.session_state.authenticated = False

def load_bills():
    """Load all bills from JSON file"""
    bills_file = "bill_payments.json"
    
    if not os.path.exists(bills_file):
        return []
    
    with open(bills_file, 'r') as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def login_page():
    """Display login page"""
    st.markdown('<h1 class="dashboard-header">🔐 Business Owner Login</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.markdown("### Welcome to BUBites Business Dashboard")
        st.write("Please enter your password to access the analytics and payment management system.")
        
        password = st.text_input("Enter Password:", type="password")
        
        if st.button("🔓 Login", use_container_width=True):
            if password == OWNER_PASSWORD:
                st.session_state.authenticated = True
                st.success("✅ Login Successful!")
                st.rerun()
            else:
                st.error("❌ Incorrect Password!")

def dashboard_page():
    """Display business dashboard"""
    
    # Header with logout
    col1, col2 = st.columns([5, 1])
    with col1:
        st.markdown('<h1 class="dashboard-header">📊 BUBites Business Dashboard</h1>', unsafe_allow_html=True)
    with col2:
        if st.button("🚪 Logout"):
            st.session_state.authenticated = False
            st.rerun()
    
    st.markdown("---")
    
    # Load bills
    bills = load_bills()
    
    if not bills:
        st.info("❌ No orders recorded yet.")
        return
    
    # Summary Statistics
    st.markdown("### 📈 Summary Statistics")
    
    total_bills = len(bills)
    total_revenue = sum(bill['total_amount'] for bill in bills)
    avg_order = total_revenue / total_bills if total_bills > 0 else 0
    total_discount = sum(bill['discount_amount'] for bill in bills)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f'<div class="stat-card"><h3>📋</h3><h2>{total_bills}</h2><p>Total Orders</p></div>', unsafe_allow_html=True)
    with col2:
        st.markdown(f'<div class="stat-card"><h3>💰</h3><h2>₹{total_revenue:.0f}</h2><p>Total Revenue</p></div>', unsafe_allow_html=True)
    with col3:
        st.markdown(f'<div class="stat-card"><h3>📊</h3><h2>₹{avg_order:.0f}</h2><p>Avg Order Value</p></div>', unsafe_allow_html=True)
    with col4:
        st.markdown(f'<div class="stat-card"><h3>🎉</h3><h2>₹{total_discount:.0f}</h2><p>Discounts Given</p></div>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Payment Method Breakdown
    st.markdown("### 💳 Payment Method Breakdown")
    
    online_payments = [bill for bill in bills if bill.get('payment_method') == '🏦 Online Payment']
    cash_payments = [bill for bill in bills if bill.get('payment_method') == '💰 Cash on Delivery']
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        **🏦 Online Payments (UPI):**
        - Count: {len(online_payments)} orders
        - Revenue: ₹{sum(bill['total_amount'] for bill in online_payments):.2f}
        - Percentage: {len(online_payments)/total_bills*100:.1f}%
        """)
    
    with col2:
        st.markdown(f"""
        **💰 Cash on Delivery:**
        - Count: {len(cash_payments)} orders
        - Revenue: ₹{sum(bill['total_amount'] for bill in cash_payments):.2f}
        - Percentage: {len(cash_payments)/total_bills*100:.1f}%
        """)
    
    st.markdown("---")
    
    # Outlet-wise Revenue
    st.markdown("### 🏪 Outlet-wise Revenue")
    
    outlet_revenue = {}
    for bill in bills:
        outlet = bill['outlet']
        outlet_revenue[outlet] = outlet_revenue.get(outlet, 0) + bill['total_amount']
    
    for outlet, revenue in sorted(outlet_revenue.items(), key=lambda x: x[1], reverse=True):
        outlet_orders = len([bill for bill in bills if bill['outlet'] == outlet])
        st.markdown(f"**{outlet}:** ₹{revenue:.2f} ({outlet_orders} orders)")
    
    st.markdown("---")
    
    # UPI Payments
    st.markdown("### 📱 UPI Payments with Customer Details")
    
    upi_payments = [bill for bill in bills if bill.get('payment_method') == '🏦 Online Payment' and bill.get('upi_id')]
    
    if upi_payments:
        st.write(f"**Total UPI Transactions:** {len(upi_payments)}")
        
        for idx, bill in enumerate(upi_payments, 1):
            with st.expander(f"#{idx} - {bill['customer_name']} | ₹{bill['total_amount']:.2f}"):
                col1, col2 = st.columns(2)
                
                with col1:
                    st.write(f"**👤 Customer Name:** {bill['customer_name']}")
                    st.write(f"**📱 UPI ID:** `{bill['upi_id']}`")
                    st.write(f"**🏪 Outlet:** {bill['outlet']}")
                    st.write(f"**📍 Address:** {bill['delivery_address']}")
                
                with col2:
                    st.write(f"**📅 Date/Time:** {bill['timestamp']}")
                    st.write(f"**💰 Amount:** ₹{bill['total_amount']:.2f}")
                    st.write(f"**✅ Status:** {bill['status']}")
                
                st.markdown("**Items Ordered:**")
                items_text = ""
                for item, qty in bill['items'].items():
                    items_text += f"• {item} x{qty}\n"
                st.markdown(items_text)
    else:
        st.info("No UPI payments recorded yet.")
    
    st.markdown("---")
    
    # All Bills Details
    st.markdown("### 📋 All Orders Details")
    
    for idx, bill in enumerate(bills, 1):
        with st.expander(f"Bill #{idx} - {bill['customer_name']} | ₹{bill['total_amount']:.2f} | {bill['timestamp']}"):
            col1, col2 = st.columns(2)
            
            with col1:
                st.write(f"**👤 Customer:** {bill['customer_name']}")
                st.write(f"**🏪 Outlet:** {bill['outlet']}")
                st.write(f"**📍 Address:** {bill['delivery_address']}")
                st.write(f"**💳 Payment Method:** {bill['payment_method']}")
                if bill.get('upi_id'):
                    st.write(f"**📱 UPI ID:** `{bill['upi_id']}`")
            
            with col2:
                st.write(f"**📅 Date/Time:** {bill['timestamp']}")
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
                st.markdown(f"**Total: ₹{bill['total_amount']:.2f}**")
    
    st.markdown("---")
    
    # Export Data
    st.markdown("### 📥 Export Data")
    
    if st.button("📊 Export All Bills to CSV"):
        df = pd.DataFrame(bills)
        csv = df.to_csv(index=False)
        st.download_button(
            label="📥 Download CSV",
            data=csv,
            file_name=f"bubites_bills_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            mime="text/csv"
        )
    
    st.markdown("---")
    
    # Customer Statistics
    st.markdown("### 👥 Customer Statistics")
    
    unique_customers = len(set(bill['customer_name'] for bill in bills))
    repeat_customers = total_bills - unique_customers
    
    col1, col2 = st.columns(2)
    with col1:
        st.write(f"**Unique Customers:** {unique_customers}")
    with col2:
        st.write(f"**Repeat Customers:** {repeat_customers}")

# Main app logic
if st.session_state.authenticated:
    dashboard_page()
else:
    login_page()
