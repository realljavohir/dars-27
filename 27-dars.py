# royxat = {"Olma", "Anor", "Uzum", "Xurmo"}
# royxat.add("Banan")   # setga element qoshish
# print(royxat)

# royxat = {"Olma", "Anor"}     # set
# royxat2 = ["Uzum", "Limon"]   # list
# royxat3 = {"Banan", "Xurmo"}  # set
# royxat.update(royxat2, royxat3)     # setga royxatlarni qoshadi
# print(royxat)

# royxat = {"Olma", "Anor", "Uzum", "Xurmo"}
# royxat.remove("Uzum")   # setda element ochiradi
# print(royxat)

# royxat = {"Olma", "Anor", "Uzum", "Xurmo"}
# royxat.discard("Uzum")    # remove bn oxshash (ochiradi)
# print(royxat)

# royxat = {"Olma", "Anor", "Uzum", "Xurmo"}
# natija = royxat.pop()     #xoxlgan elementni qirqib oldi
# print(natija)

# royxat = {"Olma", "Anor", "Uzum", "Xurmo"}
# royxat.clear()     # setni butkul tozalaydi
# print(royxat)

# royxat = {"Olma", "Anor"}
# royxat2 = {"Banan", "Xurmo"}     # setga setni qoshadi
# royxat = royxat.union(royxat2)
# print(royxat)

# royxat = {"Olma", "Anor", "Behi"}     # set
# royxat2 = {"Banan", "Xurmo", "Behi"}  # set      # ikkalasidan ham borni chiqaradi
# natija = royxat.intersection(royxat2)
# print(natija)

# royxat = {"Olma", "Anor", "Behi"}     # set
# royxat2 = {"Banan", "Xurmo", "Behi"}  # set      # solishtirib yoqini chiqaradi
# natija = royxat.difference(royxat2)
# print(natija)

# royhat_son = {1, 2, 3}
# royhat_son1 = {4, 5, 6}
# royxat = {"Olma", "Anor", "Behi"}
# royxat2 = {"Banan", "Xurmo", "Behi"}
# royhat_son = royhat_son.union(royhat_son1)
# royhat_son1.clear()
# royxat = royxat.union(royxat2)
# royxat2.clear()
# print(royhat_son)
# print(royhat_son1)
# print(royxat)
# print(royxat2)

# royhat = [
#     {"Olma", "Behi", "Uzum"},
#     {"Peps", "Fanta", "Sprite"},
#     {"Twix", "Bounty", "Sinickers"}
# ]
# royhat[0].remove("Uzum")
# royhat[0].add("Gilos")
# royhat[1].remove("Sprite")
# royhat[1].add("Cola")
# royhat[2].remove("Sinickers")
# royhat[2].add("Metro")
# print(royhat[0])
# print(royhat[1])
# print(royhat[2])

# royhat = [
#             {"Olma", "Behi", "Uzum"},
#             {"Peps", "Fanta", "Sprite"},
#             {"Twix", "Bounty", "Sinickers"},
#             {1}
#         ]
# royhat[3].add(royhat[0].pop())
# royhat[3].add(royhat[1].pop())
# royhat[3].add(royhat[2].pop())
# royhat[3].remove(1)
# print(royhat)