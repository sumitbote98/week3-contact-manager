# 📞 Contact Management System

---

## 📌 Project Description

A comprehensive contact management system built using Python. This project uses **functions and dictionaries** to store and manage contact details efficiently. It supports CRUD operations, search functionality, and data persistence using JSON.

---

## 🎯 Objectives

* Implement Python functions for modular programming
* Use dictionaries for structured data storage
* Perform CRUD operations (Create, Read, Update, Delete)
* Apply input validation and error handling
* Store and retrieve data using JSON

---

## 🧠 What I Learned

1. Functions – reusable blocks of code
2. Dictionaries – key-value data storage
3. String Methods – formatting and cleaning input
4. File Handling – JSON read/write
5. Validation – ensuring correct input
6. Error Handling – preventing crashes

---

## ✨ Features

* ✅ Add new contacts with validation
* ✅ Search contacts (partial matching)
* ✅ Update contact details
* ✅ Delete contacts
* ✅ Display all contacts
* ✅ Save contacts to JSON file
* ✅ Load contacts on startup
* ✅ Export contacts to CSV
* ✅ Contact statistics
* ✅ Email and phone validation
* ✅ Menu-driven interface

---

## ▶️ How to Run

```bash
cd week3-contact-manager
python contacts_manager.py
```

Run tests:

```bash
python test_contacts.py
```

---

## 🗂️ Project Structure

```
week3-contact-manager/
│── contacts_manager.py
│── contacts_data.json
│── test_contacts.py
│── README.md
│── requirements.txt
└── screenshots/
    │── menu.png
    │── add.png
    │── search.png
    │── json.png
```

---

## 📊 Data Structure

```python
contacts = {
    "John Doe": {
        "phone": "+1234567890",
        "email": "john@example.com",
        "address": "123 Main St",
        "group": "Friends"
    }
}
```

---

## 📋 Sample Menu

```
1. Add Contact
2. Search Contact
3. Update Contact
4. Delete Contact
5. View All Contacts
6. Export to CSV
7. Statistics
8. Exit
```

---

## 📈 Sample Output

```
Search Results for 'john':

1. John Doe
   Phone: +1234567890
   Email: john@example.com

Found 1 contact
```

---

## 📸 Screenshots

### 🔹 Main Menu

![all](w3.png)



---

## ⚠️ Challenges & Solutions

**Challenge:** Duplicate contacts
**Solution:** Prevented duplicates using dictionary keys

**Challenge:** Invalid phone numbers
**Solution:** Used validation with digit filtering

**Challenge:** Case-sensitive search
**Solution:** Used lowercase comparison

**Challenge:** Data persistence
**Solution:** Used JSON file handling

---

## 🧪 Testing

* Tested add, search, update, delete
* Tested invalid inputs
* Verified JSON saving/loading
* Tested partial search

---

## ✅ Technical Requirements Completed

✔ Dictionary used for storage
✔ Separate functions for CRUD
✔ Input validation implemented
✔ String methods used
✔ Partial search implemented
✔ File handling (JSON)
✔ Menu-driven interface
✔ Error handling

---

## 🧠 Conclusion

This project demonstrates how Python can be used to build a real-world contact management system. It improves understanding of functions, dictionaries, file handling, and validation.

---

## 🚀 Future Improvements

* Add GUI (Tkinter)
* Add login system
* Use database (MySQL)
* Add sorting/filtering

---
