# Smart-Pharma-Inventory-AI 📦💊

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](#)
[![Django](https://img.shields.io/badge/Django-4.2+-092e20.svg)](#)
[![Industry](https://img.shields.io/badge/Industry-Medical/Pharma-red.svg)](#)
[![Status](https://img.shields.io/badge/Status-Research%20Prototype-orange.svg)](#)

## 💡 Overview

**Smart-Pharma-Inventory-AI** is a comprehensive Django-based analytical dashboard designed for pharmaceutical inventory management and supply chain monitoring. It provides real-time visibility into stock levels, distribution status, and medical-grade warehouse analytics.

This project was developed as a research prototype to demonstrate how modern web technologies can streamline high-stakes medical logistics.

## ✨ Key Features

- **📊 Intelligent Dashboard**: Unified view of critical inventory metrics and distribution trends.
- **📦 Inventory Management Module**: Detailed monitoring of pharmaceutical units, including low-stock early warning systems.
- **🚚 Supply Chain Visualization**: Real-time tracking of active orders and logistics performance.
- **🔐 Secure User Management**: Complete authentication system with specialized profiles for administrators.
- **📱 Responsive UI**: Built with Tailwind CSS for a seamless experience across desktop and industrial tablets.

## 🏗️ Technical Architecture

- **Backend**: Django 4.x (Python)
- **Frontend**: Tailwind CSS, FontAwesome, Chart.js
- **Database**: SQLite3 (for prototype) / PostgreSQL ready
- **Authentication**: Django Contrib Auth System

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- pip (Python Package Installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/usshamsuddeen/Smart-Pharma-Inventory-AI.git
   cd Smart-Pharma-Inventory-AI
   ```

2. **Setup Virtual Environment:**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize Database:**
   ```bash
   python manage.py migrate
   ```

5. **Run Development Server:**
   ```bash
   python manage.py runserver
   ```

Visit `http://127.0.0.1:8000/` to explore the dashboard.

## 🛣️ Roadmap
- [ ] Integration with IoT temperature sensors for heat-sensitive drugs.
- [ ] Predictive demand forecasting using LSTM models.
- [ ] Automated supplier reordering via API integrations.

## 📄 License
This project is licensed under the MIT License.

---
*Developed as part of an advanced AI Research initiative in Medical Logistics.*