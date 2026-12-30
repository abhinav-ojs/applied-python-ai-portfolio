from candidate.storage import load_candidates, save_candidates
from candidate.operations import add_candidate, search_candidate, get_qualified_candidates, export_candidates_to_csv


def display_candidates(candidates):
    if not candidates:
        print("\nNo candidates found.")
        return

    print("\n{:<6} {:<20} {:<24} {:<12} {:<8}".format(
        "ID", "NAME", "DOMAIN", "EXPERIENCE", "SCORE"
    ))
    print("-" * 76)
    for candidate in candidates:
        print("{:<6} {:<20} {:<24} {:<12} {:<8}".format(
            candidate["id"], candidate["name"][:20],
            candidate["domain"][:24], candidate["experience"], candidate["score"]
        ))


def read_non_empty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty.")


def read_integer(prompt, minimum=0, maximum=None):
    while True:
        try:
            number = int(input(prompt).strip())
        except ValueError:
            print("Please enter a whole number.")
            continue

        if number < minimum:
            print(f"Please enter a number of at least {minimum}.")
        elif maximum is not None and number > maximum:
            print(f"Please enter a number no greater than {maximum}.")
        else:
            return number


def register_candidate():
    candidates = load_candidates()
    print("\nEnter candidate details")
    name = read_non_empty("Candidate name: ")
    domain = read_non_empty("Domain of expertise: ")
    experience = read_integer("Years of experience: ")
    score = read_integer("Assessment score (0-100): ", maximum=100)

    candidate = add_candidate(candidates, name, domain, experience, score)
    save_candidates(candidates)
    print(f"Candidate registered successfully. ID: {candidate['id']}")


def show_menu():
    print("\nCANDIDATE MANAGEMENT SYSTEM")
    print("=" * 30)
    print("1. Register candidate")
    print("2. View all candidates")
    print("3. Search candidates by name")
    print("4. View qualified candidates (score >= 80)")
    print("5. Export qualified candidates to CSV")
    print("6. Exit")
    return input("Choose an option (1-6): ").strip()


def main():
    while True:
        try:
            choice = show_menu()
            if choice == "1":
                register_candidate()
            elif choice == "2":
                display_candidates(load_candidates())
            elif choice == "3":
                query = read_non_empty("Enter a name or part of a name: ")
                display_candidates(search_candidate(load_candidates(), query))
            elif choice == "4":
                display_candidates(get_qualified_candidates(load_candidates()))
            elif choice == "5":
                qualified = get_qualified_candidates(load_candidates())
                print("CSV saved to:", export_candidates_to_csv(qualified))
            elif choice == "6":
                print("Goodbye.")
                break
            else:
                print("Invalid choice. Select a number from 1 to 6.")
        except (OSError, ValueError) as error:
            print("Could not complete the operation:", error)
        except (KeyboardInterrupt, EOFError):
            print("\nApplication interrupted. Goodbye.")
            break


if __name__ == "__main__":
    main()
