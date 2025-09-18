# list = [1, 2, 3, 4]
# it = iter(list)
# for x in it:
#     print(x, end="\n")

# import sys
#
# while True:
#     try:
#         print(next(it))
#         print("Next:")
#     except StopIteration:
#         print("Exit for StopIteration")
#         sys.exit()
# =========================================================================
# from Day4.iterSelfDef import IterSelfDef
#
# iteSelfDefClass = IterSelfDef()
# it = iter(iteSelfDefClass)
#
# for x in it:
#     try:
#         print(x)
#     except StopIteration:
#         print("Exit for StopIteration")
# =========================================================================
# from Day4.genFunc import countdown
#
# generator = countdown(6)
# for x in generator:
#     try:
#         print(x)
#     except StopIteration:
#         print("Exit for StopIteration")
# =========================================================================

from Day4.genFunc import countdown
# import Day4.genFunc
# import Day4.decorator

generator = countdown(6)
for x in generator:
    print(x)

