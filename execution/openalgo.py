class OpenAlgoBroker:

    def __init__(self):
        pass

    def place_order(
            self,
            symbol,
            side,
            qty):

        print(
            f"{side} "
            f"{qty} "
            f"{symbol}"
        )

        return True