import re
txt = "The rain in Spain"
pattern= r
with_case = re.compile(pattern)
without_case = re.compile(pattern, re.IGNORECASE)

print(with_case.findall(txt))
print(without_case.findall(txt))