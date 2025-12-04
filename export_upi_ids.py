import json
import csv
import os
from datetime import datetime

def export_upi_ids_to_csv():
    """Export all UPI IDs from online payments to a CSV file"""
    bills_file = "bill_payments.json"
    csv_file = "upi_payments.csv"
    
    if not os.path.exists(bills_file):
        print("❌ No bill history found. No orders have been placed yet.")
        return
    
    with open(bills_file, 'r') as f:
        bills = json.load(f)
    
    # Filter online payments with UPI IDs
    upi_payments = [bill for bill in bills if bill.get('payment_method') == '🏦 Online Payment' and bill.get('upi_id')]
    
    if not upi_payments:
        print("❌ No online payments with UPI IDs found.")
        return
    
    # Write to CSV
    with open(csv_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Sr.No', 'Timestamp', 'Customer Name', 'UPI ID', 'Outlet', 'Amount', 'Status'])
        
        for idx, bill in enumerate(upi_payments, 1):
            writer.writerow([
                idx,
                bill['timestamp'],
                bill['customer_name'],
                bill['upi_id'],
                bill['outlet'],
                f"{bill['total_amount']:.2f}",
                bill['status']
            ])
    
    print(f"\n✅ CSV file created: {csv_file}")
    print(f"📊 Total online payments with UPI: {len(upi_payments)}")
    print(f"💰 Total revenue from online payments: ₹{sum(bill['total_amount'] for bill in upi_payments):.2f}\n")

if __name__ == "__main__":
    export_upi_ids_to_csv()
