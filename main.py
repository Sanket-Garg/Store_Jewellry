from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from config import DATABASE_URL
from models import Base
from crud import add_customer, add_payment_method, add_product, record_purchase, customer_summary
from display_utils import display_customer_summary_table

# DB Engine
engine = create_engine(DATABASE_URL, echo=False, future=True)
Base.metadata.create_all(engine)

# ---- Demo / Example ----
with Session(engine) as sess:
    # Add demo customer, payment, products, purchase
    c = add_customer(sess, "Sanket Garg", "123 Jewel Lane, City, Country", "+44 7700 900000",
                     email="sanket@example.com", tax_id="GB999999999")
    pm = add_payment_method(sess, c, method_type="card", card_brand="Visa", card_last4="4242",
                            card_token_plain="tok_sample_from_gateway_abc123", expiry_month=12, expiry_year=2027,
                            name_on_card="Sanket Garg")
    p1 = add_product(sess, "Gold Ring - Classic", "ring", "18k", 250.00, "GR-18-001")
    p2 = add_product(sess, "Diamond Pendant", "diamond", "18k", 1200.00, "DP-18-005",
                     diamond_info={"carat": 0.75, "clarity": "VS2", "color_grade": "G", "cut_grade": "Very Good"})
    pur = record_purchase(sess, c, p2, quantity=1, tax_amount=72.0, payment_method=pm, payment_reference="gw_ref_2025_0001")

    cust_data = customer_summary(sess, c.id)
    print("✅ Customer summary (decrypted & tabulated):\n")
    display_customer_summary_table(cust_data)
