import csv


def read_csv(file_path):
    try:
        with open(file_path, "r") as file:
            reader = csv.reader(file)
            data = [row for row in reader]
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")

    return data


def country_read_csv(file_path):
    try:
        with open(file_path, "r") as file:
            reader = csv.DictReader(file)
            data = [row for row in reader if row.get('code').startwith('A')]
    except FileNotFoundError:
        print(f"Error: The file {file_path} was not found.")

    return data

def main():
    file_path = "country.csv"
    data = country_read_csv(file_path)

    if data:
        print("Data from CSV file:")
        for row in data:
            print(row)


if __name__ == "__main__":
    main()