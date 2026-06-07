def circle():
    r = float(input("Enter radius: "))
    area = 3.14 * r**2
    print("radius =", r)
    return area

print("Area =", circle())