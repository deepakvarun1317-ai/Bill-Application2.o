import streamlit as st
import datetime
import json
import os

# -----------------------------
# CONFIGURATION
# -----------------------------
RESTAURANT_NAME = "NATURE'S CORNER RESTAURANT"
LOGO_URL = "https://img.freepik.com/premium-vector/nature-restaurant-logo-template_535345-1048.jpg"  # 🍃 NATURE'S CORNER RESTAURANT LOGO
TOKEN_FILE = "token_store.json"

# -----------------------------
# USER DATABASE
# -----------------------------
users_db = {
    "varun": "tinda",
    "user1": "1111",
    "user2": "2222"
}

# -----------------------------
# MENU ITEMS (Full, Medium, Half)
# -----------------------------
menu = {
    "Chicken Pizza": {"Large": 220, "Medium": 80, "Small": 119},
    "Chicken Fried Rice": {"Full": 220, "Medium": 0, "Half": 0},
    "Paneer Butter Masala": {"Full": 180, "Medium": 150, "Half": 110},
    "Veg Fried Rice": {"Full": 150, "Medium": 0, "Half": 0},
    "Paneer Fried Rice": {"Full": 180, "Medium": 0, "Half": 0},
    "Chilly Garlic Fried Rice": {"Full": 180, "Medium": 0, "Half": 0},
    "Schezwan Fried Rice": {"Full": 160, "Medium": 0, "Half": 0},
    "Steam Veg Momos": {"Full": 120, "Medium": 0, "Half": 0},
    "Fried Veg Momos": {"Full": 140, "Medium": 0, "Half": 0},
    "Steam Paneer Momos": {"Full": 160, "Medium": 0, "Half": 0},
    "Fried Paneer Momos": {"Full": 180, "Medium": 0, "Half": 0},
    "Kurkure Veg Momos":  {"Full": 150, "Medium": 0, "Half": 0},
    "Kurkure Paneer Momos": {"Full": 190, "Medium": 0, "Half": 0},
    "Tandoori Veg Momos": {"Full": 150, "Medium": 0, "Half": 0},
    "Tandoori Paneer Momos": {"Full": 190, "Medium": 0, "Half": 0},
    "Steam Chicken Momos": {"Full": 150, "Medium": 0, "Half": 0},
    "Fried Chicken Momos": {"Full": 180, "Medium": 0, "Half": 0},
    "Tandoori Chicken Momos": {"Full": 190, "Medium": 0, "Half": 0},
    "Kurkure Chicken Momos": {"Full": 210, "Medium": 0, "Half": 0},
    "Egg Fried Rice": {"Full": 160, "Medium": 0, "Half": 0},
    "Veg Noodles": {"Full": 130, "Medium": 0, "Half": 0},
    "Paneer Noodles": {"Full": 180, "Medium": 0, "Half": 0},
    "Chilly Garlic Noodles": {"Full": 180, "Medium": 0, "Half": 0},
    "Schezwan Noodles": {"Full": 160, "Medium": 0, "Half": 0},
    "Hakka Noodles": {"Full": 140, "Medium": 0, "Half": 0},
    "Egg Noodles": {"Full": 160, "Medium": 0, "Half": 0},
    "Chicken Noodles": {"Full": 210, "Medium": 0, "Half": 0},
    "Honey Chilly Potato": {"Full": 180, "Medium": 0, "Half": 0},
    "Chilly Potato": {"Full": 160, "Medium": 0, "Half": 0},
    "Chilly Paneer Gravy": {"Full": 190, "Medium": 0, "Half": 0},
    "Chilly Paneer Dry": {"Full": 170, "Medium": 0, "Half": 0},
    "Chilly Mushroom Gravy": {"Full": 210, "Medium": 0, "Half": 0},
    "Chilly Mushroom Dry": {"Full": 190, "Medium": 0, "Half": 0},
    "Manchurian Gravy": {"Full": 190, "Medium": 0, "Half": 0},
    "Manchurian Dry": {"Full": 170, "Medium": 0, "Half": 0},
    "Chicken Manchurian Gravy 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Chicken Manchurian Dry 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Chilly Chicken Gravy 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Chilly Chicken Dry 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Chicken 65 8 Pcs 240": {"Full": 270, "Medium": 0, "Half": 0},
    "Crispy Fried Chicken 4/8 Pcs": {"Full": 490, "Medium": 0, "Half": 310},
    "Chicken Lolipop 4/8 Pcs": {"Full": 450, "Medium": 0, "Half": 270},
    "Crispy Chicken Tangdi 4/8 Pcs": {"Full": 450, "Medium": 0, "Half": 270},
    "Pasta Red Sauce": {"Full": 180, "Medium": 0, "Half": 0},
    "Pasta White Sauce": {"Full": 200, "Medium": 0, "Half": 0},
    "Pasta Mix Sauce": {"Full": 220, "Medium": 0, "Half": 0},
    "Onion Pizza": {"Large": 160, "Medium": 129, "Small": 89},
    "Capsicum Pizza": {"Large": 160, "Medium": 129, "Small": 89},
    "Margareta Pizza": {"Large": 160, "Medium": 129, "Small": 89},
    "Paneer Pizza": {"Large": 170, "Medium": 139, "Small": 99},
    "Extra Cheese Cost": {"Large": 0, "Medium": 0, "Small": 50},
    "Veg Burger": {"Full": 80, "Medium": 0, "Half": 0},
    "Cheese Veg Burger": {"Full": 100, "Medium": 0, "Half": 0},
    "Veg Grilled Sandwich": {"Full": 140, "Medium": 0, "Half": 0},
    "Cheese Grilled Veg Sandwich": {"Full": 160, "Medium": 0, "Half": 0},
    "Plain Tandoori Roti": {"Cost": 15},
    "Butter Tandoori Roti": {"Cost": 18},
    "Plain Naan": {"Cost": 40},
    "Butter Naan": {"Cost": 42},
    "Stuffed Naan": {"Cost": 60},
    "Garlic Naan": {"Cost": 60},
    "Missi Roti": {"Cost": 40},
    "Rumali Roti": {"Cost": 20},
    "Laccha Paratha": {"Cost": 50},
    "Makki Roti": {"Cost": 40},
    "Stuffed Paratha": {"Cost": 70},
    "Boondi Raita": {"Cost": 90},
    "Mix Veg Raita": {"Cost": 90},
    "Plain Curd": {"Cost": 80},
    "Virgin Mojito": {"Cost": 129},
    "Mint Mojito": {"Cost": 149},
    "Mango Lassi": {"Cost": 139},
    "Strawberry Lassi": {"Cost": 139},
    "Sweet Lassi": {"Cost": 129},
    "Masala Chaach": {"Cost": 100},
    "Cold Coffee": {"Cost": 100},
    "Diet Mix With Sprouts, Sweet Corn chana With Paneer ": {"Cost": 130},
    "Boiled Chicken With Green Salad": {"Cost": 200},
    "Gulaab Jamun 2 Pcs": {"Cost": 50},
    "Plain Papad": {"Cost": 20},
    "Masala Papad": {"Cost": 40},
    "French Fries": {"Cost": 60},
    "Masala Peanut": {"Cost": 70},
    "Plain Rice": {"Cost": 130},
    "Jeera Rice": {"Cost": 150},
    "Matar Paulao": {"Cost": 180},
    "Chilly Paneer With Rice": {"Cost": 179},
    "Chilly Paneer With Noodles": {"Cost": 179},
    "Manchurian With Rice": {"Cost": 179},
    "Manchurian With Noodles": {"Cost": 179},
    "Rajma Rice": {"Cost": 160},
    "Chole Rice": {"Cost": 140},
    "Kadhi Rice": {"Cost": 140},
    "Chilly Chicken With Rice": {"Full": 310, "Medium": 0, "Half": 0},
    "Chilly Chicken With Noodles": {"Full": 310, "Medium": 0, "Half": 0},
    "Chicken Manchurian With Rice": {"Full": 310, "Medium": 0, "Half": 0},
    "Chicken Manchurian With Noodles": {"Full": 310, "Medium": 0, "Half": 0},
    "Egg Curry With Rice": {"Full": 270, "Medium": 0, "Half": 0},
    "Pav Bhaji": {"Cost": 130},
    "Vada Pao": {"Cost": 80},
    "Idly Sambar": {"Cost": 130},
    "Vada Sambar": {"Cost": 130},
    "Masala Dosa": {"Cost": 160},
    "Onion Masala Dosa": {"Cost": 160},
    "Utpam": {"Cost": 180},
    "Coffee": {"Cost": 30},
    "Tea": {"Cost": 20},
    "Malai Chaap": {"Full": 250, "Medium": 0, "Half": 0},
    "Masala Chaap": {"Full": 250, "Medium": 0, "Half": 0},
    "Afgani Chaap": {"Full": 270, "Medium": 0, "Half": 0},
    "Achari Chaap": {"Full": 250, "Medium": 0, "Half": 0},
    "Soupy Chaap":  {"Full": 260, "Medium": 0, "Half": 0},
    "Chapati Chaap": {"Full": 250, "Medium": 0, "Half": 0},
    "Paneer Tikka": {"Full": 270, "Medium": 0, "Half": 0},
    "Peri-Peri Paneer Tikka": {"Full": 280, "Medium": 0, "Half": 0},
    "Veg Seekh Kabab": {"Full": 229, "Medium": 0, "Half": 0},
    "Mushroom Tikka": {"Full": 150, "Medium": 0, "Half": 0},
    "Chicken Seekh Kabab": {"Full": 240, "Medium": 0, "Half": 0},
    "Tandoori Chicken": {"Full": 510, "Medium": 0, "Half": 310},
    "Spl.Butter Chicken Tandoori": {"Full": 530, "Medium": 0, "Half": 330},
    "Chicken Tikka 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Malai Chicken Tikka 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Chicken Garlic 8 Pcs": {"Full": 310, "Medium": 0, "Half": 0},
    "Malai Chaap Roll": {"Full": 180, "Medium": 0, "Half": 120},
    "Afgani Chaap Roll": {"Full": 180, "Medium": 0, "Half": 120},
    "Chatpata Roll": {"Full": 180, "Medium": 0, "Half": 120},
    "Achari Roll": {"Full": 180, "Medium": 0, "Half": 120},
    "Paneer Tikka Roll": {"Full": 200, "Medium": 0, "Half": 120},
    "Chilly Paneer Roll": {"Full": 200, "Medium": 0, "Half": 120},
    "Mushroom Tikka Roll": {"Full": 280, "Medium": 0, "Half": 170},
    "Peri Peri Paneer Tikka Roll": {"Full": 200, "Medium": 0, "Half": 120},
    "Chicken Tikka Roll": {"Full": 310, "Medium": 0, "Half": 190},
    "Afgani Chicken Roll": {"Full": 310, "Medium": 0, "Half": 190},
    "Chilly Chicken Roll": {"Full": 310, "Medium": 0, "Half": 190},
    "Chicken Seekh Roll": {"Full": 250, "Medium": 0, "Half": 150},
    "Hot & Sour Soup": {"Cost": 95},
    "Manchaow Soup": {"Cost": 95},
    "Sweet Corn Soup": {"Cost": 115},
    "Tomato Soup": {"Cost": 95},
    "Chicken Hot & Sour Soup": {"Cost": 150},
    "Chicken Manchaow Soup": {"Cost": 150},
    "Dal Tadka": {"Full": 210, "Medium": 0, "Half": 0},
    "Dal Handi": {"Full": 250, "Medium": 0, "Half": 0},
    "Rajasthani Dal Tadka Desi Ghee": {"Full": 280, "Medium": 0, "Half": 0},
    "Dal Makhni": {"Full": 270, "Medium": 0, "Half": 0},
    "Paneer Lababdaar": {"Full": 310, "Medium": 0, "Half": 0},
    "Shahi Paneer": {"Full": 310, "Medium": 0, "Half": 0},
    "Paneer Butter Masala": {"Full": 310, "Medium": 0, "Half": 0},
    "Paneer Dou Pyaza": {"Full": 310, "Medium": 0, "Half": 0},
    "Kadhai Paneer": {"Full": 310, "Medium": 0, "Half": 0},
    "Paneer Bujji": {"Full": 310, "Medium": 0, "Half": 0},
    "Tawa Chaap Masala": {"Full": 250, "Medium": 0, "Half": 0},
    "Rajma": {"Full": 250, "Medium": 0, "Half": 0},
    "Chhole": {"Full": 250, "Medium": 0, "Half": 0},
    "Mix Veg": {"Full": 280, "Medium": 0, "Half": 0},
    "Matar Mushroom": {"Full": 310, "Medium": 0, "Half": 0},
    "Aaloo Jeera": {"Full": 250, "Medium": 0, "Half": 0},
    "Malai Kofta": {"Full": 310, "Medium": 0, "Half": 0},
    "Palak Paneer(seasonal)": {"Full": 310, "Medium": 0, "Half": 0},
    "Sarso Saag(seasonal)": {"Full": 190, "Medium": 0, "Half": 0},
    "Rajasthani Kadhi Pakoda": {"Full": 220, "Medium": 0, "Half": 0},
    "Butter Chicken": {"Full": 570, "Medium": 0, "Half": 330},
    "Masala Chicken": {"Full": 570, "Medium": 0, "Half": 330},
    "Tawa Chicken": {"Full": 570, "Medium": 0, "Half": 330},
    "Kadhai Chicken": {"Full": 570, "Medium": 0, "Half": 330},
    "Chicken Tikka Masala": {"Full": 570, "Medium": 0, "Half": 330},
    "Chicken Dou Pyaza": {"Full": 570, "Medium": 0, "Half": 330},
    "Egg Curry": {"Full": 230, "Medium": 0, "Half": 0}
}

