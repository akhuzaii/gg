from deck import Deck


class PokerHand:
    def __init__(self):
        """
        Create a new poker hand.

        First, I create a deck.
        Then, I shuffle the deck.
        Finally, I deal 5 cards and store them in the hand.
        """
        deck = Deck()
        deck.shuffle()

        self._cards = []

        for card_number in range(5):
            card = deck.deal()
            self._cards.append(card)

    @property
    def cards(self):
        """
        Return the cards as a tuple so the hand cannot be changed directly.
        """
        return tuple(self._cards)

    def __str__(self):
        """
        Return a readable version of the poker hand.
        """
        return f"Poker hand: {self.cards}"


if __name__ == "__main__":
    hand = PokerHand()
    print(hand)

    import random


    class PlayingCard:
        # These are class variables because they are shared by all cards.
        SUITS = ["♥", "♦", "♣", "♠"]
        RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]

        def __init__(self, suit, rank):
            """
            Create one playing card using a suit and a rank.
            Example: 7♦ or A♠
            """

            # Check that the suit and rank are valid before creating the card.
            if suit not in self.SUITS:
                raise ValueError(f"Suit must be one of these: {self.SUITS}")

            if rank not in self.RANKS:
                raise ValueError(f"Rank must be one of these: {self.RANKS}")

            self._suit = suit
            self._rank = rank

        @property
        def suit(self):
            """
            Return the suit of the card.
            I used a property so the value can be read but not changed directly.
            """
            return self._suit

        @property
        def rank(self):
            """
            Return the rank of the card.
            """
            return self._rank

        def __str__(self):
            """
            This decides how the card looks when I print it.
            """
            return f"{self.rank}{self.suit}"

        def __repr__(self):
            """
            This makes cards look clean when they are inside a list.
            """
            return self.__str__()


    class Deck:
        def __init__(self):
            """
            Create a full deck of 52 cards.
            The deck is made by combining every suit with every rank.
            """
            self._cards = []

            for suit in PlayingCard.SUITS:
                for rank in PlayingCard.RANKS:
                    self._cards.append(PlayingCard(suit, rank))

        @property
        def cards(self):
            """
            Return a copy of the deck.

            I return a copy so the original list of cards is protected.
            This stops someone from changing the deck directly from outside the class.
            """
            return self._cards[:]

        def __str__(self):
            """
            Return a readable version of the deck.
            """
            return str(self.cards)

        def shuffle(self):
            """
            Shuffle the cards randomly.
            """
            random.shuffle(self._cards)

        def deal(self):
            """
            Remove and return the first card from the deck.
            """
            return self._cards.pop(0)


    class PokerHand:
        def __init__(self):
            """
            Create a poker hand with 5 cards.

            Steps:
            1. Create a deck.
            2. Shuffle the deck.
            3. Deal 5 cards into the hand.
            """
            deck = Deck()
            deck.shuffle()

            self._cards = []

            for number in range(5):
                card = deck.deal()
                self._cards.append(card)

        @property
        def cards(self):
            """
            Return the poker hand as a tuple.
            I used a tuple because I do not want the hand to be changed directly.
            """
            return tuple(self._cards)

        def __str__(self):
            """
            Return a readable poker hand.
            """
            return f"Poker hand: {self.cards}"


    if __name__ == "__main__":
        # Testing one card
        card = PlayingCard("♦", "7")
        print("One card:", card)

        # Creating a full deck
        deck = Deck()
        print("New deck:")
        print(deck)

        # Testing if the deck copy protects the original deck
        copied_cards = deck.cards
        copied_cards.append(PlayingCard("♠", "A"))

        print("Deck after trying to change the copy:")
        print(deck)

        # Shuffling the deck
        deck.shuffle()
        print("Shuffled deck:")
        print(deck)

        # Dealing one card
        dealt_card = deck.deal()
        print("Dealt card:", dealt_card)

        print("Deck after dealing one card:")
        print(deck)

        # Creating a poker hand
        hand = PokerHand()
        print(hand)
