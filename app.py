import streamlit as st
from user import User
from expense import Expense
from balance_manager import BalanceManager

st.set_page_config(page_title="Expense Sharing App")
st.title("💸 Expense Sharing Application")

# ---------------- Session State ----------------
if "users" not in st.session_state:
    st.session_state.users = {}
    st.session_state.user_counter = 1
    st.session_state.bm = BalanceManager()

# ---------------- Add User ----------------
st.header("Create Users")

with st.form("add_user_form", clear_on_submit=True):
    name = st.text_input("User Name")
    submitted = st.form_submit_button("Add User")

    if submitted:
        name = name.strip()
        existing_names = [u.name.lower() for u in st.session_state.users.values()]

        if not name:
            st.warning("Name cannot be empty")
        elif name.lower() in existing_names:
            st.error("User name already exists")
        else:
            uid = st.session_state.user_counter
            st.session_state.users[uid] = User(uid, name)
            st.session_state.user_counter += 1
            st.success(f"User {name} added")

# ---------------- Delete User ----------------
if st.session_state.users:
    st.subheader("Delete User")

    del_uid = st.selectbox(
        "Select user to delete",
        list(st.session_state.users.keys()),
        format_func=lambda x: st.session_state.users[x].name
    )

    if st.button("Delete Selected User"):
        user = st.session_state.users.pop(del_uid)
        st.session_state.bm.remove_user(user)
        st.success(f"User {user.name} deleted")

# ---------------- Show Users ----------------
if st.session_state.users:
    st.subheader("Current Users")
    for user in st.session_state.users.values():
        st.write(f"- {user.name}")

# ---------------- Add Expense ----------------
# ---------------- Add Expense ----------------
st.header("Add Expense")

if len(st.session_state.users) < 2:
    st.info("Add at least 2 users to add expenses")
else:
    # Only run this if 2 or more users exist
    payer_id = st.selectbox(
        "Paid By",
        list(st.session_state.users.keys()),
        format_func=lambda x: st.session_state.users[x].name
    )

    amount = st.number_input("Total Amount", min_value=0.01, step=1.0)

    split_type = st.radio("Split Type", ["Equal", "Exact"])

    splits = {}
    if split_type == "Equal":
        users = list(st.session_state.users.values())
        share = round(amount / len(users), 2)
        for u in users:
            splits[u] = share
    else:
        st.subheader("Enter Split for Each User")
        for uid, user in st.session_state.users.items():
            val = st.number_input(
                f"{user.name}'s share",
                min_value=0.0,
                step=1.0,
                key=f"split_{uid}"
            )
            splits[user] = val

    # Add expense button
    if st.button("Add Expense"):
        if split_type == "Exact":
            total = sum(splits.values())
            if round(total, 2) != round(amount, 2):
                st.error("Split amounts must match total amount")
                st.stop()

        from expense import Expense  # ensure Expense is imported
        expense = Expense(
            paid_by=st.session_state.users[payer_id],
            amount=amount,
            splits=splits
        )
        st.session_state.bm.add_expense(expense)
        st.success("Expense added successfully")


# ---------------- Balances ----------------
st.header("Balances")

if st.button("Show Balances"):
    if not st.session_state.bm.balances:
        st.info("No balances yet")
    else:
        for debtor, creditors in st.session_state.bm.balances.items():
            for creditor, amt in creditors.items():
                st.write(f"**{debtor.name}** owes **{creditor.name}** ₹{amt}")
