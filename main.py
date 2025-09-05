
# Simple Report Card Demo (console version)
def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Please enter a valid integer.")

def main():
    name = input("Student Name: ")
    roll = input("Roll No: ")
    math = get_int("Maths: ")
    phys = get_int("Physics: ")
    chem = get_int("Chemistry: ")
    eng = get_int("English: ")
    cs = get_int("Computer Science: ")

    marks = [math, phys, chem, eng, cs]
    total = sum(marks)
    percentage = total / len(marks)
    grade = ("A+" if percentage>=90 else "A" if percentage>=75 else "B" if percentage>=60 else "C" if percentage>=45 else "Fail")

    print("\n===== Report Card =====")
    print(f"Name: {name}\nRoll: {roll}\nTotal: {total}\nPercentage: {percentage:.2f}%\nGrade: {grade}")
    print("=======================")

if __name__ == '__main__':
    main()
