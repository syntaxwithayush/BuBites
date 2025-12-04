import json
import os

def add_demo_orders():
    """Add demo orders with UPI IDs to test the system"""
    bills_file = "bill_payments.json"
    
    demo_orders = [
        {
            "timestamp": "2025-11-29 14:15:32",
            "customer_name": "Priya Sharma",
            "outlet": "Kathi House",
            "items": {"Paneer Schezwan Rolls": 2, "Chole Bhature": 1},
            "subtotal": 300.00,
            "discount_percent": 10,
            "discount_amount": 30.00,
            "freebie": "",
            "total_amount": 270.00,
            "payment_method": "🏦 Online Payment",
            "delivery_address": "Hostel D3, Room 305",
            "upi_id": "priya.sharma@okaxis",
            "status": "Completed"
        },
        {
            "timestamp": "2025-11-29 15:45:10",
            "customer_name": "Rohit Kumar",
            "outlet": "Chai Ok",
            "items": {"Cold Coffee": 2, "Veg Burger": 1},
            "subtotal": 230.00,
            "discount_percent": 0,
            "discount_amount": 0.00,
            "freebie": "",
            "total_amount": 230.00,
            "payment_method": "💰 Cash on Delivery",
            "delivery_address": "Hostel C8, Room 812",
            "upi_id": "",
            "status": "Completed"
        },
        {
            "timestamp": "2025-11-29 16:20:45",
            "customer_name": "Ananya Singh",
            "outlet": "Snapeats",
            "items": {"Veg Momos Steamed": 1, "Ice Cream": 2},
            "subtotal": 243.00,
            "discount_percent": 10,
            "discount_amount": 24.30,
            "freebie": "",
            "total_amount": 218.70,
            "payment_method": "🏦 Online Payment",
            "delivery_address": "Hostel D1, Room 102",
            "upi_id": "ananya.singh@idfcbank",
            "status": "Completed"
        },
        {
            "timestamp": "2025-11-29 17:30:15",
            "customer_name": "Vikram Patel",
            "outlet": "Quench",
            "items": {"Banana Shake": 1, "Veg Paneer Wrap": 2},
            "subtotal": 250.00,
            "discount_percent": 10,
            "discount_amount": 25.00,
            "freebie": "",
            "total_amount": 225.00,
            "payment_method": "🏦 Online Payment",
            "delivery_address": "Hostel C11, Room 1101",
            "upi_id": "vikram.patel@okaxis",
            "status": "Completed"
        }
    ]
    
    # Load existing bills
    if os.path.exists(bills_file):
        with open(bills_file, 'r') as f:
            bills = json.load(f)
    else:
        bills = []
    
    # Add demo orders
    bills.extend(demo_orders)
    
    # Save back
    with open(bills_file, 'w') as f:
        json.dump(bills, f, indent=4)
    
    print("✅ Demo orders added successfully!")
    print(f"📊 Total bills now: {len(bills)}")
    print(f"💰 Total revenue: ₹{sum(bill['total_amount'] for bill in bills):.2f}")

if __name__ == "__main__":
    add_demo_orders()
