import random


def main():
    print("Game started!")
    continueflag = True
    new_game = True
    input_choices: dict = {"R": "Rock", "P": "Paper", "S": "Scissors"}
    while continueflag:
        if not new_game:
            dec_input = input(
                "Do you want to continue to play?\nPress 'Y' to continue, 'N' to exit:"
            )
            dec_input = dec_input.capitalize()

            if dec_input == "N":
                break
            elif not dec_input == "Y":
                print("You have entered invalid input!")
                continue

        print("Make your move!")
        user_choice = input("Press 'R' for Rock, 'P' for Paper, 'S' for Scissors :")

        user_choice = user_choice.capitalize()

        if user_choice not in input_choices:
            print("You have entered invalid input!")
            continue

        new_game = False
        result: int
        computers_choice = random.choice(["R", "P", "S"])
        print(f"Computer's choice was: {computers_choice}")

        if user_choice == computers_choice:
            print("Oops! You made the same choice as computer! Choose again")
            new_game = "True"
            continue

        match user_choice:
            case "R":
                result = computers_choice == "S"
            case "P":
                result = computers_choice == "R"
            case "S":
                result = computers_choice == "P"

        if result == 1:
            print(
                f"You Won!! {input_choices[user_choice]} beats {input_choices[computers_choice]}!"
            )
        else:
            print(
                f"You lost!! {input_choices[computers_choice]} beats {input_choices[user_choice]}!"
            )


if __name__ == "__main__":
    main()
