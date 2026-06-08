countries = ['United Kingdom',2,'Nigeria',True,'New Zealand']
print(countries[2])
print(countries)

print(countries[2][0])

print(countries[1:])

print(countries[2:4])

print(type(countries))
print(type(countries[0]))
print(type(countries[1]))
print(type(countries[3]))


countries[0] = 'Iran'
print(countries)


print(countries[-2])

print(len(countries))


newList = list(('United Kingdom',2,'Nigeria',True,'New Zealand'))
print(type(newList))