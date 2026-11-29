import shutil
from datetime import date

today = date.today()
day = str(today.day)

source = "template.py"
dest = (day + ".py")

shutil.copy2(source, dest)

with open((day+".py"), "r") as file:
    lines = file.readlines()

file.close()

for i, line in enumerate(lines):
    if "00" in line:
        line = line.replace("00", day)
        lines[i] = line

with open(day + ".py", "w") as file:
    file.writelines(lines)

file.close()