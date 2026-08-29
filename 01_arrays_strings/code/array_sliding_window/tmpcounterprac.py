from collections import Counter

# p = Counter([1, 1, 2, 3, 2, 4, 2, 4])
# d = Counter({"apple": 1, "banana": 1, "jack fruit": 0})
# # print(p)
# # high = int(input())
# # p[high] += 1
# #
# # print(p, len(p))
# d.update(["apple", "banana", "apple", "jack fruit"])
# print(d)

# c = Counter([12])
#
# # print(c[50], len(c))
# #
# #
# dr = Counter([3, 4, 2, 42, 34, 23, 24, 2, 4, 3, 2, 4, 6, 8, 3])
# # print(dr[55], "fff", dr.keys())
#
# # print(dr, dr.most_common()[:2], dr.total(), len(dr))
# print(dr.values())

# s = "ABSGHGFVDF"
# c = Counter(dict.fromkeys(s, 0))
# c["H"] += 1
#
# print(c)
# print(c.keys())

k = "aabgbbbbbbbbbsaassss"
t = Counter(k)
print(k, t)
print(t["z"])
print("len", len(t))

print(Counter([1, 2, 3, 5, 5, 6]))
print("pass" if "s" == "s" else "fail")
