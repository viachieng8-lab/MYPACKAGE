def top_n(items, n):
    """Return the top n items in an array, in descending order.

    Args:
        items (array): list or array-like object containing numerical values.
        n (int): number of top items to return.

    Returns:
        array: top n items, in descending order.

    Examples:
        >>> top_n([8, 3, 2, 7, 4], 3)
        [8, 7, 4]
    """
    # Work on a copy to avoid mutating the original list
    items = list(items)

    # Partial bubble sort — only enough passes to surface the top n items
    for i in range(n):
        for j in range(len(items) - 1 - i):
            if items[j] > items[j + 1]:
                items[j], items[j + 1] = items[j + 1], items[j]

    # Slice the last n items and return in descending order
    return items[-n:][::-1]


# --- Tests ---
print(top_n([8, 3, 2, 7, 4], 3))   # [8, 7, 4]
print(top_n([1, 5, 9, 2, 7], 2))   # [9, 7]
print(top_n([4, 4, 3, 2], 3))      # [4, 4, 3]

original = [8, 3, 2, 7, 4]
top_n(original, 3)
print(original)                     # [8, 3, 2, 7, 4] — unchanged

