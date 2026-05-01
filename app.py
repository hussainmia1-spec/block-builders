# pip install streamlit web3 streamlit-js-eval

import streamlit as st
from web3 import Web3
from streamlit_js_eval import streamlit_js_eval

# ================= CONFIG - HARDCODED TO FIX IMPORT ERROR =================
RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"
SEPOLIA_CHAIN_ID = "0xaa36a7"
CONTRACT_ADDRESS = "0x2e6E5c4040Ed0D8aDdaAf39bc8dc8924d3CC9226"

CONTRACT_ABI = [
    {"inputs":[{"internalType":"address","name":"_tech","type":"address"},{"internalType":"string","name":"_name","type":"string"}],"name":"addTechnician","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"},{"internalType":"address","name":"_tech","type":"address"}],"name":"assignTechnician","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[{"internalType":"string","name":"_description","type":"string"}],"name":"logComplaint","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[],"stateMutability":"nonpayable","type":"constructor"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"string","name":"description","type":"string"},{"indexed":False,"internalType":"address","name":"client","type":"address"}],"name":"ComplaintLogged","type":"event"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"uint8","name":"status","type":"uint8"}],"name":"ComplaintUpdated","type":"event"},
    {"anonymous":False,"inputs":[{"indexed":False,"internalType":"uint256","name":"complaintId","type":"uint256"},{"indexed":False,"internalType":"address","name":"technician","type":"address"}],"name":"TechnicianAssigned","type":"event"},
    {"inputs":[{"internalType":"uint256","name":"_id","type":"uint256"},{"internalType":"uint8","name":"_status","type":"uint8"}],"name":"updateComplaintStatus","outputs":[],"stateMutability":"nonpayable","type":"function"},
    {"inputs":[],"name":"admin","outputs":[{"internalType":"address","type":"address"}],"stateMutability":"view","type":"function"},
    {"inputs":[],"name":"complaintCounter","outputs":[{"internalType":"uint256","type":"uint256"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"uint256","type":"uint256"}],"name":"complaints","outputs":[{"internalType":"string","type":"string"},{"internalType":"address","type":"address"},{"internalType":"address","type":"address"},{"internalType":"uint8","type":"uint8"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"address","name":"_addr","type":"address"}],"name":"isTechnician","outputs":[{"internalType":"bool","type":"bool"}],"stateMutability":"view","type":"function"},
    {"inputs":[{"internalType":"address","type":"address"}],"name":"technicians","outputs":[{"internalType":"string","type":"string"},{"internalType":"bool","type":"bool"}],"stateMutability":"view","type":"function"}
]

APP_NAME = "Block Builders"
TAGLINE = "Transparent Power Restoration"
DESCRIPTION = "Track outages, assign technicians, and monitor repair progress in real time."
LOGO_PATH = "logo.png"

STATUS_LABELS = {
    0: "Open",
    1: "Assigned",
    2: "In Progress",
    3: "Resolved"
}

# ================= SESSION STORAGE =================
if "users" not in st.session_state:
    st.session_state.users = {}

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "role" not in st.session_state:
    st.session_state.role = None

# ================= WEB3 =================
w3 = Web3(Web3.HTTPProvider(RPC_URL))
contract = w3.eth.contract(
    address=Web3.to_checksum_address(CONTRACT_ADDRESS),
    abi=CONTRACT_ABI
)

# ================= HEADER =================
try:
    st.image(LOGO_PATH)
except:
    st.title(APP_NAME)

st.caption(TAGLINE)
st.write(DESCRIPTION)

# ================= SIDEBAR =================
page = st.sidebar.radio("Navigation", [
    "Home",
    "Login",
    "Dashboard",
    "Report Issue",
    "Track Complaint",
    "Technician Actions",
    "Feedback And Reviews",
    "Admin Controls"
])

# ================= WALLET =================
if 'wallet' not in st.session_state:
    st.session_state.wallet = None

chain_id = streamlit_js_eval(
    js_expressions="window.ethereum? ethereum.chainId : null",
    key="chain"
)

if st.sidebar.button("Connect MetaMask"):
    connected_wallet = streamlit_js_eval(
        js_expressions="window.ethereum.request({method:'eth_requestAccounts'}).then(acc => acc[0])",
        key="connect_btn"
    )
    if connected_wallet:
        st.session_state.wallet = connected_wallet
        st.rerun()

wallet = st.session_state.wallet

if wallet and chain_id!= SEPOLIA_CHAIN_ID:
    st.sidebar.warning("Please switch MetaMask to Sepolia network")
    can_transact = False
else:
    can_transact = bool(wallet)

st.sidebar.write(f"Wallet: {wallet if wallet else 'Not connected'}")

# ================= HOME =================
if page == "Home":
    st.header("Power Restoration Transparency Platform")
    st.markdown("""
    ### ⚡ The Problem
    South Africa faces frequent power outages.

    ### 🧩 Our Solution: Block Builders
    Blockchain ensures transparency and accountability.

    ### 🚀 How It Works
    1. Log complaints
    2. Store on blockchain
    3. Assign technicians
    4. Track progress

    ### 🎯 Benefits
    - Transparency
    - Faster service
    - Trust
    """)

