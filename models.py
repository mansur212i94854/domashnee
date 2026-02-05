from sqlalchemy import create_engine, Integer, String, Float, ForeignKey   
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship

Base = declarative_base()

class Product():
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    product_name: Mapped[str] = mapped_column(String, nullable=False)
    price: Mapped[float] = mapped_column(Float, default=0)
    quantity: Mapped[int] = mapped_column(Integer, default=0)

class Order():
    __tablename__ ='orders'

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    quantity: Mapped[int] = mapped_column(Integer, nullable=True)

    product_id: Mapped[int] = mapped_column(Integer, ForeignKey('products.id'), nullable=False)
    product = relationship('Product', back_populates='orders')