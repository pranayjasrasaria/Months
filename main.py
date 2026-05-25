import calendar
def display_month_names():
    """
    Displays all month names from January to December.
    Uses the built-in calendar module for accuracy.
    """
    months = list(calendar.month_name)[1:]
    print("Months of the Year:")
    for month in months:
        print(month)
if __name__ == "__main__":
    try:
        display_month_names()
    except Exception as e:
        print(f"An error occurred: {e}")