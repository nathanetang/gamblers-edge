
from importlib import import_module

print("Player's Edge")

def prompt_card(prompt_text):
    card = input(prompt_text).strip().upper()
    valid_cards = {'2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A'}
    if card not in valid_cards:
        raise ValueError("Invalid card input.")
    return card

def main():
    print("Select game mode:")
    print("1. Single Deck - Dealer Hits on Soft 17")
    print("2. Single Deck - Dealer Stands on Soft 17")
    print("3. Multi Deck - Dealer Hits on Soft 17")
    print("4. Multi Deck - Dealer Stands on Soft 17")
    print("5. Double Deck - Dealer Hits on Soft 17")
    print("6. Double Deck - Dealer Stands on Soft 17")

    choice = input("Enter option number (1-6): ").strip()

    strategy_map = {
        '1': "single_deck_hit_17",
        '2': "single_deck_stand_17",
        '3': "multi_deck_hit_17",
        '4': "multi_deck_stand_17",
        '5': "double_deck_hit_17",
        '6': "double_deck_stand_17"
    }

    if choice not in strategy_map:
        print("Invalid option selected.")
        return

    strategy_module = import_module(strategy_map[choice])

    dealer = prompt_card("Enter dealer's card: ")
    c1 = prompt_card("Enter your first card: ")
    c2 = prompt_card("Enter your second card: ")

    try:
        decision = strategy_module.get_decision(c1, c2, dealer)
        print("Strategy Recommendation:", decision)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    main()
