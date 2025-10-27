from sqlalchemy.orm import Session
from models import Customer, PaymentMethod, Product, DiamondDetails, Purchase

# ---- Customers ----
def add_customer(session: Session, full_name, address, phone, email=None, tax_id=None):
    c = Customer(full_name=full_name, email=email, tax_id=tax_id)
    c.address = address
    c.phone = phone
    session.add(c)
    session.commit()
    session.refresh(c)
    return c

def add_payment_method(session: Session, customer, method_type, card_brand=None, card_last4=None,
                       card_token_plain=None, expiry_month=None, expiry_year=None, name_on_card=None):
    pm = PaymentMethod(
        customer=customer,
        method_type=method_type,
        card_brand=card_brand,
        card_last4=card_last4,
        expiry_month=expiry_month,
        expiry_year=expiry_year,
        name_on_card=name_on_card
    )
    if card_token_plain:
        pm.card_token = card_token_plain
    session.add(pm)
    session.commit()
    session.refresh(pm)
    return pm

# ---- Products ----
def add_product(session: Session, name, product_type, purity, price, sku, diamond_info=None):
    existing = session.query(Product).filter_by(sku=sku).first()
    if existing:
        print(f"Product with SKU {sku} already exists — using existing record.")
        return existing
    p = Product(name=name, product_type=product_type, purity=purity, price=price, sku=sku)
    session.add(p)
    session.commit()
    if diamond_info:
        dd = DiamondDetails(product_id=p.id, **diamond_info)
        session.add(dd)
        session.commit()
    session.refresh(p)
    return p

# ---- Purchases ----
def record_purchase(session: Session, customer, product, quantity, tax_amount, payment_method=None, payment_reference=None):
    total_price = round(product.price * quantity + (tax_amount or 0), 2)
    pur = Purchase(
        customer=customer,
        product=product,
        quantity=quantity,
        total_price=total_price,
        tax_amount=tax_amount,
        payment_method_id=(payment_method.id if payment_method else None),
        payment_reference=payment_reference
    )
    session.add(pur)
    session.commit()
    session.refresh(pur)
    return pur

# ---- Customer Summary ----
def customer_summary(session: Session, customer_id):
    cust = session.get(Customer, customer_id)
    if not cust:
        return None
    data = {
        "id": cust.id,
        "full_name": cust.full_name,
        "email": cust.email,
        "address": cust.address,
        "phone": cust.phone,
        "tax_id": cust.tax_id,
        "payments": [],
        "purchases": []
    }
    for pm in cust.payments:
        data["payments"].append({
            "id": pm.id,
            "type": pm.method_type,
            "card_brand": pm.card_brand,
            "card_last4": pm.card_last4,
            "card_token_present": bool(pm._card_token),
            "expiry_month": pm.expiry_month,
            "expiry_year": pm.expiry_year,
            "is_default": pm.is_default
        })
    for pur in cust.purchases:
        prod = pur.product
        diamond = prod.diamond
        product_summary = {
            "product_id": prod.id,
            "name": prod.name,
            "type": prod.product_type,
            "purity": prod.purity,
            "price": prod.price,
        }
        if diamond:
            product_summary["diamond"] = {
                "carat": diamond.carat,
                "clarity": diamond.clarity,
                "color_grade": diamond.color_grade,
                "cut_grade": diamond.cut_grade
            }
        data["purchases"].append({
            "purchase_id": pur.id,
            "product": product_summary,
            "quantity": pur.quantity,
            "total_price": pur.total_price,
            "tax_amount": pur.tax_amount,
            "payment_reference": pur.payment_reference,
            "purchase_date": pur.purchase_date.isoformat()
        })
    return data
