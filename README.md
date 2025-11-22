
#Library Late Fee Calculator

# 📚 Library Late Fee Calculator

## Project Overview

This project implements a practical, automated solution for calculating late return fees for library books. It is a foundational application that demonstrates core programming concepts, including conditional logic, date-time manipulation, and user input handling, connecting theory to a real-world **Productivity & Automation** challenge within the library domain.

The solution is developed in **Python** and uses the built-in `datetime` module for robust and accurate date difference calculation.

## ⚙️ Core Functionality & Rules

The calculator follows a defined set of business rules, which can be easily modified in the configuration section of the script.

| Rule | Value (Configurable) | Description |
| :--- | :--- | :--- |
| **Daily Rate** | **₹5.00** | The fee applied for each chargeable day overdue. |
| **Grace Period** | **3 days** | The number of days after the official due date before the daily rate starts accruing. |
| **Maximum Fee** | **₹500.00** | The maximum cumulative late fee a single patron can be charged for one book. |

### Formula

The late fee is calculated based on the days overdue, subtracting the grace period, and then applying the daily rate, up to the maximum fee limit.

$$
\text{Total Fee} = \min\left( \text{Max Fee}, \quad (\text{Days Overdue} - \text{Grace Period}) \times \text{Daily Rate} \right)
$$
where $\text{Days Overdue}$ is the difference between the Return Date and the Due Date.

***

## 🚀 Getting Started

### Prerequisites

You need **Python 3** installed on your system to run this script.

### Installation and Setup

1.  **Clone the Repository:**
    ```bash
    git clone [YOUR_GITHUB_REPOSITORY_URL]
    cd library-fee-calculator
    ```

2.  **Run the Script:**
    Execute the Python file directly from your terminal:
    ```bash
    python late_fee_calculator.py
    ```

### How to Use

The application is run via the command-line interface (CLI).

1.  When prompted, enter the dates in the strict format: **YYYY-MM-DD** (e.g., `2025-11-20`).
2.  The program will output the detailed calculation steps, the number of overdue days, and the final late fee.

***

## 🧪 Testing and Test Cases

The following test cases demonstrate the core logic, including the grace period and the maximum fee limit.

| Case | Due Date | Return Date | Total Days Overdue | Expected Calculation | Expected Fee |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1: On Time** | `2025-11-01` | `2025-11-01` | 0 | Returns 0 | **₹0.00** |
| **2: Within Grace** | `2025-11-01` | `2025-11-03` | 2 | Returns 0 due to grace period (3 days) | **₹0.00** |
| **3: Standard Fee** | `2025-11-01` | `2025-11-10` | 9 | $(9 - 3) \text{ chargeable days} \times 5$ | **₹30.00** |
| **4: Max Fee Limit** | `2025-01-01` | `2025-12-01` | 334 | Calculated fee: $(334 - 3) \times 5 = \text{₹}1655.00$ | **₹500.00** (Max Fee Applied) |

***

## 📁 Repository Structure

Your repository must adhere to the following structure for automated evaluation:
