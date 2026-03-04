# single deck blackjack strategy
# dealer stands on soft 17

DECISION = {
    'H': "Hit",
    'S': "Stand",
    'Dh': "Double Down, Hit If Not Allowed",
    'Ds': "Double Down, Stand If Not Allowed",
    'P': "Split",
    'Ph': "Split if double after split is allowed, otherwise hit",
    'Pd': "Split if double after split is allowed, otherwise double",
    'Rh': "Surrender, Hit If Not Allowed",
    'Rs': "Surrender, Stand If Not Allowed"
}

CARD_VALUES = {
    '2': 2, '3': 3, '4': 4, '5': 5, '6': 6,
    '7': 7, '8': 8, '9': 9, '10': 10,
    'J': 10, 'Q': 10, 'K': 10, 'A': 11
}

def parse(card):
    card = str(card).upper().strip()
    if card in CARD_VALUES:
        return CARD_VALUES[card]
    raise ValueError(f"Invalid card: {card}")

def hard_totals(x, y, dealer):
    x = parse(x)
    y = parse(y)
    dealer = parse(dealer)
    total = x + y

    if total in [5, 6, 7]:
        return DECISION['H']
    elif total == 8:
        if dealer in range(5, 7):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total == 9:
        if dealer in range(2, 7):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total == 10:
        if dealer in range(2, 10):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total == 11:
        return DECISION['Dh']
    elif total == 12:
        if dealer in range(4, 7):
            return DECISION['S']
        else:
            return DECISION['H']
    elif total in range(13, 17):
        if total == 16 and dealer >= 10:
            return DECISION['Rh']
        elif dealer in range(2, 7):
            return DECISION['S']
        else:
            return DECISION['H']
    elif total >= 17:
        return DECISION['S']

def soft_totals(x, y, dealer):
    x = parse(x)
    y = parse(y)
    dealer = parse(dealer)
    total = x + y

    if 11 not in [x, y]:
        return "invalid soft total"

    if total in [13, 14]:
        if dealer in range(5, 7):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total in [15, 16]:
        if dealer in range(4, 7):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total == 17:
        if dealer in range(3, 7):
            return DECISION['Dh']
        else:
            return DECISION['H']
    elif total == 18:
        if dealer in range(3, 7):
            return DECISION['Ds']
        elif dealer in [2, 7, 8]:
            return DECISION['S']
        else:
            return DECISION['H']
    elif total == 19:
        if dealer == 6:
            return DECISION['Ds']
        else:
            return DECISION['S']
    elif total >= 20:
        return DECISION['S']

def splits(x, y, dealer):
    x = parse(x)
    y = parse(y)
    dealer = parse(dealer)

    if x == 8 and y == 8 or x == 11 and y == 11:
        return DECISION['P']
    elif x == 10:
        return DECISION['S']
    elif x == 2 and y == 2:
        if dealer == 2:
            return DECISION['Ph']
        elif dealer in range(3, 8):
            return DECISION['P']
        else:
            return DECISION['H']
    elif x == 3 and y == 3:
        if dealer in [2, 3, 8]:
            return DECISION['Ph']
        elif dealer in range(4, 8):
            return DECISION['P']
        else:
            return DECISION['H']
    elif x == 4 and y == 4:
        if dealer == 4:
            return DECISION['Ph']
        elif dealer in [5, 6]:
            return DECISION['Pd']
        else:
            return DECISION['H']
    elif x == 5 and y == 5:
        return hard_totals(x, y, dealer)
    elif x == 6 and y == 6:
        if dealer in range(2, 7):
            return DECISION['P']
        elif dealer == 7:
            return DECISION['Ph']
        else:
            return DECISION['H']
    elif x == 7 and y == 7:
        if dealer in range(2, 8):
            return DECISION['P']
        elif dealer == 8:
            return DECISION['Ph']
        elif dealer == 10:
            return DECISION['Rs']
        else:
            return DECISION['H']
    elif x == 9 and y == 9:
        if dealer in [2, 3, 4, 5, 6, 8, 9]:
            return DECISION['P']
        else:
            return DECISION['S']

def get_decision(card1, card2, dealer):
    if card1 == card2:
        return splits(card1, card2, dealer)
    elif card1 == 'A' or card2 == 'A':
        return soft_totals(card1, card2, dealer)
    else:
        return hard_totals(card1, card2, dealer)

if __name__ == "__main__":
    d = input("Dealer card: ")
    c1 = input("Player card 1: ")
    c2 = input("Player card 2: ")
    print(get_decision(c1, c2, d))

