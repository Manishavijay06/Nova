import os

home = os.path.expanduser("~")
desktop = os.path.join(home, "Downloads")

print(home)
print(desktop)
print(os.path.exists(desktop))