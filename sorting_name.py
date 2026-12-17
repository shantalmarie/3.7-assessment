# Assessment 3.7: Sorting Algorithms
# Student Name: Shantal Marie Regidor


def extract_unique_letters(full_name: str) -> list[str]:
    seen = set()
    unsorted_letters = []
    for ch in full_name.upper():
        # Exclude spaces and any non-letter symbols; discard duplicates
        if ch.isalpha() and ch not in seen:
            seen.add(ch)
            unsorted_letters.append(ch)
    return unsorted_letters


def bubble_sort(arr: list[str]) -> list[str]:
    sorted_arr = arr.copy()
    n = len(sorted_arr)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):
            if sorted_arr[j] > sorted_arr[j + 1]:
                sorted_arr[j], sorted_arr[j + 1] = (
                    sorted_arr[j + 1],
                    sorted_arr[j],
                )
                swapped = True
        if not swapped:
            break
    return sorted_arr


if __name__ == "__main__":
    full_name = "Shantal Marie Regidor"
    unsorted_array = extract_unique_letters(full_name)
    sorted_array = bubble_sort(unsorted_array)

    print("Unsorted Array:", unsorted_array)
    print("Sorted Array  :", sorted_array)