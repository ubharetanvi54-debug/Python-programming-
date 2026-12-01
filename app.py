
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="Brew & Bites Cafe",
    page_icon="☕",
    layout="centered"
)

# Cafe Heading
st.title("☕ BREW & BITES CAFE")
st.subheader("Welcome! Order your favourite food and drinks.")
st.divider()

# Menu and Prices
menu = {
    1: ("Cappuccino", 120),
    2: ("Cold Coffee", 100),
    3: ("Veg Sandwich", 80),
    4: ("French Fries", 70),
    5: ("Chocolate Brownie", 90),
    6: ("Masala Tea", 40)
}

# Display Menu
st.header("📋 Cafe Menu")

for item, details in menu.items():
    st.write(f"**{item}. {details[0]}** — ₹{details[1]}")

st.divider()

# Customer Order
st.header("🛒 Place Your Order")

if "order" not in st.session_state:
    st.session_state.order = {}

selected_item = st.selectbox(
    "Select an item",
    options=list(menu.keys()),
    format_func=lambda x: f"{menu[x][0]} - ₹{menu[x][1]}"
)

quantity = st.number_input(
    "Enter quantity",
    min_value=1,
    max_value=100,
    value=1,
    step=1
)

# Add Item Button
if st.button("➕ Add to Order"):
    if selected_item in st.session_state.order:
        st.session_state.order[selected_item] += quantity
    else:
        st.session_state.order[selected_item] = quantity

    st.success(f"{menu[selected_item][0]} added to your order!")

# Display Invoice
st.divider()
st.header("🧾 Final Invoice")

if st.session_state.order:

    total = 0

    for item, qty in st.session_state.order.items():
        name, price = menu[item]
        amount = price * qty
        total += amount

        st.write(
            f"**{name}** × {qty} = ₹{amount}"
        )

    st.divider()

    st.subheader(f"Total Amount: ₹{total}")

    # Clear Order Button
    if st.button("🗑️ Clear Order"):
        st.session_state.order = {}
        st.rerun()

    st.success("Thank you! Visit Again ☕")

else:
    st.info("Your order is empty. Please add items from the menu.")

