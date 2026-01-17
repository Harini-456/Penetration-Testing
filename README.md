# Penetration Testing Toolkit (Python)

## Project Overview
The Penetration Testing Toolkit is a Python‑based command‑line tool created for educational purposes. It helps users understand basic cybersecurity and penetration testing concepts in authorized environments only.

The project allows users to:

- Scan a target system to find open network ports.
- Identify common services running on those ports.
- Check the strength of passwords to promote better security practices.

The toolkit integrates multiple modules such as **Port Scanner**, **Service Detection** and, **Password Strength Checker**, all managed via a **menu-driven interface**.

---

## Objectives
- Learn and implement basic penetration testing techniques  
- Understand networking concepts and Python socket programming  
- Design a modular and extensible security toolkit  
- Promote ethical awareness in cybersecurity practices  

---

## Features / Modules

### 1. Banner Module
- Displays project information and ethical disclaimer  
- Improves professional presentation  

### 2. Port Scanner Module
- Scans a target IP address for open TCP ports  
- Helps understand accessible ports and networking fundamentals  

### 3. Service Detection Module
- Detects services running on open ports (e.g., HTTP, FTP)  
- Demonstrates basic service enumeration  

### 4. Password Strength Checker
- Evaluates password strength based on length and complexity  
- Categorizes passwords as Weak, Medium, or Strong    

---

## Technologies Used
- Python 3.x  
- Libraries: `socket`, `re`, `datetime`  
- Command-Line Interface (CLI)  
- Windows  

---

## How to Run the Project
1. Install **Python 3.x**  
2. Clone or download the project folder  
3. Navigate to the project directory in terminal  
4. Run the main script:  
```bash
    python main.py