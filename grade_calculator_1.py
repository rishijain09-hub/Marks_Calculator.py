# ============================================
# Student Grade Calculator
# Author: Rishi Jain
# B.Tech IT | Poornima College of Engineering
# ============================================

def get_grade(percentage):
    if percentage >= 90:
        return "A+ (Outstanding)"
    elif percentage >= 80:
        return "A  (Excellent)"
    elif percentage >= 70:
        return "B  (Good)"
    elif percentage >= 60:
        return "C  (Average)"
    elif percentage >= 50:
        return "D  (Pass)"
    else:
        return "F  (Fail)"

def get_remarks(percentage):
    if percentage >= 90:
        return "Exceptional performance! Keep it up!"
    elif percentage >= 80:
        return "Great work! You're doing really well."
    elif percentage >= 70:
        return "Good performance. Keep pushing forward."
    elif percentage >= 60:
        return "Decent effort. There's room to improve."
    elif percentage >= 50:
        return "You passed. Work harder next time."
    else:
        return "Don't give up. Consistent effort pays off."

def calculate_results(subjects):
    total_marks     = sum(m for _, m, _ in subjects)
    total_max_marks = sum(mx for _, _, mx in subjects)
    percentage      = (total_marks / total_max_marks) * 100
    grade           = get_grade(percentage)
    remarks         = get_remarks(percentage)
    return total_marks, total_max_marks, percentage, grade, remarks

def print_report(name, subjects, total, total_max, percentage, grade, remarks):
    print("\n" + "=" * 50)
    print("       STUDENT GRADE REPORT CARD")
    print("=" * 50)
    print(f"  Student Name : {name}")
    print("-" * 50)
    print(f"  {'Subject':<20} {'Marks':>8} {'Max':>8}")
    print("-" * 50)
    for subject, marks, max_marks in subjects:
        print(f"  {subject:<20} {marks:>8} {max_marks:>8}")
    print("-" * 50)
    print(f"  {'Total':<20} {total:>8} {total_max:>8}")
    print(f"  {'Percentage':<20} {percentage:>7.2f}%")
    print(f"  {'Grade':<20} {grade:>10}")
    print(f"\n  Remarks: {remarks}")
    print("=" * 50)

def main():
    print("=" * 50)
    print("    STUDENT GRADE CALCULATOR")
    print("    B.Tech IT | Poornima College, Jaipur")
    print("=" * 50)

    name = input("\nEnter Student Name: ").strip()
    if not name:
        print("Error: Name cannot be empty.")
        return

    try:
        num_subjects = int(input("Enter number of subjects: "))
        if num_subjects <= 0:
            print("Error: Number of subjects must be positive.")
            return
    except ValueError:
        print("Error: Please enter a valid number.")
        return

    subjects = []
    print("\nEnter subject details:")
    print("-" * 30)

    for i in range(num_subjects):
        subject_name = input(f"Subject {i+1} name: ").strip()
        if not subject_name:
            subject_name = f"Subject {i+1}"
        try:
            marks     = float(input(f"Marks obtained in {subject_name}: "))
            max_marks = float(input(f"Maximum marks for {subject_name}: "))
            if marks < 0 or max_marks <= 0 or marks > max_marks:
                print("Error: Invalid marks entered.")
                return
            subjects.append((subject_name, marks, max_marks))
        except ValueError:
            print("Error: Please enter valid numeric marks.")
            return

    total, total_max, percentage, grade, remarks = calculate_results(subjects)
    print_report(name, subjects, total, total_max, percentage, grade, remarks)

    again = input("\nCalculate for another student? (yes/no): ").strip().lower()
    if again == "yes":
        main()
    else:
        print("\nThank you for using Student Grade Calculator!")
        print("Built by Rishi Jain | Poornima College of Engineering\n")

if __name__ == "__main__":
    main()
