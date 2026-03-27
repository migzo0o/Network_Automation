# SSH Automation Script

This project is a Python script that uses the `paramiko` library to connect to Huawei network devices over SSH and execute predefined commands.

## 📌 Features

* Connect to multiple Huawei devices via SSH
* Execute bulk commands from a file
* Simple configuration using text files
* Output displayed in the CLI and saved to a log file

## 📂 Project Structure

```
.
├── send_commands.py   # Main script
├── IP_list.txt        # List of target device IPs
├── commands.txt       # Commands to execute
├── log.txt            # Output log file
```

## ⚙️ Configuration

### 1. Device IP List

Add the IP addresses of your target devices to `IP_list.txt` (one per line).

Example:

```
10.10.0.41
10.10.0.42
```

### 2. Commands File

Add the commands you want to execute in `commands.txt`.

An example SNMP configuration for Huawei devices is included.

## ▶️ Usage

1. Open a terminal or command prompt in the project directory.
2. Run the script:

```
python send_commands.py
```

## 📄 Output

* Command output will be displayed in the terminal.
* A copy of the output will also be saved in `log.txt`.

## 📦 Requirements

* Python 3.x
* `paramiko` library

Install dependencies with:

```
pip install paramiko
```

## ⚠️ Notes

* Ensure SSH access is enabled on all target devices.
* Verify credentials are correctly configured in the script before running.

