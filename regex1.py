import re

txt = 'Im a student of Wipro, I am learning Python.\n kindly help me with regex.'

pattern = r'^\s*(\w+)(.*?)(\w+)\s*$'

single = re.compile(pattern)  # DOTALL allows . to match \n
multine = re.compile(pattern, re.MULTILINE)

print('single line:', single.findall(txt))
print('multi line:', multine.findall(txt))
