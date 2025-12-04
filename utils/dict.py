def get_val(collection, key, default='git'):
    if key not in collection:
        return []
    elif key in collection:
        return collection[key]