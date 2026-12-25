def Area(radius):
    result = 3.14 * radius * radius
    return result


def main():
    r = float(input("Enter radius: "))

    ans = Area(r)
    print("Area of circle is:", ans)


if __name__ == "__main__":
    main()