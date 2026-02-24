# 🛡️ QR Scanner Engine

A CLI-based Redirect & URL Security Scanner that analyzes redirect chains and detects suspicious domains before you open them.

This project helps identify:

* Multiple redirect hops
* Suspicious domain extensions (.ru, .tk, .xyz, etc.)
* Non-HTTPS websites
* Newly registered domains
* Basic phishing-style redirection attacks

---

# 📂 Project Structure

```
qr_scanner_engine/
│
├── scanner.py
├── redirect_analyzer.py
├── risk_engine.py
├── utils.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# 🚀 Installation & Usage

You can run this project in **two ways**:

---

# ✅ CASE 1: Run WITHOUT Virtual Environment (Simple Method)

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/qr_scanner_engine.git
cd qr_scanner_engine
```

Or download ZIP and extract.

---

### 2️⃣ Install Required Libraries Globally

```
pip install -r requirements.txt
```

If `pip` doesn't work:

```
python -m pip install -r requirements.txt
```

---

### 3️⃣ Run the Scanner

```
python scanner.py <url>
```

Example:

```
python scanner.py http://example.com
```

✔ This method is simple and works fine for personal learning.

⚠ Not recommended for large or multiple projects because packages install globally.

---

# 🛡️ CASE 2: Run WITH Virtual Environment (Professional Method – Recommended)

This keeps your project clean and isolated.

---

### 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/qr_scanner_engine.git
cd qr_scanner_engine
```

---

### 2️⃣ Create Virtual Environment

```
python -m venv venv
```

---

### 3️⃣ Activate Virtual Environment

**Windows (PowerShell):**

```
venv\Scripts\activate
```

**Windows (Command Prompt):**

```
venv\Scripts\activate.bat
```

**Linux / Kali:**

```
source venv/bin/activate
```

You should now see:

```
(venv)
```

---

### 4️⃣ Install Dependencies Inside Environment

```
pip install -r requirements.txt
```

---

### 5️⃣ Run the Scanner

```
python scanner.py <url>
```

Example:

```
python scanner.py http://example.com
```

---

### 6️⃣ Deactivate When Finished

```
deactivate
```

---

# 📊 Example Output

```
Scanning: http://bit.ly/test

Redirect Chain:
1. http://bit.ly/test
2. https://payment.com
3. http://malicious-site.ru

Final Score: 50
Verdict: MALICIOUS
```

---

# 📌 Which Method Should You Use?

| Situation                     | Recommended Method |
| ----------------------------- | ------------------ |
| Beginner / Small project      | Without venv       |
| Multiple projects             | With venv          |
| Internship / Professional use | With venv          |
| Clean system setup            | With venv          |

---

# ⚠ Disclaimer

This project is created for educational and research purposes only.
Do not use this tool for illegal activities.

---

# 👨‍💻 Author

Cybersecurity Learning Project
CLI Redirect Analysis Engine

---

# ⭐ Future Improvements

* QR Image Scanning Support
* VirusTotal API Integration
* JSON Report Export
* Colored CLI Output
* Installable CLI Package

---

Replace the GitHub link with your actual repository URL before publishing.
