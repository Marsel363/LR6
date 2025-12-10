from purchase_analyzer import (
    read_purchases,
    count_errors,
    write_report
)


def main():
    src = "purchases.txt"
    dst = "report.txt"

    purchases = read_purchases(src)
    errors = count_errors(src)

    write_report(purchases, errors, dst)

    print("Отчёт создан:", dst)

if __name__ == "__main__":
    main()
