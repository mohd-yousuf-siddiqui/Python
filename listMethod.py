list1 = [4,3,5,1,2]
list2 = ['banana','apples','mangoes','oranges','mangoes']
list3 = list2.copy()


list1.sort()
print(list1)


list1.extend(list2)
print(list1)


list2.append('grapes')
print(list2)

print(len(list1))
print(len(list2))


list2.insert(2,'kiwi')
print(list2)


print(list2.index('oranges'))


print(list2.count('mangoes'))


list2.remove('mangoes')
print(list2)


print(list3)


list2.remove('apples')
list2.pop(2)
print(list2)


del list2[0]
print(list2)


list2.clear()
print(list2)


