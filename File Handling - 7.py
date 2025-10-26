# Remove the lines starting with prefix
file1 = open('Codingal.txt', 'r')
file2 = open('Codingalup.txt', 'w')
#read line from text file
for line in file1.readlines():
    #read line
    if not (line.startswith('Coding')):
        print(line)
        file2.write(line)
file1.close()
file2.close()