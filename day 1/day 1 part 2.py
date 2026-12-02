dict = {}
x, y, z = [0, 6], [0, 6], [0, 6]

def main():
    with open ("day1input.txt", "r") as lines:
        for key in lines:
            if key in dict:
                dict[key] += 1
            else:
                dict[key] = 1

    for key, value in dict.items():
        if int(value) < x[1]:
            z[0] = y[0]
            z[1] = y[1]

            y[0] = x[0]
            y[1] = x[1]

            x[0] = int(key)
            x[1] = value

            print(x, y, z)

        elif int(value) < y[1]:
            z[0] = y[0]
            z[1] = y[1]

            y[0] = int(key)
            y[1] = value

            print(x, y, z)

        elif int(value) < z[1]:
            z[0] = int(key)
            z[1] = value

            print(x, y, z)


main()
print(x, y, z)
print(x[0] * y[0] *z[0])
# print(f'{key.replace('\n','')} | {value} | case 1')