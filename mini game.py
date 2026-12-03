import random

secret = random.randint(1, 5)
attempts = 3
game_over = False

def guess():

    global attempts
    global game_over

    if game_over:
        return

    try:

        num = int(entry.get())

        if num < 1 or num > 5:
            label.config(
                text="Enter 1-5"
            )
            return

        attempts -= 1

        if num == secret:

            label.config(
                text="Correct!"
            )

            game_over = True

        elif attempts == 0:

            label.config(
                text=f"You lost. Number was {secret}"
            )

            game_over = True

        elif num > secret:

            label.config(
                text="Too high"
            )

        else:

            label.config(
                text="Too low"
            )

    except:

        label.config(
            text="Numbers only"
        )