"""

CONFIG FILE (NO LOGIC)

SECTION 1: NETWORK
- Connects app to Sepolia blockchain

SECTION 2: CONTRACT
- Address + ABI for smart contract interaction

SECTION 3: DISPLAY
- App branding text

SECTION 4: LABELS
- Human readable blockchain values
"""

# ================= NETWORK =================
RPC_URL = "https://ethereum-sepolia-rpc.publicnode.com"
SEPOLIA_CHAIN_ID = "0xaa36a7"

# ================= CONTRACT =================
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

# ================= DISPLAY =================
APP_NAME = "Block Builders"
TAGLINE = "Transparent Power Restoration"
DESCRIPTION = "Track outages, assign technicians, and monitor repair progress in real time."

LOGO_PATH = "logo.png"

# ================= LABELS =================
STATUS_LABELS = {
    0: "Open",
    1: "Assigned",
    2: "In Progress",
    3: "Resolved"
}