# ================= LOGIN =================
elif page == "Login":
    st.header("User Access")

    option = st.radio("Choose Option", ["Login", "Register"])

    if option == "Register":
        address = st.text_input("House Address")

        if st.button("Register"):
            if wallet:
                # Store as checksum address
                checksum_wallet = Web3.to_checksum_address(wallet)
                st.session_state.users[checksum_wallet] = address
                st.success("Registered successfully")
            else:
                st.error("Connect wallet first")

    elif option == "Login":
        if st.button("Login"):
            if not wallet:
                st.error("Connect wallet first")
                st.stop()
            try:
                # Convert to checksum first
                checksum_wallet = Web3.to_checksum_address(wallet)
                admin_addr = contract.functions.admin().call()

                if checksum_wallet == admin_addr:
                    role = "Admin"

                elif contract.functions.isTechnician(checksum_wallet).call():
                    role = "Technician"

                elif checksum_wallet in st.session_state.users:
                    role = "User"

                else:
                    st.error("Not registered")
                    role = None

                if role:
                    st.session_state.logged_in = True
                    st.session_state.role = role
                    st.success(f"Logged in as {role}")

            except Exception as e:
                st.error(f"Login error: {e}")

# ================= DASHBOARD =================
elif page == "Dashboard":
    st.header("System Overview")

    total = contract.functions.complaintCounter().call()
    admin = contract.functions.admin().call()

    st.metric("Total Complaints", total)
    st.info(f"Admin: {admin}")

# ================= REPORT =================
elif page == "Report Issue":
    st.header("Report Issue")

    if st.session_state.role not in ["User", "Admin"]:
        st.warning("Users and Admins only")
    else:
        desc = st.text_input("Describe issue")

        if st.button("Submit") and can_transact:
            checksum_wallet = Web3.to_checksum_address(wallet)
            tx = contract.functions.logComplaint(desc).build_transaction({"from": checksum_wallet})

            tx_hash = streamlit_js_eval(
                js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{tx}]}})",
                key="tx1"
            )

            if tx_hash:
                st.success(f"https://sepolia.etherscan.io/tx/{tx_hash}")

# ================= TRACK =================
elif page == "Track Complaint":
    st.header("Track Complaint")

    cid = st.number_input("Complaint ID", min_value=0)

    if st.button("Check"):
        data = contract.functions.complaints(cid).call()

        st.info(f"Issue: {data[0]}")
        st.info(f"Client: {data[1]}")
        st.info(f"Technician: {data[2]}")
        st.success(STATUS_LABELS[data[3]])

# ================= TECHNICIAN =================
elif page == "Technician Actions":
    st.header("Technician Panel")

    if st.session_state.role not in ["Technician", "Admin"]:
        st.warning("Technicians and Admins only")
    else:
        st.subheader("Update Complaint")
        
        cid = st.number_input("Complaint ID", min_value=0, key="tech_cid")
        tech_addr = st.text_input("Technician Address", placeholder="0x...", help="Leave blank if only updating status")
        status = st.selectbox("Status", list(STATUS_LABELS.keys()), format_func=lambda x: STATUS_LABELS[x])

        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("Assign Technician") and can_transact:
                if not tech_addr:
                    st.error("Enter technician address first")
                else:
                    try:
                        checksum_wallet = Web3.to_checksum_address(wallet)
                        checksum_tech = Web3.to_checksum_address(tech_addr)
                        tx = contract.functions.assignTechnician(cid, checksum_tech).build_transaction({"from": checksum_wallet})
                        
                        tx_hash = streamlit_js_eval(
                            js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_wallet}',data:'{tx['data']}'}},]}})",
                            key="tx_assign"
                        )
                        if tx_hash:
                            st.success(f"Technician assigned! Tx: https://sepolia.etherscan.io/tx/{tx_hash}")
                    except Exception as e:
                        st.error(f"Error: {e}")

        with col2:
            if st.button("Update Status") and can_transact:
                try:
                    checksum_wallet = Web3.to_checksum_address(wallet)
                    tx = contract.functions.updateComplaintStatus(cid, status).build_transaction({"from": checksum_wallet})
                    
                    tx_hash = streamlit_js_eval(
                        js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{{to:'{CONTRACT_ADDRESS}',from:'{checksum_wallet}',data:'{tx['data']}'}},]}})",
                        key="tx_status"
                    )
                    if tx_hash:
                        st.success(f"Status updated! Tx: https://sepolia.etherscan.io/tx/{tx_hash}")
                except Exception as e:
                    st.error(f"Error: {e}")
# ================= FEEDBACK =================
elif page == "Feedback And Reviews":
    st.header("Feedback")

    feedback = st.text_area("Your feedback")

    if st.button("Submit"):
        st.success("Thank you!")

# ================= ADMIN =================
elif page == "Admin Controls":
    st.header("Admin Panel")

    if st.session_state.role!= "Admin":
        st.warning("Admin only")
        st.stop()

    addr = st.text_input("Technician Address")
    name = st.text_input("Name")

    if st.button("Add Tech") and can_transact:
        tx = contract.functions.addTechnician(
            Web3.to_checksum_address(addr), name
        ).build_transaction({"from": wallet})

        tx_hash = streamlit_js_eval(
            js_expressions=f"ethereum.request({{method:'eth_sendTransaction',params:[{tx}]}})",
            key="tx3"
        )

        if tx_hash:
            st.success(f"https://sepolia.etherscan.io/tx/{tx_hash}")