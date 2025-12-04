import json
import os
from datetime import datetime

def view_bill_history():
    """Display all bill payments in a readable format"""
    bills_file = "bill_payments.json"
    
    if not os.path.exists(bills_file):
        print("❌ No bill history found. No orders have been placed yet.")
        return
    
    with open(bills_file, 'r') as f:
        bills = json.load(f)
    
    print("\n" + "="*80)
    print("📊 BILL PAYMENT HISTORY".center(80))
    print("="*80 + "\n")
    
    for idx, bill in enumerate(bills, 1):
        print(f"📋 Bill #{idx}")
        print("-" * 80)
        print(f"  📅 Timestamp:      {bill['timestamp']}")
        print(f"  👤 Customer:       {bill['customer_name']}")
        print(f"  🏪 Outlet:         {bill['outlet']}")
        print(f"  📍 Address:        {bill['delivery_address']}")
        
        print(f"\n  📦 Items Ordered:")
        for item, qty in bill['items'].items():
            print(f"     • {item} x{qty}")
        
        print(f"\n  💰 Payment Details:")
        print(f"     Subtotal:       ₹{bill['subtotal']:.2f}")
        print(f"     Discount:       {bill['discount_percent']}% (-₹{bill['discount_amount']:.2f})")
        if bill['freebie']:
            print(f"     Freebie:        {bill['freebie']}")
        print(f"     Total Amount:   ₹{bill['total_amount']:.2f}")
        
        print(f"\n  💳 Payment Method: {bill['payment_method']}")
        if bill.get('upi_id'):
            print(f"  📱 UPI ID:         {bill['upi_id']}")
        print(f"  ✅ Status:         {bill['status']}")
        print("\n")
    
    print("="*80)
    print(f"Total Bills: {len(bills)}")
    total_revenue = sum(bill['total_amount'] for bill in bills)
    print(f"Total Revenue: ₹{total_revenue:.2f}")
    print("="*80 + "\n")

if __name__ == "__main__":
    view_bill_history()
