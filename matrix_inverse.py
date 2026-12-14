
def get_minor(matrix, row, col):
    return [
        [matrix[i][j] for j in range(len(matrix)) if j != col]
        for i in range(len(matrix))
        if i != row
    ]


def determinant(matrix):
    n = len(matrix)

    if n == 1:
        return matrix[0][0]

    if n == 2:
        return (
            matrix[0][0] * matrix[1][1]
            - matrix[0][1] * matrix[1][0]
        )

    if n == 3:
        a, b, c = matrix[0]
        d, e, f = matrix[1]
        g, h, i = matrix[2]

        # სარუსის წესი
        return (
            a * e * i + b * f * g + c * d * h
            - c * e * g - b * d * i - a * f * h
        )

    # კოფაქტორების მეთოდი
    result = 0

    for col in range(n):
        minor = get_minor(matrix, 0, col)
        result += (
            (-1) ** col
            * matrix[0][col]
            * determinant(minor)
        )

    return result


def inverse_matrix(matrix):
    n = len(matrix)
    det = determinant(matrix)

    if abs(det) < 1e-10:
        return None

    cofactors = []

    for i in range(n):
        row = []

        for j in range(n):
            minor = get_minor(matrix, i, j)
            value = ((-1) ** (i + j)) * determinant(minor)
            row.append(value)

        cofactors.append(row)

    # ტრანსპონირება და დეტერმინანტზე გაყოფა
    inverse = []

    for i in range(n):
        row = []

        for j in range(n):
            row.append(cofactors[j][i] / det)

        inverse.append(row)

    return inverse


def print_matrix(matrix):
    for row in matrix:
        print("  ".join(f"{value:10.4f}" for value in row))


def get_matrix(n):
    matrix = []

    print(f"\nშეიყვანე მატრიცის {n} მწკრივი.")
    print(f"თითოეულ მწკრივში უნდა იყოს {n} რიცხვი.")

    for i in range(n):
        while True:
            try:
                values = input(f"{i + 1}-ე მწკრივი: ").split()

                if len(values) != n:
                    print(f"შეიყვანე ზუსტად {n} რიცხვი.")
                    continue

                row = [float(value) for value in values]
                matrix.append(row)
                break

            except ValueError:
                print("არასწორი მონაცემია. სცადე თავიდან.")

    return matrix


def main():
    while True:
        print("\n===== მატრიცის შებრუნება =====")
        print("1. 2x2 მატრიცა")
        print("2. 3x3 მატრიცა")
        print("3. 4x4 მატრიცა")

        choice = input("\nაირჩიე განზომილება (1/2/3): ").strip()

        dimensions = {
            "1": 2,
            "2": 3,
            "3": 4
        }

        if choice not in dimensions:
            print("არასწორი არჩევანია. სცადე თავიდან.")
            continue

        n = dimensions[choice]
        matrix = get_matrix(n)

        print("\nშეყვანილი მატრიცა:")
        print_matrix(matrix)

        det = determinant(matrix)

        print(f"\nდეტერმინანტი: {det:.4f}")

        if abs(det) < 1e-10:
            print("\nამ მატრიცას შებრუნებული მატრიცა არ აქვს.")
            print("დეტერმინანტი ნულის ტოლია ან ძალიან ახლოსაა ნულთან.")

        else:
            result = inverse_matrix(matrix)

            print("\nშებრუნებული მატრიცა (A^-1):")
            print_matrix(result)

        again = input(
            "\nგსურს სხვა მატრიცის გამოთვლა? (კი/არა): "
        ).strip().lower()

        if again not in ("კი", "ki", "yes", "y"):
            print("\nპროგრამა დასრულდა. წარმატებები!")
            break


if __name__ == "__main__":
    main()