# -----------------------------
# INITIALIZE SESSION
# -----------------------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user" not in st.session_state:
    st.session_state.user = ""
if "order_items" not in st.session_state:
    st.session_state.order_items = []
if "discount" not in st.session_state:
    st.session_state.discount = 0
if "gst" not in st.session_state:
    st.session_state.gst = 0

# -----------------------------
# TOKEN HANDLING
# -----------------------------
def load_token():
    today = datetime.date.today().isoformat()
    if not os.path.exists(TOKEN_FILE):
        data = {"date": today, "token": 0}
        with open(TOKEN_FILE, "w") as f:
            json.dump(data, f)
        return data
    try:
        with open(TOKEN_FILE, "r") as f:
            data = json.load(f)
    except:
        data = {"date": today, "token": 0}
    if data["date"] != today:
        data = {"date": today, "token": 0}
    return data

def increment_token():
    data = load_token()
    data["token"] += 1
    data["date"] = datetime.date.today().isoformat()
    with open(TOKEN_FILE, "w") as f:
        json.dump(data, f)
    return data["token"]

# -----------------------------
# LOGIN PAGE
# -----------------------------
def login_page():
    col1, col2 = st.columns([1,3])
    with col1:
        st.image(LOGO_URL, width=120)
    with col2:
        st.title(RESTAURANT_NAME)
        st.caption("Fresh. Healthy. Delicious.")

    st.subheader("🔐 Login to Continue")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username in users_db and users_db[username] == password:
            st.session_state.logged_in = True
            st.session_state.user = username
            st.success(f"Welcome {username}!")
        else:
            st.error("Invalid username or password!")

