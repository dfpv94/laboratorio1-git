
from sqlalchemy import (
    create_engine,
    Column,
    Integer,
    String,
    Float,
    ForeignKey,
    select
)

from sqlalchemy.orm import (
    declarative_base,
    relationship,
    Session
)


Base = declarative_base()


# ==========================================
# 1. CATEGORY MODEL
# ==========================================

class Category(Base):

    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)

    products = relationship(
        "Product",
        back_populates="category",
        cascade="all, delete-orphan"
    )


# ==========================================
# 2. PRODUCT MODEL
# ==========================================

class Product(Base):

    __tablename__ = "products"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    price = Column(Float, nullable=False)

    category_id = Column(
        Integer,
        ForeignKey("categories.id"),
        nullable=False
    )

    category = relationship(
        "Category",
        back_populates="products"
    )


# ==========================================
# 3. DATABASE CONNECTION
# ==========================================

engine = create_engine("sqlite:///:memory:")

Base.metadata.create_all(engine)


# ==========================================
# 4. CRUD OPERATIONS
# ==========================================

# CREATE CATEGORY

def create_category(session, name):

    category = Category(name=name)

    session.add(category)
    session.commit()

    return category


# CREATE PRODUCT

def create_product(session, name, price, category):

    product = Product(
        name=name,
        price=price,
        category=category
    )

    session.add(product)
    session.commit()

    return product


# READ PRODUCTS BY CATEGORY

def get_products_by_category(session, category_id):

    statement = (
        select(Product)
        .where(Product.category_id == category_id)
        .order_by(Product.id)
    )

    return session.scalars(statement).all()


# UPDATE PRODUCT CATEGORY

def update_product_category(session, product_id, category_id):

    product = session.get(Product, product_id)
    category = session.get(Category, category_id)

    if product is None:
        raise ValueError("Product not found")

    if category is None:
        raise ValueError("Category not found")

    product.category = category

    session.commit()


# DELETE CATEGORY AND RELATED PRODUCTS

def delete_category(session, category_id):

    category = session.get(Category, category_id)

    if category is None:
        raise ValueError("Category not found")

    session.delete(category)
    session.commit()


# DISPLAY ALL CATEGORIES AND PRODUCTS

def show_database(session):

    categories = session.scalars(
        select(Category).order_by(Category.id)
    ).all()

    for category in categories:

        print(f"\nCategory: {category.name}")

        products = get_products_by_category(
            session, category.id
        )

        for product in products:

            print(
                f"ID: {product.id} | "
                f"Name: {product.name} | "
                f"Price: {product.price:.2f}"
            )


# ==========================================
# 5. TESTING CRUD OPERATIONS
# ==========================================

if __name__ == "__main__":

    with Session(engine) as session:

        # CREATE

        print("=== 1. CREATE ===")

        electronics = create_category(
            session, "Electronics"
        )

        books = create_category(
            session, "Books"
        )

        laptop = create_product(
            session, "Laptop", 1200.0, electronics
        )

        phone = create_product(
            session, "Phone", 800.0, electronics
        )

        python_book = create_product(
            session, "Python Book", 50.0, books
        )

        electronics_id = electronics.id
        books_id = books.id
        laptop_id = laptop.id
        phone_id = phone.id
        book_id = python_book.id

        print("Categories and products created.")

        assert len(
            get_products_by_category(session, electronics_id)
        ) == 2

        assert len(
            get_products_by_category(session, books_id)
        ) == 1


        # READ

        print("\n=== 2. READ ===")

        show_database(session)


        # UPDATE

        print("\n=== 3. UPDATE ===")

        update_product_category(
            session,
            phone_id,
            books_id
        )

        print("Phone moved from Electronics to Books.")

        assert session.get(
            Product, phone_id
        ).category_id == books_id

        assert len(
            get_products_by_category(session, electronics_id)
        ) == 1

        assert len(
            get_products_by_category(session, books_id)
        ) == 2

        show_database(session)


        # DELETE

        print("\n=== 4. DELETE ===")

        delete_category(session, books_id)

        print("Books category deleted.")
        print("All related products deleted.")

        assert session.get(Category, books_id) is None

        assert session.get(Product, phone_id) is None
        assert session.get(Product, book_id) is None

        assert session.get(Product, laptop_id) is not None

        show_database(session)


        # FINAL CHECK

        categories = session.scalars(
            select(Category)
        ).all()

        products = session.scalars(
            select(Product)
        ).all()

        print("\n=== FINAL DATABASE STATE ===")

        print("Total categories:", len(categories))
        print("Total products:", len(products))

        assert len(categories) == 1
        assert len(products) == 1

        print("\n=== ALL TESTS PASSED ===")

