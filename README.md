# Intelligent Retail Inventory, Billing & Sales Analytics System

## Project Overview

The Intelligent Retail Inventory, Billing & Sales Analytics System is a Python-based application designed to manage retail shop operations efficiently.

It helps users manage product inventory, handle sales transactions, generate bills, monitor low-stock products, and analyze sales revenue.

The project uses object-oriented programming (OOP) concepts and JSON-based file storage to maintain product and sales records.

## Features

- **Product Management:** Add Standard, Physical, and Digital products.
- **Inventory Management:** View all products and monitor available stock.
- **Billing System:** Sell products and generate bills automatically.
- **Stock Management:** Automatically update product quantities after sales.
- **Low Stock Alert:** Identify products with five or fewer units.
- **Sales Analytics:** Calculate total sales revenue.
- **Recent Sales:** View the latest five sales records.
- **Data Persistence:** Store product and sales information using JSON and JSONL files.
- **Backup System:** Create compressed sales backups using GZIP.

## Technologies Used

- Python
- Object-Oriented Programming (OOP)
- JSON
- JSONL (JSON Lines)
- GZIP
- File Handling
- Exception Handling

## Project Structure

```text
Intelligent-Retail-Inventory-Billing-Sales-Analytics-System/
│
├── main.py
├── models.py
├── services.py
├── storage.py
├── exceptions.py
│
├── data/
│   ├── products.json
│   └── sales.jsonl
│
├── backups/
│   └── sales_backup.jsonl.gz
│
└── README.md
```

## Module Description

| File | Description |
|---|---|
| `main.py` | Displays the menu and handles user interaction. |
| `models.py` | Defines the Product class and product-related calculations. |
| `services.py` | Handles inventory operations, sales and analytics. |
| `storage.py` | Manages reading, writing and backup of files. |
| `exceptions.py` | Defines custom exceptions for error handling. |

## Installation and Setup

### 1. Install Python

Download and install Python from:

https://www.python.org/downloads/

### 2. Clone or Download the Project

Download the project and extract it into your desired folder.

### 3. Open the Project Folder

Open the project folder using VS Code or your preferred Python editor.

### 4. Run the Application

Open the terminal and execute:

```bash
python main.py
```

No external Python packages are required if the project uses only the standard-library modules.

## Application Menu

When you run the application, the following menu is displayed:

```text
========== RETAIL MANAGEMENT SYSTEM ==========

1. Add Standard Product
2. Add Physical Product
3. Add Digital Product
4. View All Products
5. Sell Product and Generate Bill
6. View Low Stock Products
7. View Product Names
8. View Stock Status
9. View Total Sales Revenue
10. View Recent Sales
11. Create Sales Backup
0. Exit

===============================================

Enter your choice:
```

## Product Pricing Rules

The application supports three product types:

| Product Type | Pricing Rule |
|---|---|
| Standard Product | Base Price |
| Physical Product | Base Price + 20 |
| Digital Product | Base Price - 10% |

*These are the pricing rules implemented in the project.*

## Data Storage

The application uses local files to store information.

**1. products.json**

Stores product information, including product ID, name, price, quantity and product type.

**2. sales.jsonl**

Stores sales transactions, with one JSON record per line.

**3. sales_backup.jsonl.gz**

Stores a compressed backup of the sales records.

## Python Concepts Implemented

- Classes and Objects
- Constructors (`__init__`)
- Instance Methods
- Dictionaries and Lists
- Loops and Conditional Statements
- Functions and Function Calling
- File Handling
- JSON Serialization and Deserialization
- Exception Handling
- Date and Time Handling
- List Slicing
- Object-Oriented Programming

## Future Improvements

- Add product update and delete options.
- Generate PDF bills and invoices.
- Add a graphical user interface (GUI).
- Integrate a database such as SQLite or MySQL.
- Generate monthly and yearly sales reports.
- Add user authentication and role-based access.

## Conclusion

This project demonstrates how Python can be used to develop a retail management application with inventory control, billing, sales tracking and basic analytics.

It provides practical experience in Object-Oriented Programming, file handling, data management and exception handling.

---

**Project:** Intelligent Retail Inventory, Billing & Sales Analytics System  
**Language:** Python  
**Storage:** JSON and JSONL  
**Application Type:** Console-Based Retail Management System
