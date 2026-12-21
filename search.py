
user_searches = {}


def save_search(user_id: int, product: str):
    user_searches[user_id] = product.strip()


def get_search(user_id: int):
    return user_searches.get(user_id)


def clear_search(user_id: int):
    user_searches.pop(user_id, None)


MIN_PROFIT_PERCENT = 20
