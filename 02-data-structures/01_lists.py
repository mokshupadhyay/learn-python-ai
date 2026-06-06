"""Lists — ordered, mutable collections. Run: python3 01_lists.py"""

nums = [10, 20, 30, 40, 50]
print("list:", nums)
print("first:", nums[0], "| last:", nums[-1])
print("slice [1:4]:", nums[1:4])

nums.append(60)
nums.insert(0, 5)
print("after append/insert:", nums)

removed = nums.pop()          # removes last
print("popped:", removed, "| list now:", nums)

print("length:", len(nums))
print("30 in list?", 30 in nums)
print("sorted copy:", sorted(nums, reverse=True))

# List of mixed types (allowed but use carefully)
mixed = [1, "two", 3.0, True]
print("mixed:", mixed)
