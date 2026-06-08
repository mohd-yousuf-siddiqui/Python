country_file = open("D:/FullStack/BACKEND/PYTHON/countries.txt","r")
# open('countries.txt','w')
# open('countries.txt','a')
# open('countries.txt','r+')

# print(country_file.readable())
for lines in country_file.readline():
    print(lines)
country_file.close()