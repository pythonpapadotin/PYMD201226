list_of_names = ['einslinc', 'pradeep', 'kmbhagwat', 'gaurav',
                 'raja rao', 'deep', 'praveen', 'mmishra',
                 'gautam', 'vithya', 'akg', 'satyendra']

search = 'praveen'
found = False

for name in list_of_names:
    print('Searching name....', name)
    if name == search:
        found = True
        print('Found the match!', name)
        break

print('We are here now!', found)

count = 5

while count > 0:
    print(count)
    if count == 3:
        break
    count = count - 1

print('I am here!', count)
