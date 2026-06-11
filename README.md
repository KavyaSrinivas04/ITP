# 🔐 Insider Threat Predictor

A **real-time User and Entity Behavior Analytics (UEBA)** based security tool that monitors system activity to detect potential insider threats. This project focuses on analyzing user behavior patterns such as system logs and USB activity to identify suspicious actions and raise alerts.

---

## 📌 Overview

Insider threats are one of the most dangerous and difficult-to-detect security risks. This project provides a **lightweight desktop-based monitoring system** that continuously analyzes user behavior and assigns a **risk score** based on detected anomalies.

The system integrates:

* Windows event log monitoring
* USB activity tracking
* Risk scoring mechanism
* Real-time UI dashboard

---

## 🚀 Features

* 🔍 **Real-Time Monitoring**

  * Continuously scans system logs and USB events

* 🧠 **Behavior Analysis**

  * Detects suspicious patterns in user activity

* ⚠️ **Risk Scoring System**

  * Assigns dynamic risk scores based on actions

* 💻 **Interactive Dashboard**

  * Clean UI using `ttkbootstrap` for visualization

* 🔌 **USB Activity Detection**

  * Monitors insertion/removal of external devices

* 🧵 **Multithreading**

  * Smooth background monitoring without UI freezing

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries & Frameworks:**

  * `ttkbootstrap` (UI design)
  * `tkinter` (GUI base)
  * `threading` (parallel execution)
* **System Integration:**

  * Windows Event Logs
  * USB Monitoring

---

## 📂 Project Structure

```
Insider-Threat-Predictor/
│
├── insider_threat_predictor.py   # Main application (UI + logic)
├── windows_log_reader.py         # Reads Windows event logs
├── usb_monitor.py                # Detects USB activity
├── insider_threat_predictor.spec # PyInstaller config
│
├── build/                        # Build files (auto-generated)
├── dist/                         # Executable output
└── __pycache__/                  # Compiled Python files
```

---

## ⚙️ Installation & Setup

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/Insider-Threat-Predictor.git
cd Insider-Threat-Predictor
```

### 2️⃣ Install Dependencies

```bash
pip install ttkbootstrap
```

### 3️⃣ Run the Application

```bash
python insider_threat_predictor.py
```

---

## 🧪 Step-by-Step Working (Implementation Flow)

### Step 1: Application Launch

* Splash screen initializes system modules
* UI dashboard loads

### Step 2: Background Monitoring Starts

* Separate threads are created:

  * Windows log monitoring
  * USB monitoring

### Step 3: Data Collection

* `windows_log_reader.py`

  * Fetches latest system events (logins, activity, etc.)
* `usb_monitor.py`

  * Detects USB insertion/removal events

### Step 4: Behavior Analysis

* Events are processed and categorized
* Suspicious actions increase **risk score**

### Step 5: Risk Evaluation

* Each user is assigned a risk value
* Compared against predefined threshold

### Step 6: UI Update

* Dashboard updates in real-time:

  * User activity
  * Risk level
  * Alerts (if threshold exceeded)

---

## 📊 Risk Scoring Logic

* Normal activity → Low risk
* Unusual behavior → Increment risk
* Threshold exceeded → Flag as suspicious

```python
RISK_THRESHOLD = 20
```

---

## 🖥️ Executable Build (Optional)

To convert into `.exe`:

```bash
pip install pyinstaller
pyinstaller insider_threat_predictor.spec
```

Output will be available in:

```
dist/insider_threat_predictor.exe
```

---

## 🔒 Use Cases

* Enterprise endpoint monitoring
* Insider threat detection systems
* Cybersecurity research projects
* Academic demonstrations (UEBA concepts)

---

## ⚠️ Limitations

* Works primarily on **Windows systems**
* Basic heuristic-based detection (no ML yet)
* Requires system-level access for logs

---

## 🔮 Future Enhancements

* 🤖 Machine Learning-based anomaly detection
* 🌐 Web-based dashboard
* 📊 Advanced analytics & visualization
* 🔔 Email/SMS alert integration
* 🔐 Multi-user authentication system

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repo
2. Create a new branch
3. Make changes
4. Submit a pull request

---

## 📜 License

This project is for educational and research purposes.

---

## 👩‍💻 Author

**Kavya Srinivas**
Cybersecurity Enthusiast | Developer

---

## ⭐ Support

If you find this project useful, consider giving it a ⭐ on GitHub!

---
