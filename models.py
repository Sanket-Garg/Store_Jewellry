from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean, Text
from sqlalchemy.orm import declarative_base, relationship
from config import fernet
from typing import Optional

Base = declarative_base()

class Customer(Base):
    __tablename__ = "customers"
    id = Column(Integer, primary_key=True)
    full_name = Column(String(200), nullable=False)
    _address = Column("address", Text, nullable=True)
    _phone = Column("phone", String(256), nullable=True)
    email = Column(String(200), nullable=True)
    tax_id = Column(String(100), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    payments = relationship("PaymentMethod", back_populates="customer", cascade="all, delete-orphan")
    purchases = relationship("Purchase", back_populates="customer", cascade="all, delete-orphan")

    @property
    def address(self) -> Optional[str]:
        return None if self._address is None else fernet.decrypt(self._address.encode()).decode()
    @address.setter
    def address(self, value: Optional[str]):
        self._address = None if value is None else fernet.encrypt(value.encode()).decode()

    @property
    def phone(self) -> Optional[str]:
        return None if self._phone is None else fernet.decrypt(self._phone.encode()).decode()
    @phone.setter
    def phone(self, value: Optional[str]):
        self._phone = None if value is None else fernet.encrypt(value.encode()).decode()


class PaymentMethod(Base):
    __tablename__ = "payment_methods"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    method_type = Column(String(50), nullable=False)
    card_brand = Column(String(50), nullable=True)
    card_last4 = Column(String(4), nullable=True)
    _card_token = Column("card_token", Text, nullable=True)
    expiry_month = Column(Integer, nullable=True)
    expiry_year = Column(Integer, nullable=True)
    name_on_card = Column(String(200), nullable=True)
    is_default = Column(Boolean, default=False)
    customer = relationship("Customer", back_populates="payments")

    @property
    def card_token(self) -> Optional[str]:
        return None if self._card_token is None else fernet.decrypt(self._card_token.encode()).decode()
    @card_token.setter
    def card_token(self, value: Optional[str]):
        self._card_token = None if value is None else fernet.encrypt(value.encode()).decode()


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True)
    sku = Column(String(100), nullable=True, unique=True)
    name = Column(String(300), nullable=False)
    product_type = Column(String(100), nullable=False)
    purity = Column(String(50), nullable=True)
    price = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)

    diamond = relationship("DiamondDetails", uselist=False, back_populates="product")
    purchases = relationship("Purchase", back_populates="product")
    resales = relationship("ResaleTransaction", back_populates="customer")


class DiamondDetails(Base):
    __tablename__ = "diamond_details"
    id = Column(Integer, primary_key=True)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    carat = Column(Float, nullable=True)
    clarity = Column(String(50), nullable=True)
    color_grade = Column(String(50), nullable=True)
    cut_grade = Column(String(50), nullable=True)
    product = relationship("Product", back_populates="diamond")


class Purchase(Base):
    __tablename__ = "purchases"
    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=False)
    product_id = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity = Column(Integer, default=1)
    total_price = Column(Float, nullable=False)
    tax_amount = Column(Float, nullable=True)
    payment_method_id = Column(Integer, ForeignKey("payment_methods.id"), nullable=True)
    payment_reference = Column(String(300), nullable=True)
    purchase_date = Column(DateTime, default=datetime.utcnow)

    customer = relationship("Customer", back_populates="purchases")
    product = relationship("Product", back_populates="purchases")
