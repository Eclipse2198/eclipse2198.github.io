import os
import sys
import readchar

# clear the screen between moves, so the next time we print the map it will appear in the same place.
def clear_screen(): 
    os.system("cls")

#turns off the blinking cursor to make your game map look cleaner
def turn_off_cursor():
    sys.stdout.write("\033[?25l")
    sys.stdout.flush()

#if you ever want to turn it back on...
def turn_on_cursor():
    sys.stdout.write("\033[?25h")
    sys.stdout.flush()


def main():
    clear_screen()
    turn_off_cursor()

    game_map = [
        [".", ".", ".", ".", "^", "^", "^", "^"],
        ["~", "~", ".", ".", ".", ".", "^", "^"],
        ["~", "~", "~", ".", ".", ".", ".", "x"],
        ["~", "~", "~", ".", ".", ".", ".", "^"],
        ["~", "~", "~", ".", ".", ".", ".", "^"]
    ]

    for row in game_map:
        for tile in row:
            print(tile, end=" ")
        print()

    player_x = 0
    player_y = 0
    walkable_tiles = [".", "x"]
    win = ["x"]

    while True:
        clear_screen()

        for row_index, row in enumerate(game_map):
            for col_index, tile in enumerate(row):
                if row_index == player_y and col_index == player_x:
                    print("o", end=" ")
                else:
                    print(tile, end=" ")

            print()

        user_input = readchar.readchar()
        if user_input == "s":
            player_y += 1
        elif user_input == "w":
            player_y -= 1
        elif user_input == "a":
            player_x -= 1
        elif user_input == "d":
            player_x += 1
        elif user_input == "q":
            break

        if player_x < 0:
            player_x += 1
        elif player_x > 7:
            player_x -= 1
        elif player_y < 0:
            player_y += 1
        elif player_y > 4:
            player_y -= 1

        if game_map[player_y][player_x] not in walkable_tiles:
            if user_input == "s":
                player_y -= 1
            elif user_input == "w":
                player_y += 1
            elif user_input == "a":
                player_x += 1
            elif user_input == "d":
                player_x -= 1

        #added a win condition
        if game_map[player_y][player_x] in win:
            clear_screen()
            print("You win!")
            input("Press Enter to Close...")
            break


        

main()