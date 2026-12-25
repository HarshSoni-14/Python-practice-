"""
Problem: Safe List Picker
Allow the user to pick items from a fixed list by index in a loop until they type 'q'.
Handle invalid text (ValueError) and out-of-range indices (IndexError) safely.
"""

games = ["fortnite", "gtav", "gta6", "subway surfers", "chess"]
print("Games:", games)

while True:
    enter = input("Enter index (0-4) or 'q' to quit: ").lower().strip()
    if enter == "q":
        print("Exiting...")
        break
    else:
        try:
            choice = int(enter)
            print(games[choice])
        except ValueError:
            print("Enter a valid number.")
        except IndexError:
            print("Enter a valid index (0-4).")
          
