def is_valid(number):
    number = str(number).strip()
    return len(number) == 10 and number.isdigit()


def collect_reports():
    """Ask for numbers until 'done'. Return a dict of number -> report count."""
    counts = {}
    while True:
        number = input("Please enter a number: ").strip()
        if number.lower() == "done":
            break
        elif not is_valid(number):
            print("Please enter a valid number")
        else:
            counts[number] = counts.get(number, 0) + 1
    return counts

def find_spam(counts, threshold=3):
    """Return a list of numbers reported at least `threshold` times."""
    spam_counts = []
    for key,value in counts.items():
        if value >=threshold:
            spam_counts.append(key)
    return spam_counts


def print_report(counts, spam):
    """Print every number with its count, highest first, then the spam list."""
    ...

def main():
    counts = collect_reports()
    spam = find_spam(counts)
    print_report(counts, spam)

if __name__ == "__main__":
    #main()

    # quick tests: these should print nothing if everything is correct
    assert is_valid("9876543210")
    assert not is_valid("98765")
    assert find_spam({"9876543210": 3, "9123456780": 1}) == ["9876543210"]

    print(collect_reports())