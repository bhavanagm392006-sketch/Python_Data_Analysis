import mysql.connector

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="bhav@2006",
    database="Alexa"
)

cursor = db.cursor()

cursor.execute("SELECT * FROM student")
data = cursor.fetchall()

p1, p2, p3, p4 = [], [], [], []

for row in data:
    if 1 <= row[0] <= 25:
        p1.append(row)
    elif 26 <= row[0] <= 50:
        p2.append(row)
    elif 51 <= row[0] <= 75:
        p3.append(row)
    elif 76 <= row[0] <= 100:
        p4.append(row)

while True:
    print("\nMENU")
    print("1. P1 Records")
    print("2. P2 Records")
    print("3. P3 Records")
    print("4. P4 Records")
    print("5. All Records")
    print("6. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        print("P1:", p1)
    elif choice == 2:
        print("P2:", p2)
    elif choice == 3:
        print("P3:", p3)
    elif choice == 4:
        print("P4:", p4)
    elif choice == 5:
        print("All:", data)
    elif choice == 6:
        break
    else:
        print("Invalid choice")

db.close()