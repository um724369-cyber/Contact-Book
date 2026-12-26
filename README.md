# 📒 Contact Book App

### Your Contacts, Organized in One Place.

Contact Book is a simple and interactive contact management application developed using **Python and Streamlit**. It helps users store, search, update, organize, and manage personal contact information through a clean web interface.

---

## ✨ Key Features

- **Add Contacts:** Save names, phone numbers, email addresses, and residential addresses.
- **View Contacts:** Display all saved contacts in alphabetical order.
- **Smart Search:** Find contacts instantly using a name or phone number.
- **Update Information:** Edit existing contact details whenever required.
- **Delete Contacts:** Remove unwanted or outdated contact records.
- **JSON Data Storage:** Save contact information locally in a JSON file.
- **Dashboard:** View total contacts, saved emails, and available addresses.
- **Duplicate Prevention:** Prevent saving contacts with an already registered phone number.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic and backend |
| Streamlit | Interactive web interface |
| JSON | Contact data storage |
| OS Module | File handling |
| Pandas | Data handling dependency |

---

## 📂 Project Structure

```text
Contact_Book/
│
├── main.py
├── app.py
├── contacts.json
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Setup

Follow these steps to run the application on your computer.

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Open the Project Folder

```bash
cd Contact_Book
```

### 3. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python -m streamlit run app.py
```

The application will open automatically in your web browser.

---

## 📱 Application Modules

| Module | Description |
|---|---|
| Dashboard | Displays contact summary |
| Add Contact | Creates a new contact |
| View Contacts | Lists all saved contacts |
| Search Contact | Searches by name or phone |
| Update Contact | Modifies existing details |
| Delete Contact | Removes selected contacts |

---

## 💾 Data Management

The application uses a local JSON file (`contacts.json`) to store contact information.

Whenever a contact is added, updated, or deleted, the JSON file is automatically updated.

This allows contact records to remain available even after restarting the application.

**Note:** This project uses local file storage and is designed as a beginner-friendly contact management system, not a secure multi-user database.

---

## 🎯 Project Objective

The main objective of this project is to simplify contact management by providing an easy-to-use digital solution.

It demonstrates practical implementation of Python programming concepts, object-oriented programming, file handling, JSON data storage, and CRUD operations.

---

## 👨‍💻 Developer

**Developed by:** Umer Mansuri

**Training Platform:** PyNexia

**Project:** Week 2 – Contact Book App

**Framework:** Streamlit

**Programming Language:** Python

---

### ⭐ If you find this project useful, consider giving the repository a star!

