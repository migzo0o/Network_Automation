
# Network Automation

This repository contains a collection of **Python-based network automation scripts** designed to simplify, standardize, and scale network operations.

The project starts with **SSH-based automation** and will gradually expand to include additional automation use cases such as configuration backup, validation, monitoring, and API-driven automation.

---

## 🎯 Goals

* Automate repetitive network tasks
* Reduce manual configuration errors
* Build reusable automation blocks
* Serve as a growing network automation toolkit

---

## 📌 Current Features

* SSH connectivity to network devices
* Bulk command execution
* Device list and command abstraction via files
* CLI output logging

---

## 🚀 Planned Features (Roadmap)

* Configuration backup & restore
* Device configuration validation
* Multi-vendor support
* Inventory management
* Error handling & retry logic
* API-based automation (REST / NETCONF)
* Integration with automation frameworks

---

## 📂 Repository Structure

```
.
├── ssh/                      # SSH-based automation scripts
│   ├── send_commands.py      # SSH command execution script
│   ├── IP_list.txt           # Target device IPs
│   ├── commands.txt          # Commands to execute
│   └── log.txt               # Execution logs
│
├── future_modules/           # Placeholder for upcoming automation scripts
│
├── README.md                 # Project documentation
```

> 📌 Structure may evolve as new automation modules are added.

---

## 🔧 Technologies Used

* Python 3
* SSH-based automation
* Text-based inventory & command files

---

## ▶️ Getting Started

### 1. Clone the Repository

```
git clone git@github.com:USERNAME/Network_Automation.git
cd Network_Automation
```

---

### 2. Install Requirements

```
pip install paramiko
```

---

### 3. Run an SSH Automation Script

```
cd ssh
python send_commands.py
```

---

## 📄 Output

* Command output is displayed in the terminal
* Logs are saved to a file for later review

---

## 🔐 Requirements

* Python 3.x
* SSH access enabled on target devices
* Valid credentials configured in the script

---

## ⚠️ Notes

* Scripts are intended for **lab and controlled environments**
* Always test commands before running them in production
* Handle credentials securely (environment variables recommended in future versions)

---

## 🧠 Best Practices (Recommended)

* Use virtual environments
* Version control every change
* Test scripts on non-production devices first
* Keep device inventories up to date

---

## 🤝 Contributions

This project is under active development.
Suggestions, improvements, and contributions are welcome.

---

## 📜 License

This project is for educational and automation practice purposes.
License details will be added in future versions.

---

