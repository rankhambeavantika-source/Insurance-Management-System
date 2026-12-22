# 🛡️✨ Insurance Management System | 🐍 Python • 🐼 Pandas • 📄 CSV 🚀

![Python](https://img.shields.io/badge/Python-Console%20App-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)
![CSV](https://img.shields.io/badge/Storage-CSV%20Files-217346?style=for-the-badge)

> 🚀✨ A menu-driven **Python** 🐍 application to manage insurance **customers** 👥, **policies** 📄 and **claims** 🧾, with data validation ✅ and built-in analytics 📊 using **Pandas** 🐼.

---

## 📑🧭 Table of Contents

| | | |
|---|---|---|
| 📌 [Project Overview](#-project-overview) | 🎯 [Features](#-features) | 🔄 [Workflow](#-workflow) |
| 🚀 [How to Run](#-how-to-run) | 🗂️ [Data Files](#-data-files) | 📜 [Business Rules](#-business-rules) |
| 📊 [Analytics](#-analytics) | 🔮 [Future Work](#-future-improvements) | 💖 [Author](#-author) |

---

## 📌🏦 Project Overview

| 📌 Item | 📝 Details |
|---|---|
| 🏦 Domain | 🛡️ Insurance Management |
| 🐍 Language | Python |
| 🐼 Library | Pandas |
| 💾 Storage | 📄 CSV files |
| 🖥️ Interface | ⌨️ Command-line menu |
| 🏷️ Policy Types | 🏥 Health • ❤️ Life • 🚗 Auto |

---

## 🎯🏆 Features

| 🔢 Option | ⚙️ Feature | 📝 What It Does |
|:---:|---|---|
| 1️⃣ | 🙋 Register Customer | Adds name, age, gender and annual income |
| 2️⃣ | 💰 Calculate Premium | Estimates the annual premium from age, BMI and smoking |
| 3️⃣ | 📄 Create Policy | Creates an Active policy for an existing customer |
| 4️⃣ | 🧾 Submit Claim | Checks policy status and remaining coverage |
| 5️⃣ | 📋 Show Records | Displays customers, policies and claims |
| 6️⃣ | 📊 Analytics | Shows totals, approval rate and policy summaries |
| 7️⃣ | 🔴 Deactivate Policy | Marks an Active policy as Inactive |
| 8️⃣ | ⚖️ Review Claim | Approves or rejects claims under review |
| 9️⃣ | 🚪 Exit | Closes the program |

---

## 🔄🚦 Workflow

```
 🙋 Register Customer
        ⬇️
 📄 Create Policy
        ⬇️
 🧾 Submit Claim
        ⬇️
 ✅ Auto Approve  /  ⏳ Under Review ➡️ ⚖️ Approve or Reject
        ⬇️
 📊 Analytics
```

---

## 🚀💻 How to Run

**1️⃣ Install Pandas** 🐼

```bash
pip install pandas
```

**2️⃣ Run the program** ▶️

```bash
python insurance_system.py
```

💡 CSV files are read from and saved in the folder you run the command from.

---

## 🗂️📦 Data Files

| 📄 File | 🔑 Columns |
|---|---|
| 👥 `customers.csv` | Customer ID, Name, Age, Gender, Income |
| 📄 `policies.csv` | Policy ID, Customer ID, Policy Type, Coverage, Status |
| 🧾 `claims.csv` | Claim ID, Policy ID, Claim Amount, Status |

🆕 You don't need to create these files first. Each one is created when you save its first record.

### 🔍✅ Data Validation

- ❓ Rejects blank values and missing columns
- 🔁 Rejects duplicate IDs
- 🔢 Checks numeric ranges (age from 1 to 120)
- 🏷️ Allows only valid gender, policy type and status values
- 🔗 Confirms every policy has a customer and every claim has a policy

---

## 📜⚖️ Business Rules

### 💰 Premium Formula

| 📌 Condition | 💵 Amount |
|---|---|
| 🟦 Base premium | ₹5,000 |
| 🎂 Age above 40 | + ₹3,000 |
| 👴 Age above 60 | + ₹5,000 (added on top of the above) |
| ⚖️ BMI 30 or higher | + ₹2,500 |
| 🚬 Smoker | + ₹10,000 |

### 🧾 Claim Rules

- 🟢 Claims are accepted only on **Active** policies
- 🛡️ A claim cannot exceed the remaining coverage (all non-rejected claims count)
- ✅ Claims up to **₹5,00,000** are approved automatically
- ⏳ Larger claims go **Under Review**

⚠️ The premium formula and approval limit are **demo rules**, not real insurance policy.

---

## 📊🔥 Analytics

- 👥 Total customers, policies and claims
- 🛡️ Total coverage amount
- 💰 Requested, approved, rejected and pending claim amounts
- 🎂 Average customer age
- ✅ Approval rate of decided claims
- 🏷️ Policy count and coverage by type
- 🏥 Approved claim amount by policy type

---

## 🔮🚀 Future Improvements

- 🗄️ Store data in MySQL instead of CSV
- 🖥️ Add a graphical or web interface
- 🔐 Add user login and roles
- 📈 Add charts to the analytics
- 🧪 Add automated tests

---

## 💖🌟 Author

**Avantika Rankhambe** 🌟

- 🔗 LinkedIn: [Avantika Rankhambe](https://www.linkedin.com/in/avantika-rankhambe-746808275)
- 🐙 GitHub: [rankhambeavantika-source](https://github.com/rankhambeavantika-source)
- 📧 Email: rankhambeavantika@gmail.com

⭐🌟 If you found this project useful, feel free to star the repository! 🌟⭐
