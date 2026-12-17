# 🚀 Gen-Ai & Python Learning Journey

Welcome to the **Gen-Ai & Python** repository! This repository documents my hands-on Python programming journey—covering core fundamentals, Object-Oriented Programming (OOP), virtual environments, mini-projects, and structured course assignments.

---

## 📁 Repository Structure

```text
.
├── Python-len/
│   ├── PYTHON/              # Topic-wise Core Python (01 Basics → 17 OOP)
│   └── virtual/             # Virtual environment setup & requirements.txt
└── projects/
    ├── dsa_mini_projects/   # DSA practice mini-projects (in progress)
    ├── tutedude_assignment/ # Graded course assignments (Assignments 1–7 & Modules)
    └── *.py / *.ipynb       # Standalone Python mini-projects
```

---

## 📘 1. Core Python (`Python-len/PYTHON`)

Topic-by-topic scripts (`.py`) and Jupyter notebooks (`.ipynb`):

| Section | Folder | Topics Covered |
| :--- | :--- | :--- |
| **01** | `01_Variables` | Variables, naming basics, mini-projects (`calculator.py`, `shop_system.py`) |
| **02** | `02_Data_Types` | Primitive & built-in data types (`1.py`, `1.ipynb`, `data_types_demo.py`) |
| **03** | `03_Type_Conversion` | Implicit & explicit type casting (`1.py`, `1mini.py`) |
| **04** | `04_Operators` | Arithmetic, comparison, logical, bitwise & assignment operators (`1.py`–`7.py`, `mini.py`) |
| **05** | `05_Input_Output` | I/O formatting, built-in modules demo (`5.1_modules`), loading animations |
| **06** | `06_Conditions` | `if` / `elif` / `else` logic and decision mini-projects (`1.py`–`5.py`, `mini1.py`, `mini2.py`) |
| **07** | `07_Loops` | `for` & `while` loops, `break`/`continue`/`pass`, countdown mini-projects |
| **08** | `08_Strings` | String indexing, slicing, encoding (`UTF-8`), and string methods |
| **09** | `09_Lists` | List creation, slicing, mutation, and list methods |
| **10** | `10_Tuples` | Immutable sequences, packing & unpacking |
| **11** | `11_Sets` | Unique collections and set operations |
| **12** | `12_Dictionary` | Key-value mappings, nested dicts, and dictionary methods |
| **12.1** | `12.1_advanced_datatypes` | `collections.namedtuple` and `arrow` datetime utilities |
| **13** | `13_functions` | Functions, return values, `lambda`, `map`, and `filter` |
| **14** | `14.exception_handling` | `try` / `except` / `else` / `finally` and error handling patterns |
| **15** | `15_filehandaling` | File I/O (`read`, `write`, `append`) and `os` library (`15.1os_lib`) |
| **16** | `16_modules_pakages` | Importing modules, CSV/random/math utilities, custom `package_folder` |
| **17** | `17_oop` | Complete OOP suite: `oop.ipynb`, `inheritance.ipynb`, `polymorphism.ipynb`, `encapsulation.ipynb`, `abstraction.ipynb`, `magic_method.ipynb` |

---

## 🛠️ 2. Projects & Assignments (`projects/`)

### 🎮 Mini Projects
- **Hangman Game** (`projects/hangman.py`, `projects/1hangman.ipynb`) – Word-guessing console game.
- **Caesar Cipher** (`projects/caesar_cipher.py`) – Shift-based text encryption script.
- **Silent Auction / Bidder** (`projects/bidder.py`) – Blind bidding console application.
- **Grading Program** (`projects/grad.py`) – Student score evaluation and grading utility.
- **Life in Weeks** (`projects/life_in_weaks.py`) – Calculates remaining weeks up to age 90.
- **Love Calculator** (`projects/love_cal.py`) – Name compatibility scoring script.
- **DSA Mini Projects** (`projects/dsa_mini_projects/`) – Basic & advanced DSA exercises (in progress).

### 📚 Tutedude Assignments (`projects/tutedude_assignment/`)
- **Assignment 1** (`task1.py`–`task4.py`): Python basics, variables, and expressions.
- **Assignment 2** (`task1.py`–`task4.py`): Data structures, lists, and operations.
- **Assignment 3** (`task1.py`–`task7.py`): Conditionals, loops, and logic building.
- **Assignment 4** (`task1.py`–`task7.py`): File handling, sales analytics, and discount report generation.
- **Assignment 6** (`task1.py`–`task5.py`): Exception handling (`try`, `except`, `else`, `finally`, custom `ValueError` validation).
- **Assignment 7** (`task1.py`–`task7.py`): Object-Oriented Programming — `Product` class, private attributes & getters/setters, inheritance & method overriding (`Electronicproduct`, `laptop`, `Mobile`), abstraction (`ABC` payment methods), operator overloading (`__add__`, `__str__`), and an inventory/store management system.
- **Modules Assignment** (`modules_assignment/`): Custom modules (`math_utils.py`, `string_utils.py`) and `shop_packages` (`billing.py`, `discount.py`).

---

## ⚙️ Setup & How to Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/134push/Gen-Ai.git
   cd Gen-Ai
   ```

2. **Create and activate a virtual environment (Windows PowerShell):**
   ```powershell
   cd Python-len\virtual
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```
   *(Installed packages include `numpy`, `pandas`, `matplotlib`, `requests`, `python-dotenv`, and `ipykernel` for running `.ipynb` notebooks.)*

3. **Run any Python script:**
   ```powershell
   python projects/hangman.py
   ```
