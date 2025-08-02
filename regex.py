import re
pattern = r'^YAMAHA$'
string = 'YAMAHA'

if re.match(pattern, string):
    print("Match found")

string='the best bike is YAMAHA'
if re.search('YAMAHA', string):
    print("Search found")
else:
    print("No search found")