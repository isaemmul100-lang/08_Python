VAT_RATE = 0.1

def with_vat(price):
    return int(price * (1 + VAT_RATE))
