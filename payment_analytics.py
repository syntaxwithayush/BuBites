import json
import os
from datetime import datetime

def payment_analytics():
    """Display payment analytics and statistics"""
    bills_file = "bill_payments.json"
    
    if not os.path.exists(bills_file):
        print("❌ No bill history found.")
        return
    
    with open(bills_file, 'r') as f:
        bills = json.load(f)
    
    # Separate payments by method
    online_payments = [bill for bill in bills if bill.get('payment_method') == '🏦 Online Payment']
    cash_payments = [bill for bill in bills if bill.get('payment_method') == '💰 Cash on Delivery']
    
    # Calculate statistics
    total_bills = len(bills)
    total_revenue = sum(bill['total_amount'] for bill in bills)
    avg_order_value = total_revenue / total_bills if total_bills > 0 else 0
    
    online_revenue = sum(bill['total_amount'] for bill in online_payments)
    cash_revenue = sum(bill['total_amount'] for bill in cash_payments)
    
    total_discount = sum(bill['discount_amount'] for bill in bills)
    
    # Outlet-wise revenue
    outlet_revenue = {}
    for bill in bills:
        outlet = bill['outlet']
        outlet_revenue[outlet] = outlet_revenue.get(outlet, 0) + bill['total_amount']
    
    # Display analytics
    print("\n" + "="*80)
    print("📊 PAYMENT ANALYTICS DASHBOARD".center(80))
    print("="*80 + "\n")
    
    # Overall Summary
    print("📈 OVERALL SUMMARY")
    print("-" * 80)
    print(f"  Total Orders:              {total_bills}")
    print(f"  Total Revenue:             ₹{total_revenue:.2f}")
    print(f"  Average Order Value:       ₹{avg_order_value:.2f}")
    print(f"  Total Discounts Given:     ₹{total_discount:.2f}\n")
    
    # Payment Method Breakdown
    print("💳 PAYMENT METHOD BREAKDOWN")
    print("-" * 80)
    print(f"  Online Payments (UPI):")
    print(f"    • Count:                 {len(online_payments)}")
    print(f"    • Revenue:               ₹{online_revenue:.2f}")
    print(f"    • Percentage:            {(len(online_payments)/total_bills*100):.1f}%\n")
    
    print(f"  Cash on Delivery:")
    print(f"    • Count:                 {len(cash_payments)}")
    print(f"    • Revenue:               ₹{cash_revenue:.2f}")
    print(f"    • Percentage:            {(len(cash_payments)/total_bills*100):.1f}%\n")
    
    # Outlet-wise Revenue
    print("🏪 OUTLET-WISE REVENUE")
    print("-" * 80)
    for outlet, revenue in sorted(outlet_revenue.items(), key=lambda x: x[1], reverse=True):
        outlet_orders = len([bill for bill in bills if bill['outlet'] == outlet])
        print(f"  {outlet:20} ₹{revenue:10.2f}  ({outlet_orders} orders)")
    print()
    
    # Online Payments with UPI IDs
    print("📱 ONLINE PAYMENTS WITH UPI IDs")
    print("-" * 80)
    if online_payments:
        print(f"  Total UPI Transactions:    {len(online_payments)}")
        print(f"  UPI Revenue:               ₹{online_revenue:.2f}\n")
        
        print("  Top Customers (by amount):")
        top_customers = sorted(online_payments, key=lambda x: x['total_amount'], reverse=True)[:5]
        for idx, bill in enumerate(top_customers, 1):
            upi_id = bill.get('upi_id', 'N/A')
            print(f"    {idx}. {bill['customer_name']:20} - ₹{bill['total_amount']:8.2f}  ({upi_id})")
        print()
    else:
        print("  No online payments recorded yet.\n")
    
    # Customer Statistics
    unique_customers = len(set(bill['customer_name'] for bill in bills))
    print("👥 CUSTOMER STATISTICS")
    print("-" * 80)
    print(f"  Unique Customers:          {unique_customers}")
    print(f"  Repeat Customers:          {total_bills - unique_customers}")
    print()
    
    print("="*80 + "\n")

if __name__ == "__main__":
    payment_analytics()
