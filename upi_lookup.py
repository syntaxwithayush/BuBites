import json
import os

def search_upi_id():
    """Search for a specific UPI ID in the payment history"""
    bills_file = "bill_payments.json"
    
    if not os.path.exists(bills_file):
        print("❌ No bill history found.")
        return
    
    with open(bills_file, 'r') as f:
        bills = json.load(f)
    
    print("\n" + "="*80)
    print("🔍 UPI ID LOOKUP SYSTEM".center(80))
    print("="*80 + "\n")
    
    while True:
        search_query = input("Enter UPI ID to search (or 'quit' to exit): ").strip()
        
        if search_query.lower() == 'quit':
            print("\n👋 Thank you for using UPI Lookup!\n")
            break
        
        # Search for matching UPI IDs
        matching_bills = [bill for bill in bills if search_query.lower() in bill.get('upi_id', '').lower()]
        
        if not matching_bills:
            print(f"❌ No payments found for UPI ID: {search_query}\n")
            continue
        
        print(f"\n✅ Found {len(matching_bills)} payment(s) for UPI ID: {search_query}")
        print("-" * 80)
        
        total_amount = 0
        for idx, bill in enumerate(matching_bills, 1):
            print(f"\n📋 Payment #{idx}:")
            print(f"   📅 Date/Time:     {bill['timestamp']}")
            print(f"   👤 Customer:      {bill['customer_name']}")
            print(f"   🏪 Outlet:        {bill['outlet']}")
            print(f"   📍 Address:       {bill['delivery_address']}")
            print(f"   💰 Amount:        ₹{bill['total_amount']:.2f}")
            print(f"   💳 Status:        {bill['status']}")
            total_amount += bill['total_amount']
        
        print(f"\n   📊 Total Amount: ₹{total_amount:.2f}")
        print("-" * 80 + "\n")

if __name__ == "__main__":
    search_upi_id()
