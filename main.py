import random

def open_file():
    with open('cards_positions.txt', encoding='UTF-8') as fl:
        data = fl.readlines()
        return data

def choice():
    choosen_cards = random.sample(open_file(), 3)
    return choosen_cards

def card_position():
    position = ["прямая", "перевернутая"]
    return random.choices(position, k=3)

def build_deck():
    cards = choice()
    positions = card_position()
    deck = list(zip(cards, positions))
    return deck

if __name__ == "__main__":
    my_deck = build_deck() 
    print("Ваши карты:\n")
    for i, (card, position) in enumerate(my_deck, 1):
        print(f"{i}. {position} - {card}\n")