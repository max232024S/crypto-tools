def count_letters(string):
    occurences = {}
    for i in range(len(string) - 1):
        occurences[string[i]] = occurences.get(string[i], 0) + 1
    
    return sorted(occurences.items(), key = lambda x: x[1], reverse=True)[:7]


def count_bi(string):
    occurences = {}
    string = [string[i : i + 2] for i in range(len(string) - 1)]
    for i in range(len(string)):
        occurences[string[i]] = occurences.get(string[i], 0) + 1
    return sorted(occurences.items(), key = lambda x: x[1], reverse=True)[:7]

def count_tri(string):
    occurences = {}
    string = [string[i : i + 3] for i in range(len(string) - 2)]
    for word in string:
        occurences[word] = occurences.get(word, 0) + 1
    return sorted(occurences.items(), key = lambda x : x[1], reverse=True)[:7]




# TESTS 
teststr = """HTGHSTVOSSEGDTKQNZITGFTEGFLZQFZZIKGXUIQSSZITNTQKLKQNIQLWTTF
WQLTWQSSQDTKOEQIQLKGSSTRWNSOATQFQKDNGYLZTQDKGSSTKLOZLWTTFTK
QLTRSOATQWSQEAWGQKRKTWXOSZQFRTKQLTRQUQOFWXZWQLTWQSSIQLDQKAT
RZITZODTZIOLYOTSRZIOLUQDTOZLQHQKZGYGXKHQLZKQNOZKTDOFRLXLGYQ
SSZIQZGFETVQLUGGRQFROZEGXSRWTQUQOF"""
# print(str(count_letters(teststr)[:5]) + "\n\n")

 
# print(str(count_bi(teststr)[:5]) + '\n\n')

# print(count_tri(teststr)[:5])

#print(count_tri(teststr))

#EXECUTION:
print('\n\n\n',str(count_letters(teststr)), '\n\n\n')
print(str(count_bi(teststr)), '\n\n\n')
print(str(count_tri(teststr)))
