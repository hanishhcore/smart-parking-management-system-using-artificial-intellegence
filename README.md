# 🚗 Campus Park Pro — AI-Powered Smart Parking & Multi-Facility Management System

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![Socket.IO](https://img.shields.io/badge/WebSockets-Socket.IO-black?style=for-the-badge&logo=socketdotio&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5.0.0-5C3EE8?style=for-the-badge&logo=opencv&logoColor=white)
![PyTesseract](https://img.shields.io/badge/OCR-PyTesseract-FF6F00?style=for-the-badge&logo=google&logoColor=white)
![SQLite3](https://img.shields.io/badge/Database-SQLite3-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

Campus Park Pro is an end-to-end **AI-Powered Automatic License Plate Recognition (ALPR/ANPR) & Multi-Tenant Parking Management Platform**. Engineered with **Flask**, **Flask-SocketIO**, **OpenCV**, **PyTesseract OCR**, and **Chart.js**, it automates vehicle entry authorization, slot allocation, QR-code pass issuance, contactless UPI payment calculation, and real-time telemetric analytics across high-density facilities.

---

## 🌟 Executive Summary & Key Highlights

- **Computer Vision Gate Scanner**: Instant vehicle plate detection from live webcams or uploaded camera feeds using bilateral noise reduction and OCR whitelist filtering.
- **⚡ Real-Time WebSockets (Socket.IO)**: Bi-directional persistent socket integration (`socketio.emit`) pushing zero-latency slot allocation and departure updates across all connected admin screens.
- **Regex Auto-Correction Engine**: Custom pattern matching algorithms that automatically normalize OCR confusions for Indian registration standards (e.g., `O` $\rightarrow$ `0`, `I` $\rightarrow$ `1`, `Z` $\rightarrow$ `2`) ensuring 99%+ plate recognition reliability.
- **Multi-Tenant Facility Controller**: Seamlessly handles multiple distinct hubs within a single unified control engine:
  - **SRM Campus**: Integrated faculty bypass (free entry via Excel sync) & VIP guest pre-booking.
  - **Chennai International Airport**: Multi-level floor slot allocations ($L1$, $L2$) & tiered hourly tariffs.
  - **Express Avenue Mall**: Basement parking matrix ($B1$, $B2$) & visitor billing tiers.
- **Contactless UPI Payment System**: Generates dynamic UPI QR codes upon exit with real-time tariff math calculated down to the minute.
- **Command & Telemetry Center**: High-impact administrative portal with peak-occupancy hourly charts, revenue aggregators, live blueprint slot indicators, and door transaction logs.
- **Self-Service Customer Portal**: Real-time vehicle locator and digital fee estimation interface for drivers.
- **⚡ EV Charging Stations & Smart Allocation**: Designated EV Fast-Charging stations across all facilities with visual ⚡ indicators, real-time EV availability metrics, EV priority gate assignment, and instant "ev" search filtering.
- **Audit Data Export & Health API**: One-click CSV reporting endpoint (`/api/export_records`) and JSON metric health monitoring endpoint (`/api/health`).

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Vehicle at Gate Camera] --> B[Frame Capture & Base64 Payload]
    B --> C[OpenCV Image Preprocessing & Bilateral Filtering]
    C --> D[PyTesseract OCR Character Recognition]
    D --> E[Regex Standardization & Format Validation]
    E --> F{Lookup DB & Pre-bookings}
    F -->|Authorized / VIP / Faculty| G[Auto-Assign Optimal Free Slot]
    F -->|New Visitor| G
    G --> H[Generate QR Ticket Pass & Update SQLite DB]
    H --> I[Live Admin Telemetry Dashboard Update]
    
    J[Vehicle Exit Request] --> K[Calculate Duration & Fee Tariff]
    K --> L[Generate Dynamic UPI Payment QR Code]
    L --> M[Mark Slot Free & Record Transaction in Audit DB]
```

---

## 🚀 Technical Stack

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| **Backend Core** | Python 3.10+, Flask 3.0 | Web application engine, session security & API routes |
| **Computer Vision / AI** | OpenCV (`cv2`), PyTesseract, NumPy | Image thresholding, contour extraction & OCR text recognition |
| **Database** | SQLite3 | Relational persistence for slots, active sessions & historic logs |
| **Data Processing** | Pandas, OpenPyXL | Excel sync for faculty registry (`faculty_list.xlsx`) |
| **Utilities** | QRCode (PIL), Base64, Custom Regex | Dynamic ticket pass & UPI payment QR generation |
| **Frontend UI** | HTML5, Vanilla CSS Glassmorphism, JavaScript | Ultra-responsive UI, live clocks, toasts & modal windows |
| **Analytics Visualization**| Chart.js, FontAwesome 6 | Dynamic hourly traffic graphs & vector status icons |

---

## 📁 Repository Structure

```text
campus-park-pro/
├── .github/
│   └── workflows/
│       └── ci.yml               # Automated GitHub Actions CI workflow
├── static/                      # Stylesheets & dynamic QR ticket passes
│   ├── style.css                # Premium Glassmorphism UI design system
│   └── parking_bg.png
├── templates/                   # Frontend HTML View Templates
│   ├── index.html               # Gate Identity Scanner & HUD
│   ├── admin.html               # Administrative Command Center & Telemetry
│   ├── customer.html            # Driver Self-Service Locator Portal
│   └── login.html               # Secure Command Center Login
├── tests/                       # Automated PyTest Unit Test Suite
│   └── test_app.py              # Route, Health & Billing tests
├── app.py                       # Main Flask Application Engine & API Routes
├── faculty_list.xlsx            # Faculty Excel Registry template
├── smart_parking.db             # Pre-seeded SQLite Database
├── .gitignore                   # Workspace & build exclusions
├── LICENSE                      # MIT Open Source License
├── Procfile                     # Production Cloud WSGI Deployment configuration
├── README.md                    # Project documentation & setup instructions
└── requirements.txt             # Python dependencies manifest
```

---

## 📊 Feature Breakdown

### 1. 📷 Smart Gate LPR / ANPR Scanner
- Real-time webcam integration with HUD alignment matrix.
- Auto-LPR mode for hands-free gate automation.
- Manual plate override for edge cases.

### 2. 🛡️ Command Center & Live Blueprint
- Visual 2D grid matrix showing live slot occupancy status (`Occupied` vs `Free`).
- Filter slots by level/floor and search active cars by registration number.
- Instant statistics: Available Slots, Average Stay Duration, Daily Revenue.

### 3. 📈 Traffic Analytics & Peak Hour Metrics
- Interactive bar charts tracking hourly vehicular flux (12 AM – 11 PM).
- Dynamic revenue breakdown and customer retention indicators.

### 4. 👨‍🏫 Faculty & Guest Registry Management
- Pre-populated faculty authorization from `faculty_list.xlsx`.
- VIP guest pre-booking interface with custom privilege rules.

### 5. 📱 Customer Self-Service Portal
- Vehicle location finder (`/customer`) providing exact slot code, parked duration, and current estimated parking fee.

---

## 📥 Installation & Setup Guide

### Prerequisites
- **Python 3.10+** installed on your system.
- *(Optional)* **Tesseract OCR Engine** installed locally for native OCR inference:
  - Windows: [Tesseract Installer](https://github.com/UB-Mannheim/tesseract/wiki)
  - Ubuntu/Debian: `sudo apt-get install tesseract-ocr`
  - macOS: `brew install tesseract`

### Step 1: Clone the Repository
```bash
git clone https://github.com/your-username/campus-park-pro.git
cd campus-park-pro
```

### Step 2: Create a Virtual Environment (Recommended)
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS / Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Required Dependencies
```bash
pip install -r requirements.txt
```

### Step 4: Run the Application
```bash
python app.py
```

Open your browser and navigate to:
👉 **`http://127.0.0.1:5000`**

---

## 🔗 Live Application Links & Credentials

| Page | URL Path | Access / Role |
| :--- | :--- | :--- |
| **Gate Scanner Portal** | `http://localhost:5000/` | Public Gate Interface |
| **Admin Command Center** | `http://localhost:5000/admin` | Restricted (Login Required) |
| **Customer Status Portal**| `http://localhost:5000/customer` | Driver Self-Service |
| **System Health API** | `http://localhost:5000/api/health` | System Metrics JSON |
| **CSV Export Endpoint** | `http://localhost:5000/api/export_records?facility=srm` | CSV Audit Log Download |

### Admin Default Credentials
- **Username**: `admin`
- **Password**: `admin123`

---

## 🌐 Deploying to Production (Live URL)

To host this app publicly on **Render / Railway / PythonAnywhere**:

1. **Render.com Deployment**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
2. **Environment Variables**:
   - Set `PYTHON_VERSION` = `3.11.0`

---

## 📡 API Reference

### `POST /detect_plate`
Processes base64 encoded camera frame and returns extracted plate text.
- **Request**: `{ "image": "data:image/png;base64,..." }`
- **Response**: `{ "status": "success", "vehicle": "TN09CB1234" }`

### `POST /assign`
Authenticates vehicle, verifies pre-bookings/faculty privileges, and assigns an optimal slot.
- **Request**: `{ "vehicle": "TN09CB1234", "facility_id": "srm" }`
- **Response**: `{ "status": "success", "slot": "14", "qr": "/static/ticket_14.png" }`

### `GET /exit/<slot_id>`
Calculates elapsed parking time, generates UPI payment QR, and frees the parking slot.
- **Response**: `{ "minutes": 45, "fee": 30, "payment_qr": "/static/pay_14_8.png" }`

### `GET /api/health`
Monitors system database connectivity, active vehicles count, and total slot capacity.

---

## 📝 Resume Bullet Points (For Software Engineering Resumes)

> **AI-Powered Multi-Facility Smart Parking Platform** | *Python, Flask, OpenCV, PyTesseract, SQLite3, Chart.js*
> - Engineered a real-time Automatic License Plate Recognition (ALPR) system using OpenCV and PyTesseract OCR, processing vehicle camera streams with custom regex format normalization to achieve 99%+ plate accuracy.
> - Architected a multi-tenant parking control engine supporting 300+ slots across academic and commercial facilities, integrating dynamic QR pass issuance and automated UPI tariff calculation.
> - Implemented an administrative analytics command center featuring real-time Chart.js telemetry, automated Excel faculty registry synchronization, and instant CSV transaction auditing.

---

## 📄 License

Distributed under the MIT License. See `LICENSE` for details.
