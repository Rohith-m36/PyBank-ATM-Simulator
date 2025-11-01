# 🏦 Python Bank ATM Simulator

A fully interactive **Streamlit app** that simulates a digital ATM banking system.
Users can **log in**, **create new accounts**, **deposit**, **withdraw**, **check balance**, **view transaction history**, **change PIN**, and **log out** — all within a sleek and simple interface.

---

## 🚀 Features

✅ **Login / Signup System** – Create or access your personal banking account.
✅ **Deposit & Withdraw** – Securely add or withdraw money with balance validation.
✅ **Balance Inquiry** – Instantly view your account balance.
✅ **Transaction History** – Track your deposits and withdrawals.
✅ **PIN Management** – Update your 4-digit PIN anytime.
✅ **Persistent Session** – Keeps you logged in until you log out.
✅ **Responsive UI** – Easy-to-use layout powered by Streamlit.

---

## 🧑‍💻 Tech Stack

* **Python 3.9+**
* **Streamlit** (for UI and session management)
* **Dictionary & Session State** (to store user data)
* **Basic File I/O (optional)** for persistence

---

## 🧩 How It Works

### 1️⃣ Login / Signup

* Existing users log in using their **username and 4-digit PIN**.
* New users can **create an account**, and the system validates:

  * Unique username
  * Matching PIN & confirmation PIN
  * 4-digit numeric PIN only

### 2️⃣ Main Menu (Sidebar)

Once logged in, the user sees a sidebar with options:

* 🏦 **Check Balance**
* 💰 **Deposit Money**
* 💸 **Withdraw Money**
* 📜 **Transaction History**
* 🔐 **Change PIN**
* 🚪 **Logout**

### 3️⃣ Transaction Flow

Each deposit or withdrawal updates both the **balance** and **transaction history** dynamically.

Example transaction record:

```
Deposited ₹2000.00
Withdrew ₹500.00
```

---

## 🪙 Sample Users (Default Data)

| Username | PIN  | Balance | Transactions |
| -------- | ---- | ------- | ------------ |
| rohit    | 1234 | ₹10,000 | []           |
| sita     | 5678 | ₹8,000  | []           |
| ram      | 9999 | ₹15,000 | []           |

---

## 🧾 Demo Flow

1. Run the app → Login screen appears.
2. Enter credentials (e.g., *rohit / 1234*).
3. Choose actions from the sidebar:

   * **Deposit** ₹5000 → new balance ₹15,000
   * **Withdraw** ₹2000 → remaining ₹13,000
   * **Check Balance** → view ₹13,000
   * **Transaction History** → shows all actions.
4. Click **Logout** to end session.

---

## 🧱 Installation

1. Clone this repo:

   ```bash
   git clone https://github.com/yourusername/python-bank-atm.git
   cd python-bank-atm
   ```

2. Install dependencies:

   ```bash
   pip install streamlit
   ```

3. Run the app:

   ```bash
   streamlit run app.py
   ```

---

## 🖥️ User Interface Overview

* **Main Area** → Login/Signup form or operation panel
* **Sidebar** → Navigation menu for account operations
* **Session State** → Stores user details, balances, and transactions dynamically

---

## 💡 Future Enhancements

* 💾 Save user data permanently using local JSON/DB
* 📊 Add visual transaction charts
* 🔔 Add SMS/Email notifications
* 🧍‍♂️ Multi-user authentication system
* 🧾 Downloadable bank statement as PDF

---

## 👨‍💻 Author

**Avula Rohith**
📧 [avularohithreddy123@gmail.com](mailto:avularohithreddy123@gmail.com)

---

## 🧡 License

Open-source and free to use for learning and personal projects.

---

> “Bank safely. Code smartly. Simulate wisely.” 💳
