from src.two_pointer import (
    two_sum_sorted, remove_duplicates, is_palindrome,
    container_with_most_water, three_sum
)


def main():
    print("two sum (sorted array):")
    nums = [2, 7, 11, 15]
    print(f"  indices for target 9: {two_sum_sorted(nums, 9)}")

    print("\nremove duplicates in-place:")
    arr = [1, 1, 2, 3, 3, 4]
    count = remove_duplicates(arr)
    print(f"  unique count: {count}, array: {arr[:count]}")

    print("\npalindrome check:")
    for word in ["racecar", "hello", "madam"]:
        print(f"  {word}: {is_palindrome(word)}")

    print("\ncontainer with most water:")
    heights = [1, 8, 6, 2, 5, 4, 8, 3, 7]
    print(f"  max water: {container_with_most_water(heights)}")

    print("\nthree sum:")
    print(f"  {three_sum([-1, 0, 1, 2, -1, -4])}")


if __name__ == "__main__":
    main()
