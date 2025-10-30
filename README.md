# 🧮 BMI Calculator (Tkinter + MySQL)

A simple Python GUI application built with **Tkinter** that calculates the **Body Mass Index (BMI)** and stores user data in a **MySQL database**.

---

## 🚀 Features
- Enter weight (kg) and height (cm)
- Displays BMI and category:
  - Underweight
  - Normal weight
  - Overweight
  - Obese
- Stores data into MySQL table `bmi_records`
- View all saved records within the app

---

## 🧰 Technologies Used
- Python 3
- Tkinter
- MySQL
- `mysql-connector-python`

---

## ⚙️ Setup Instructions

1. Clone this repository:
   ```bash
   git clone https://github.com/Sarvesh-1590/BMI_Calculator_Project.git
   cd BMI_Calculator_Project
2.Install dependencies:

  pip install mysql-connector-python


3.Create MySQL database:

  CREATE DATABASE bmi_db;


4.Run the app:

  python main.py
