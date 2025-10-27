import pandas as pd
from IPython.display import display

def display_customer_summary_table(customer):
    print(f"Customer Name: {customer['full_name']}")
    print(f"Email: {customer['email']}")
    print(f"Address: {customer['address']}")
    print(f"Phone: {customer['phone']}")
    print(f"Tax ID: {customer['tax_id']}\n")

    # Purchases Table
    purchase_data = []
    for p in customer["purchases"]:
        prod = p["product"]
        purchase_data.append({
            "Purchase ID": p["purchase_id"],
            "Product Name": prod["name"],
            "Type": prod["type"],
            "Purity": prod.get("purity", "N/A"),
            "Price (£)": prod["price"],
            "Carat": prod.get("diamond", {}).get("carat", "N/A"),
            "Clarity": prod.get("diamond", {}).get("clarity", "N/A"),
            "Color Grade": prod.get("diamond", {}).get("color_grade", "N/A"),
            "Cut Grade": prod.get("diamond", {}).get("cut_grade", "N/A"),
            "Quantity": p["quantity"],
            "Tax (£)": p["tax_amount"],
            "Total (£)": p["total_price"],
            "Date": p["purchase_date"][:10]
        })
    purchase_df = pd.DataFrame(purchase_data)
    display(purchase_df)

    # Payments Table
    payment_data = []
    for pay in customer["payments"]:
        payment_data.append({
            "Payment ID": pay["id"],
            "Type": pay["type"],
            "Card Brand": pay["card_brand"],
            "Last 4 Digits": pay["card_last4"],
            "Expiry": f"{pay['expiry_month']}/{pay['expiry_year']}",
            "Default": pay["is_default"]
        })
    payment_df = pd.DataFrame(payment_data)
    print("\nPayment Details:")
    display(payment_df)
