def sort_dict_list(data, key):
    """
    Sorts a list of dictionaries using a specific key.

    Args:
        data (list): List of dictionaries
        key (str): Key to sort by

    Returns:
        list: Sorted list
    """
    return sorted(data, key=lambda x: x[key])
