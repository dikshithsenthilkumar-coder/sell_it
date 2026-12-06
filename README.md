# 🏘️ Sell It — Society Marketplace

A full-stack web app for your society where members can buy and sell items securely.

## Features

| Feature | Details |
|---|---|
| 🔐 Secure Login | Passwords encrypted with bcrypt (12 salt rounds) + JWT tokens |
| 🔍 Live Search | Amazon-style: type one letter and results appear instantly |
| 📦 Product Listings | Title, price, description, category, condition, contact number, up to 5 photos |
| 🏷️ Filters | Filter by category, condition, price range |
| 💬 In-App Messaging | Real-time chat per product via Socket.io |
| 🔔 Notifications | Seller gets notified when someone shows interest or sends a message |
| 🚫 Self-buy Prevention | Sellers cannot buy or message about their own products |
| 🌐 Network Accessible | Any device on the same Wi-Fi can access the app |
| 📱 Responsive | Works on mobile phones, tablets, and desktops |
| 🛎️ Toast Popups | Small popup for every button action |

---

## Prerequisites

Install **Node.js** (v18 or higher) from: https://nodejs.org

---

## Quick Start

### Option 1 — Use the start script (recommended)

```powershell
cd d:\sell_it
.\start.ps1
```

This installs dependencies automatically and opens both servers.

### Option 2 — Manual start

**Terminal 1 (Backend):**
```powershell
cd d:\sell_it\backend
npm install
npm start
```

**Terminal 2 (Frontend):**
```powershell
cd d:\sell_it\frontend
npm install
npm run dev
```

---

## Access

- **On your computer:** http://localhost:3000
- **Other devices on the same Wi-Fi:** `http://<your-pc-ip>:3000`

To find your IP:
```powershell
ipconfig
# Look for "IPv4 Address" under your Wi-Fi adapter
```

---

## Project Structure

```
sell_it/
├── backend/
│   ├── server.js          # Express + Socket.io server
│   ├── db.js              # SQLite database setup
│   ├── middleware/
│   │   └── auth.js        # JWT authentication middleware
│   ├── routes/
│   │   ├── auth.js        # Register, login, profile, password
│   │   ├── products.js    # CRUD for listings + search
│   │   ├── messages.js    # In-app messaging
│   │   └── notifications.js
│   ├── uploads/           # Uploaded product images (auto-created)
│   ├── sellit.db          # SQLite database (auto-created)
│   └── .env               # JWT secret + port config
├── frontend/
│   ├── src/
│   │   ├── App.jsx            # Router + providers
│   │   ├── api.js             # Axios instance
│   │   ├── context/
│   │   │   ├── AuthContext.jsx    # Auth state
│   │   │   ├── ToastContext.jsx   # Toast popups
│   │   │   └── SocketContext.jsx  # Socket.io connection
│   │   ├── components/
│   │   │   └── Navbar.jsx     # Top bar with live search + notifications
│   │   └── pages/
│   │       ├── HomePage.jsx        # Product grid + filters
│   │       ├── LoginPage.jsx
│   │       ├── RegisterPage.jsx
│   │       ├── ProductDetailPage.jsx
│   │       ├── SellPage.jsx        # Create/edit listing
│   │       ├── MessagesPage.jsx    # Real-time chat
│   │       └── ProfilePage.jsx     # Profile, listings, security
│   └── vite.config.js
├── start.ps1              # One-click start script
└── README.md
```

---

## Security Notes

- Passwords are hashed with **bcrypt** (12 salt rounds) — stored hashes cannot be reversed
- Auth tokens are **JWT** (expire in 7 days)
- Sellers **cannot** buy or interact as a buyer on their own listings
- Change the `JWT_SECRET` in `backend/.env` before sharing the app publicly

---

## Customization

- Change currency symbol from `₹` to anything in the `.jsx` files (search for `₹`)
- Add society name in `Navbar.jsx` → `navbar-brand`
- Adjust JWT expiry in `backend/routes/auth.js`
