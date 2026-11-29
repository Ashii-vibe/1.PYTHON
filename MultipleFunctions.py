class Multiplefunctions:

    def Subfields():
        print("Subfields in AI are:")
        mylist = [
            "Machine Learning",
            "Neural Networks",
            "Vision",
            "Robotics",
            "Speech processing",
            "Natural Language Processing",
        ]
        for item in mylist:
            print(item)

    def Eligibility():
        gender = input("Your Gender: ")
        age = int(input("Your Age: "))
        if gender == "Male" and age >= 21:
            print("ELIGIBLE")
        elif gender == "Female" and age >= 18:
            print("ELIGIBLE")
        else:
            print("NOT ELIGIBLE")

    def Percentage():
        Sub1 = int(input("Subject1: "))
        Sub2 = int(input("Subject2: "))
        Sub3 = int(input("Subject3: "))
        Sub4 = int(input("Subject4: "))
        Sub5 = int(input("Subject5: "))
        add = Sub1 + Sub2 + Sub3 + Sub4 + Sub5
        print("Total :", add)
        per = add / 5
        print("Percentage :", per)

    def triangle():
        hgt = int(input("Height: "))
        brt = int(input("Breadth: "))
        area = (hgt * brt) / 2
        print("Area of Triangle:", area)
        hgt1 = int(input("Height1: "))
        hgt2 = int(input("Height2: "))
        breadth = int(input("Breadth: "))
        perimeter = hgt1 + hgt2 + breadth
        print("Perimeter of Triangle:", perimeter)