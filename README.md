# fiber-optic-spare-part-management
Python-based Fiber Optic Spare Part Management System featuring CRUD operations, serial number search, data filtering, and input validation for Capstone Project Module 1.

## 1. Project Overview

The Fiber Optic Spare Part Management System is a Python-based 
application designed to manage spare part inventory for fiber 
optic transmission and telecommunication equipment.

This application provides a menu-driven interface that allows 
users to create, read, update, and delete spare part data 
efficiently.

## 2. Background

In telecommunication network operations, spare part availability 
plays an important role in maintaining network reliability and 
minimizing service downtime.

Managing spare parts manually can lead to difficulties in 
tracking inventory, identifying equipment locations, monitoring 
equipment conditions, and checking spare part availability.

This project was developed to provide a simple and structured 
solution for spare part inventory management.

## 3. Project Objectives

- Simplify spare part inventory management.
- Provide quick access to spare part information.
- Track spare part locations and conditions.
- Monitor spare part availability.
- Prevent duplicate serial number entries.
- Implement CRUD operations using Python.
- Apply input validation to improve data accuracy.

## 4. Data Structure

The application contains nine data fields:

| Field | Description |

| Spare ID | Spare part identification |
| Module | Equipment or module name |
| Manufacture Date | Equipment manufacturing date |
| Part Number | Manufacturer part number |
| Serial Number | Unique equipment identifier |
| Version | Equipment version |
| Location | Current spare part location |
| Condition | Equipment condition |
| Status | Spare part availability status |

The Serial Number is used as the unique key to identify 
each individual spare part.

## 5. Application Features

### A. Read Spare Part Data

- Display all spare parts.
- Search by serial number.
- Filter by module.
- Filter by location.
- Filter by condition.
- Filter by status.
- Display the total number of spare parts found.

### B. Create Spare Part Data

- Add new spare part information.
- Check for duplicate serial numbers.
- Validate user input.
- Request confirmation before saving data.

### C. Update Spare Part Data

- Update spare part location.
- Update spare part condition.
- Update spare part status.
- Search for spare parts using serial numbers.
- Request confirmation before updating data.

### D. Delete Spare Part Data

- Delete spare parts by serial number.
- Display spare part details before deletion.
- Request confirmation before deleting data.
- Handle serial numbers that do not exist.

### E. Exit Program

- Terminate the application safely.

## 6. Python Concepts Implemented

- Variables and data types
- Lists and dictionaries
- Conditional statements
- For loops and while loops
- Functions
- String manipulation
- Formatted strings (f-strings)
- Data searching and filtering
- Input validation
- CRUD operations

## 7. Program Flow

The application starts by displaying the main menu:

1. Read Spare Part Data
2. Create Spare Part Data
3. Update Spare Part Data
4. Delete Spare Part Data
5. Exit Program

Users can select the required operation and navigate through 
the corresponding submenu.

After completing an operation, users can return to the main 
menu or exit the application.

## 8. How to Run the Program

### Requirements

- Python 3
- Terminal or Python-compatible code editor

### Instructions

1. Download the Python source code from this repository.
2. Open the terminal.
3. Navigate to the directory containing the Python file.
4. Run the following command:

    python3 Abu_Hasan_Capstone_Modul_1.py

5. Select the desired operation from the main menu.

## 9. Current Limitations and Future Development

The current version stores data in memory during program 
execution. Changes are not permanently saved after the 
application is closed.

Potential future improvements include:

- CSV or Excel data storage
- MySQL database integration
- Spare part movement history
- Inventory reporting and visualization
- Low stock notifications

## 10. Conclusion

The Fiber Optic Spare Part Management System demonstrates 
the practical implementation of fundamental Python programming 
concepts through a telecommunication inventory management 
case study.

This project provides a foundation for developing a more 
advanced spare part management system that can support 
network operation and maintenance activities.

## 11. Author

**Abu Hasan**

Capstone Project Module 1 - Python Programming
