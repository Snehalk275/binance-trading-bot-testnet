from binance.client import Client

API_KEY = "HBSqXYA7CR9pjx5Vuvs1yP2Wcz4k2m41uHCktt8lmRILtdBwuoXM7o0cndx01EQs "
API_SECRET = "Rz0SA407GfAUw5Ck2Kl2taJqQFSR1r7GnhYcYOaRzdqorPM6ydhYumoB9DZOCCO3"

BASE_URL = "https://testnet.binancefuture.com"

def get_client():
    client = Client(API_KEY, API_SECRET,testnet=True)
    client.FUTURES_URL = BASE_URL
    return client