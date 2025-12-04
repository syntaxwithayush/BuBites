# 📊 BUBites Payment System - Utilities Guide

## Overview
This document explains all the utility scripts available for managing and analyzing UPI payments.

---

## 1. 🌐 Main Web Application
**File:** `app website.py`

### Features:
- Place food orders from multiple outlets
- Choose payment method (Cash/Online UPI)
- Enter UPI ID for online payments
- View bill history in the app
- QR code generation for UPI payments

### Run:
```bash
python -m streamlit run "app website.py"
```
Access at: `http://localhost:8501`

---

## 2. 📱 Export UPI IDs to CSV
**File:** `export_upi_ids.py`

### What it does:
- Exports all online UPI payments to a CSV file
- Creates `upi_payments.csv` with columns:
  - Sr.No
  - Timestamp
  - Customer Name
  - UPI ID
  - Outlet
  - Amount (₹)
  - Status

### Run:
```bash
python export_upi_ids.py
```

### Output Example:
```
✅ CSV file created: upi_payments.csv
📊 Total online payments with UPI: 5
💰 Total revenue from online payments: ₹2,450.00
```

---

## 3. 🔍 UPI ID Lookup System
**File:** `upi_lookup.py`

### What it does:
- Interactive search for UPI IDs
- Shows all transactions for a specific UPI ID
- Displays customer name, outlet, amount, date
- Calculates total amount for that UPI ID

### Run:
```bash
python upi_lookup.py
```

### Example:
```
Enter UPI ID to search: ayush@okaxis
✅ Found 3 payment(s) for UPI ID: ayush@okaxis

📋 Payment #1:
   📅 Date/Time:     2025-11-29 19:31:03
   👤 Customer:      Ayush
   🏪 Outlet:        Snapeats
   💰 Amount:        ₹135.00
   
   📊 Total Amount: ₹450.00
```

---

## 4. 📊 Payment Analytics Dashboard
**File:** `payment_analytics.py`

### What it does:
- Overall revenue statistics
- Payment method breakdown (Online vs Cash)
- Outlet-wise revenue analysis
- Top customers by transaction amount
- Customer statistics (unique vs repeat)

### Run:
```bash
python payment_analytics.py
```

### Output Includes:
```
📈 OVERALL SUMMARY
  Total Orders:              50
  Total Revenue:             ₹15,450.00
  Average Order Value:       ₹309.00

💳 PAYMENT METHOD BREAKDOWN
  Online Payments (UPI):     45 orders (90%)
  Cash on Delivery:          5 orders (10%)

🏪 OUTLET-WISE REVENUE
  Snapeats:                  ₹5,200.00
  Kathi House:               ₹4,300.00
  ...

📱 ONLINE PAYMENTS WITH UPI IDs
  Top Customers (by amount):
    1. Ayush - ₹1,450.00 (ayush@okaxis)
    2. Priya - ₹1,200.00 (priya@idfcbank)
```

---

## 5. 📋 View Bill History (Terminal)
**File:** `view_bill_history.py`

### What it does:
- Displays all bills in formatted terminal output
- Shows customer details, items ordered, payment info
- Calculates total revenue

### Run:
```bash
python view_bill_history.py
```

---

## 6. 📁 Bill Payment Data Storage
**File:** `bill_payments.json`

### Structure:
```json
[
  {
    "timestamp": "2025-11-29 19:31:03",
    "customer_name": "Ayush",
    "outlet": "Snapeats",
    "items": {"Ice Cream": 3},
    "subtotal": 135.00,
    "discount_percent": 0,
    "discount_amount": 0.00,
    "total_amount": 135.00,
    "payment_method": "🏦 Online Payment",
    "upi_id": "ayush@okaxis",
    "delivery_address": "Hostel C11, Room 1119",
    "status": "Completed"
  }
]
```

---

## 📊 Quick Reference Commands

| Purpose | Command |
|---------|---------|
| Run Web App | `python -m streamlit run "app website.py"` |
| Export UPI to CSV | `python export_upi_ids.py` |
| Search UPI ID | `python upi_lookup.py` |
| View Analytics | `python payment_analytics.py` |
| View Bill History | `python view_bill_history.py` |

---

## 💡 Usage Scenarios

### Scenario 1: Customer paid via UPI, need to verify payment
1. Run `python upi_lookup.py`
2. Enter customer's UPI ID
3. View all transactions with that UPI ID

### Scenario 2: Need to generate accounting report
1. Run `python export_upi_ids.py`
2. Opens `upi_payments.csv` in Excel/Sheets
3. Ready for accounting/tax purposes

### Scenario 3: Check daily sales report
1. Run `python payment_analytics.py`
2. View revenue breakdown by outlet and payment method
3. See top customers for the period

### Scenario 4: View individual bill details
1. Go to Web App → "📊 View Bill History"
2. Expand bill to see all details
3. Or run `python view_bill_history.py`

---

## 🎯 Features Summary

✅ **Automatic Payment Recording** - All bills saved to JSON
✅ **UPI ID Tracking** - Capture customer UPI for online payments
✅ **CSV Export** - Export data for accounting
✅ **Interactive Lookup** - Search UPI IDs easily
✅ **Analytics Dashboard** - View revenue insights
✅ **Web Interface** - View history directly in app
✅ **Command Line Tools** - Terminal access to all data

---

## 📝 Notes

- UPI ID is **only captured for Online Payments**
- All data is stored locally in `bill_payments.json`
- CSV export includes only online payments with UPI IDs
- Analytics dashboard includes all payment methods
- Timestamps are in `YYYY-MM-DD HH:MM:SS` format

---

**Made with ❤️ for BUBites Food Services**