# -----------------------------
# BILLING PAGE
# -----------------------------
def billing_page():
    col1, col2 = st.columns([1,3])
    with col1:
        st.image(LOGO_URL, width=120)
    with col2:
        st.title(RESTAURANT_NAME)
        st.caption("Serving with Taste & Love 💚")

    st.markdown(f"👨‍🍳 Logged in as: *{st.session_state.user}*")

    # Token number
    next_token = load_token()["token"] + 1
    st.markdown(f"### 🧾 Token Number: {next_token}")

    # Billing form
    col1, col2, col3, col4, col5 = st.columns([2,1,1,1,1])
    with col1:
        item_name = st.selectbox("Select Item", list(menu.keys()))
    with col2:
        item_type = st.selectbox("Type", ["Full", "Medium", "Half"])
    with col3:
        qty = st.number_input("Quantity", min_value=1, value=1)
    with col4:
        st.session_state.discount = st.number_input("Discount %", min_value=0, value=0)
    with col5:
        st.session_state.gst = st.number_input("GST %", min_value=0, value=5)

    # Add item
    if st.button("Add Item"):
        price = menu[item_name][item_type]
        total = price * qty
        st.session_state.order_items.append({
            "item": item_name,
            "type": item_type,
            "qty": qty,
            "price": price,
            "total": total
        })
        st.success(f"Added {item_name} ({item_type}) x {qty}")

    # Display order
    if st.session_state.order_items:
        st.subheader("🧾 Order Summary")
        for i, order in enumerate(st.session_state.order_items):
            st.write(f"{i+1}. {order['item']} ({order['type']}) x {order['qty']} @ ₹{order['price']} = ₹{order['total']}")
        delete_index = st.number_input("Delete item number", min_value=1,
                                       max_value=len(st.session_state.order_items), step=1)
        if st.button("Delete Item"):
            removed = st.session_state.order_items.pop(delete_index - 1)
            st.warning(f"Removed {removed['item']} ({removed['type']})")

    # Totals
    total_amount = sum(o["total"] for o in st.session_state.order_items)
    discount_val = total_amount * st.session_state.discount / 100
    after_discount = total_amount - discount_val
    gst_val = after_discount * st.session_state.gst / 100
    grand_total = after_discount + gst_val

    st.markdown(f"### 💰 Grand Total: ₹{grand_total:.2f}")

    # Generate Bill
    if st.session_state.order_items and st.button("Generate Bill"):
        token_no = increment_token()
        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        bill_text = f"{RESTAURANT_NAME}\n"
        bill_text += f"Token: {token_no}\nDate: {now}\nCashier: {st.session_state.user}\n"
        bill_text += "---------------------------------------\n"
        for order in st.session_state.order_items:
            bill_text += f"{order['item']} ({order['type']}) x {order['qty']} = ₹{order['total']}\n"
        bill_text += "---------------------------------------\n"
        bill_text += f"Subtotal: ₹{total_amount:.2f}\n"
        bill_text += f"Discount: {st.session_state.discount}% (-₹{discount_val:.2f})\n"
        bill_text += f"GST: {st.session_state.gst}% (+₹{gst_val:.2f})\n"
        bill_text += f"Total: ₹{grand_total:.2f}\n"
        bill_text += "---------------------------------------\n"
        bill_text += "Thank you for visiting! 🌿\nPlease come again!"

        st.text_area("🧾 Generated Bill", bill_text, height=300)

        st.download_button(
            "💾 Download Bill",
            data=bill_text,
            file_name=f"bill_token_{token_no}.txt",
            mime="text/plain"
        )

        st.info("To print: Press *Ctrl+P* (Windows) or *Cmd+P* (Mac)")

        # Clear order after generating
        st.session_state.order_items = []

# -----------------------------
# MAIN
# -----------------------------
def main():
    st.set_page_config(page_title=RESTAURANT_NAME, layout="centered")

    if st.session_state.logged_in:
        billing_page()
    else:
        login_page()

main()