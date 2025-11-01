import streamlit as st

# --- Initialize Session State ---
if "users" not in st.session_state:
    st.session_state.users = {
        "rohit": {"pin": "1234", "balance": 10000, "transactions": []},
        "sita": {"pin": "5678", "balance": 8000, "transactions": []},
        "ram": {"pin": "9999", "balance": 15000, "transactions": []},
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = None
if "show_signup" not in st.session_state:
    st.session_state.show_signup = False

# --- Page Config ---
st.set_page_config(page_title="Python Bank ATM", page_icon="🏦", layout="centered")
st.title("🏦 Python Bank ATM Simulator")

# --- Helper Function ---
def save_transaction(username, action, amount):
    """Save formatted transaction record."""
    user = st.session_state.users[username]
    user["transactions"].append(f"{action} ₹{amount:.2f}")

def safe_rerun():
    """Compatible rerun for all Streamlit versions."""
    if hasattr(st, "rerun"):
        st.rerun()
    else:
        st.experimental_rerun()

# --- LOGIN / SIGNUP SYSTEM ---
if not st.session_state.logged_in:
    if not st.session_state.show_signup:
        st.subheader("🔐 Login to Your Account")
        username = st.text_input("Enter Username:").strip().lower()
        pin = st.text_input("Enter PIN:", type="password")

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Login"):
                if username in st.session_state.users and pin == st.session_state.users[username]["pin"]:
                    st.session_state.logged_in = True
                    st.session_state.username = username
                    st.success(f"✅ Welcome back, {username.capitalize()}!")
                else:
                    st.error("❌ Invalid username or PIN.")

        with col2:
            if st.button("Create New Account"):
                st.session_state.show_signup = True
                safe_rerun()

    else:
        # --- SIGNUP PAGE ---
        st.subheader("🆕 Create a New Account")
        new_username = st.text_input("Choose a Username:").strip().lower()
        new_pin = st.text_input("Set a 4-digit PIN:", type="password")
        confirm_pin = st.text_input("Confirm PIN:", type="password")

        if st.button("Sign Up"):
            if not new_username or not new_pin:
                st.warning("⚠️ Username and PIN cannot be empty.")
            elif new_username in st.session_state.users:
                st.error("❌ Username already exists. Try a different one.")
            elif new_pin != confirm_pin:
                st.error("❌ PINs do not match.")
            elif len(new_pin) != 4 or not new_pin.isdigit():
                st.error("❌ PIN must be exactly 4 digits.")
            else:
                st.session_state.users[new_username] = {
                    "pin": new_pin,
                    "balance": 0.0,
                    "transactions": []
                }
                st.success(f"🎉 Account created successfully for {new_username.capitalize()}!")
                st.session_state.show_signup = False

        if st.button("🔙 Back to Login"):
            st.session_state.show_signup = False
            safe_rerun()

# --- LOGGED IN AREA ---
else:
    username = st.session_state.username
    user = st.session_state.users[username]

    st.sidebar.title(f"👋 Welcome, {username.capitalize()}")
    choice = st.sidebar.radio(
        "Select Option:",
        [
            "🏦 Check Balance",
            "💰 Deposit Money",
            "💸 Withdraw Money",
            "📜 Transaction History",
            "🔐 Change PIN",
            "🚪 Logout"
        ]
    )

    # --- Check Balance ---
    if choice == "🏦 Check Balance":
        st.subheader("💵 Account Balance")
        st.info(f"Your current balance is ₹{user['balance']:.2f}")

    # --- Deposit ---
    elif choice == "💰 Deposit Money":
        st.subheader("💰 Deposit Money")
        amount = st.number_input("Enter amount to deposit (₹):", min_value=0.0, step=100.0)
        if st.button("Deposit"):
            if amount <= 0:
                st.warning("Enter a valid amount greater than 0.")
            else:
                user["balance"] += amount
                save_transaction(username, "Deposited", amount)
                st.success(f"✅ ₹{amount:.2f} deposited successfully!")
                st.info(f"New Balance: ₹{user['balance']:.2f}")

    # --- Withdraw ---
    elif choice == "💸 Withdraw Money":
        st.subheader("💸 Withdraw Money")
        amount = st.number_input("Enter amount to withdraw (₹):", min_value=0.0, step=100.0)
        if st.button("Withdraw"):
            if amount <= 0:
                st.warning("Enter a valid amount greater than 0.")
            elif amount > user["balance"]:
                st.error("❌ Insufficient balance!")
            else:
                user["balance"] -= amount
                save_transaction(username, "Withdrew", amount)
                st.success(f"✅ ₹{amount:.2f} withdrawn successfully!")
                st.info(f"Remaining Balance: ₹{user['balance']:.2f}")

    # --- Transaction History ---
    elif choice == "📜 Transaction History":
        st.subheader("📜 Transaction History")
        if not user["transactions"]:
            st.warning("No transactions yet.")
        else:
            for i, t in enumerate(reversed(user["transactions"]), 1):
                st.write(f"{i}. {t}")

    # --- Change PIN ---
    elif choice == "🔐 Change PIN":
        st.subheader("🔐 Change Your PIN")
        old_pin = st.text_input("Enter Old PIN:", type="password")
        new_pin = st.text_input("Enter New PIN:", type="password")
        confirm_pin = st.text_input("Confirm New PIN:", type="password")

        if st.button("Update PIN"):
            if old_pin != user["pin"]:
                st.error("❌ Incorrect old PIN.")
            elif new_pin != confirm_pin:
                st.error("❌ New PINs do not match.")
            elif len(new_pin) != 4 or not new_pin.isdigit():
                st.error("❌ PIN must be exactly 4 digits.")
            else:
                user["pin"] = new_pin
                st.success("✅ PIN updated successfully!")

    # --- Logout ---
    elif choice == "🚪 Logout":
        st.session_state.logged_in = False
        st.session_state.username = None
        st.success("✅ Logged out successfully!")
        st.rerun()
