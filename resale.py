# resale.py
from sqlalchemy import Column, Integer, Float, String, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from models import Base
import pandas as pd

# ================================
# Database model for Resale
# ================================
class ResaleTransaction(Base):
    __tablename__ = "resale_transactions"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"))
    product_id = Column(Integer, ForeignKey("products.id"))
    weight_grams = Column(Float, nullable=False)
    metal_type = Column(String, nullable=False)  # gold, silver, diamond
    market_rate = Column(Float, nullable=False)  # per gram or per carat
    commission_rate = Column(Float, nullable=False, default=0.05)
    resale_value = Column(Float, nullable=False)
    commission_amount = Column(Float, nullable=False)
    final_amount = Column(Float, nullable=False)
    resale_date = Column(DateTime, default=datetime.utcnow)

    customer = relationship("Customer", back_populates="resales")
    product = relationship("Product")

# Add relationship to Customer model
# (In models.py, add:  resales = relationship("ResaleTransaction", back_populates="customer"))

# ================================
# Helper functions
# ================================
def record_resale(session, customer, product, weight_grams, market_rate, commission_rate=0.05):
    """Record a resale transaction for a customer."""
    metal_type = product.type
    purity_factor = 0.75 if product.purity == "18k" else 1.0  # simple example

    resale_value = weight_grams * market_rate * purity_factor
    commission_amount = resale_value * commission_rate
    final_amount = resale_value - commission_amount

    resale = ResaleTransaction(
        customer_id=customer.id,
        product_id=product.id,
        weight_grams=weight_grams,
        metal_type=metal_type,
        market_rate=market_rate,
        commission_rate=commission_rate,
        resale_value=resale_value,
        commission_amount=commission_amount,
        final_amount=final_amount,
    )
    session.add(resale)
    session.commit()
    return resale


def show_resale_summary(session, customer_id):
    """Show resale history of a customer in table format."""
    resales = session.query(ResaleTransaction).filter_by(customer_id=customer_id).all()
    if not resales:
        print("No resale transactions found.")
        return None

    data = [{
        "Resale ID": r.id,
        "Metal": r.metal_type,
        "Weight (g)": r.weight_grams,
        "Market Rate": r.market_rate,
        "Resale Value": r.resale_value,
        "Commission (%)": r.commission_rate * 100,
        "Commission Amount": r.commission_amount,
        "Final Amount": r.final_amount,
        "Date": r.resale_date.strftime("%Y-%m-%d %H:%M"),
    } for r in resales]

    df = pd.DataFrame(data)
    return df
