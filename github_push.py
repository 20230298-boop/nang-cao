import os

def push_to_github():
    os.system("git add .")
    os.system('git commit -m "Auto add exercises"')
    os.system("git push")