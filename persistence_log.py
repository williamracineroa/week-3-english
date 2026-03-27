import os

FILE_NAME = "database.txt"

# Step 2: Create (Append data)
def add_obstacle():
    obstacle = input("Enter your daily obstacle: ")

    with open(FILE_NAME, "a") as file:
        file.write(obstacle + "\n")

    print("Obstacle saved successfully.\n")


# Step 3: Fetch (Read data)
def fetch_obstacles():
    if not os.path.exists(FILE_NAME):
        print("Error: File does not exist.\n")
        return

    print("\n--- Saved Obstacles ---")
    with open(FILE_NAME, "r") as file:
        lines = file.readlines()

        if not lines:
            print("No obstacles found.\n")
        else:
            for line in lines:
                print("- " + line.strip())
    print()


# Step 4: Prevent overwrite warning
def overwrite_warning():
    choice = input("Are you sure you want to overwrite the file? (yes/no): ")

    if choice.lower() == "yes":
        with open(FILE_NAME, "w") as file:
            file.write("")  # Clears file
        print("File overwritten.\n")
    else:
        print("Operation canceled.\n")


# Menu
def main():
    while True:
        print("1. Add obstacle")
        print("2. Fetch obstacles")
        print("3. Overwrite file")
        print("4. Exit")

        option = input("Choose an option: ")

        if option == "1":
            add_obstacle()
        elif option == "2":
            fetch_obstacles()
        elif option == "3":
            overwrite_warning()
        elif option == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid option.\n")


if __name__ == "__main__":
    main()


"""
Step 5: English Practice

Protocol Selection:
1. I would use Slack because the issue needs a quick response from the team.
2. I would use email if the problem requires a detailed explanation and documentation.
3. I would use Jira to formally report and track the bug in the system.

Vocabulary Integration:
This script demonstrates persistence by saving user input into a file. 
It uses a fetch function to retrieve stored data and display it. 
The overwrite function includes a warning to prevent accidental data loss. 
If there is an issue, I would reach out to the team using the appropriate communication channel.
"""