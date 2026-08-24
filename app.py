import streamlit as st

# -----------------------------
# STOCK DATA
# -----------------------------

if "stock" not in st.session_state:
    st.session_state.stock = {}


# -----------------------------
# ADD PRODUCT
# -----------------------------

def add_product():
    name = st.session_state.product_name.strip()

    if not name:
        st.error("Please enter a product name.")
        return

    if name in st.session_state.stock:
        st.warning("Product already exists.")
        return

    quantity = st.session_state.product_quantity
    price = st.session_state.product_price

    if quantity < 0:
        st.error("Quantity cannot be negative.")
        return

    if price < 0:
        st.error("Price cannot be negative.")
        return

    st.session_state.stock[name] = {
        "quantity": quantity,
        "price": price
    }

    st.success("Product added successfully!")


# -----------------------------
# ADD STOCK
# -----------------------------

def add_stock():
    name = st.session_state.add_stock_product
    quantity = st.session_state.add_stock_quantity

    if quantity <= 0:
        st.error("Quantity must be greater than 0.")
        return

    st.session_state.stock[name]["quantity"] += quantity

    st.success("Stock updated successfully!")


# -----------------------------
# SELL PRODUCT
# -----------------------------

def sell_product():
    name = st.session_state.sell_product_name
    quantity = st.session_state.sell_quantity

    if quantity <= 0:
        st.error("Quantity must be greater than 0.")
        return

    current_quantity = st.session_state.stock[name]["quantity"]

    if quantity > current_quantity:
        st.error("Not enough stock available.")
        return

    st.session_state.stock[name]["quantity"] -= quantity

    st.success("Sale recorded successfully!")


# -----------------------------
# PAGE
# -----------------------------

st.title("📦 Business Stock Record System")

st.write("Manage your products, stock levels, and sales.")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Add Product",
        "View Stock",
        "Add Stock",
        "Sell Product",
        "Search Product",
        "Low Stock"
    ]
)


# -----------------------------
# ADD PRODUCT PAGE
# -----------------------------

if menu == "Add Product":

    st.header("➕ Add Product")

    st.text_input(
        "Product name",
        key="product_name"
    )

    st.number_input(
        "Quantity",
        min_value=0,
        step=1,
        key="product_quantity"
    )

    st.number_input(
        "Price (₦)",
        min_value=0.0,
        step=100.0,
        key="product_price"
    )

    st.button(
        "Add Product",
        on_click=add_product
    )


# -----------------------------
# VIEW STOCK
# -----------------------------

elif menu == "View Stock":

    st.header("📋 Stock Record")

    if not st.session_state.stock:
        st.info("No products in stock.")

    else:
        for name, details in st.session_state.stock.items():

            st.write(f"### {name}")

            col1, col2 = st.columns(2)

            with col1:
                st.write(f"Quantity: {details['quantity']}")

            with col2:
                st.write(f"Price: ₦{details['price']:,.2f}")

            st.divider()


# -----------------------------
# ADD STOCK
# -----------------------------

elif menu == "Add Stock":

    st.header("📦 Add Stock")

    if not st.session_state.stock:
        st.info("No products available.")

    else:

        st.selectbox(
            "Select product",
            list(st.session_state.stock.keys()),
            key="add_stock_product"
        )

        st.number_input(
            "Quantity to add",
            min_value=1,
            step=1,
            key="add_stock_quantity"
        )

        st.button(
            "Add Stock",
            on_click=add_stock
        )


# -----------------------------
# SELL PRODUCT
# -----------------------------

elif menu == "Sell Product":

    st.header("🛒 Sell Product")

    if not st.session_state.stock:
        st.info("No products available.")

    else:

        st.selectbox(
            "Select product",
            list(st.session_state.stock.keys()),
            key="sell_product_name"
        )

        st.number_input(
            "Quantity sold",
            min_value=1,
            step=1,
            key="sell_quantity"
        )

        st.button(
            "Record Sale",
            on_click=sell_product
        )


# -----------------------------
# SEARCH PRODUCT
# -----------------------------

elif menu == "Search Product":

    st.header("🔎 Search Product")

    name = st.text_input("Enter product name")

    if st.button("Search"):

        if name in st.session_state.stock:

            product = st.session_state.stock[name]

            st.success("Product found!")

            st.write(f"**Name:** {name}")
            st.write(f"**Quantity:** {product['quantity']}")
            st.write(f"**Price:** ₦{product['price']:,.2f}")

        else:
            st.error("Product not found.")


# -----------------------------
# LOW STOCK
# -----------------------------

elif menu == "Low Stock":

    st.header("⚠️ Low Stock")

    found = False

    for name, details in st.session_state.stock.items():

        if details["quantity"] <= 5:

            st.warning(
                f"{name}: {details['quantity']} left"
            )

            found = True

    if not found:
        st.success("No products are low in stock.")