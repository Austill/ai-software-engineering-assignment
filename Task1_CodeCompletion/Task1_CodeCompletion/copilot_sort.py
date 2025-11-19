def sort_dict_list(data, key):
    """
    AI-generated version (GitHub Copilot)
    More defensive: handles missing keys & exceptions.
    """

    try:
        return sorted(data, key=lambda item: item.get(key, None))
    except Exception as e:
        print(f"Error sorting list: {e}")
        return data
