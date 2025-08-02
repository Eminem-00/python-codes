import re
s="missed call from +91-9876543210; at 10:30 AM"
m=re.search("(\w+)(\d+)(\w+)", s)
print(m.group()) 
m=re.search("(.*)(\d+)(.*)", s)
print(m.group())   