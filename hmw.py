# 1
# def uniqe_found(arr):
#     check = []
#     counter = []  
#     for i in arr:
#         if i not in check:
#             count = arr.count(i)
#             if count in counter:
#                 return False
#             check.append(i)
#             counter.append(count)
    
#     return True

# arr = [int(x) for x in input("Sonlar kiriting: ").split()]
# print(uniqe_found(arr))

# -------------------------------------------
# 2
# def r_count_numbers(word):
#     st = set()
#     n = ""
#     for i in word:
#         if i.isdigit():
#             n += i
#         else:
#             if n:
#                 st.add(int(n))
#                 n = ""  
#     if n:
#         st.add(int(n))

#     return len(st)

# word = "a1b01c001"
# print(r_count_numbers(word))

# ----------------------------------------
# 3
# def count_smaller(nums):
#     result = []
#     for i in nums:
#         count = 0
#         for x in nums:
#             if x < i:
#                 count += 1
#         result.append(count)
#     return result

# nums = [8,1,2,2,3]
# print(count_smaller(nums))