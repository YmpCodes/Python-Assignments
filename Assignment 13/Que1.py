def Area(length, width):
    result = length * width
    return result


def main():
    l = int(input("Enter length: "))
    w = int(input("Enter width: "))

    ans = Area(l, w)
    print("Area of rectangle is:", ans)


if __name__ == "__main__":
    main()