from datetime import datetime
from math import floor

# --- CONFIGURATION ---
DAILY_RATE_INR = 5.00  # The fee charged per overdue day
GRACE_PERIOD_DAYS = 3  # Number of days after the due date before fees start
MAX_FEE_INR = 500.00  # The maximum late fee a patron can be charged

def calculate_late_fee(due_date_str, return_date_str):
    """
    Calculates the library late fee based on due and return dates.

    :param due_date_str: The date the book was due (format YYYY-MM-DD).
    :param return_date_str: The date the book was returned (format YYYY-MM-DD).
    :return: The calculated late fee amount in INR.
    """
    try:
        # 1. Convert string dates to datetime objects
        date_format = "%Y-%m-%d"
        due_date = datetime.strptime(due_date_str, date_format)
        return_date = datetime.strptime(return_date_str, date_format)

    except ValueError:
        print("\n❌ Error: Invalid date format. Please use YYYY-MM-DD.")
        return None

    # 2. Calculate the difference in days
    time_difference = return_date - due_date
    
    # Use floor to ensure we only count full days overdue
    # Use max(0, ...) to handle cases where return_date < due_date
    days_overdue = max(0, time_difference.days)

    print(f"\n--- Calculation Details ---")
    print(f"Due Date: {due_date.strftime(date_format)}")
    print(f"Return Date: {return_date.strftime(date_format)}")
    print(f"Total Days Overdue: {days_overdue} days")
    print(f"Grace Period: {GRACE_PERIOD_DAYS} days")
    print(f"Daily Rate: ₹{DAILY_RATE_INR:.2f}")

    # 3. Apply Grace Period
    if days_overdue <= GRACE_PERIOD_DAYS:
        print("\n✅ Status: Returned within the grace period.")
        return 0.00
    
    # 4. Calculate the Fee
    chargeable_days = days_overdue - GRACE_PERIOD_DAYS
    calculated_fee = chargeable_days * DAILY_RATE_INR

    print(f"Chargeable Days (Overdue - Grace): {chargeable_days} days")
    
    # 5. Apply Maximum Fee Limit
    if calculated_fee > MAX_FEE_INR:
        final_fee = MAX_FEE_INR
        print(f"⚠️ Warning: Calculated fee exceeded the maximum limit (₹{MAX_FEE_INR:.2f}).")
    else:
        final_fee = calculated_fee
        
    return final_fee

# --- MAIN EXECUTION BLOCK ---
if __name__ == "__main__":
    
    print("📚 Library Late Fee Calculator")
    print("---------------------------------")
    print("Please enter dates in YYYY-MM-DD format (e.g., 2025-11-20).")

    # Get input from the user
    while True:
        due_date_input = input("Enter the Book Due Date (YYYY-MM-DD): ").strip()
        if due_date_input:
            break
        print("Due date cannot be empty.")
    
    while True:
        return_date_input = input("Enter the Book Return Date (YYYY-MM-DD): ").strip()
        if return_date_input:
            break
        print("Return date cannot be empty.")
        
    # Calculate the fee
    fee = calculate_late_fee(due_date_input, return_date_input)

    # Display the result
    if fee is not None:
        print("\n=================================")
        print(f"💸 FINAL LATE FEE: ₹{fee:.2f}")
        print("=================================")

