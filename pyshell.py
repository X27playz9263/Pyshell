import os
import time

version = "alpha v0.2"
editor = "nvim"
position = "/home/x27playz"
pyshlocation = "/home/x27playz/.local/share/pyshell/pyshell.py"

os.system("clear")

print(f"Pyshell {version}\nsee 'help' for instructions\n")
os.chdir(f"{position}")
while True:

    cmd = input("pysh> ")
    if cmd == "exit":
        break

    elif cmd == "reload":
        os.system(f"python {pyshloction}")
        break


    elif cmd == "help":
        print(f"Pyshell {version}")
        print("To exit this shell, run 'exit'")
        print("Commands:\ncd\n   changes directory\n\npwd\n   prints current directory\n\nls\n   lists all files in a directory\n\nreload\n   reloads the shell\n\nclear\n   clears the terminal view\n\nlinux\n   enters a fake sh environment\n")

    elif cmd == "pwd":
        print(os.getcwd())

    elif cmd.startswith("cd"):
        path = cmd[ 3:]
        try:
            os.chdir(path)
        except Exception as e:
            print("Error:", e)
    elif cmd == "ls":
        print(os.listdir())

    elif cmd == "clear":
        os.system("clear")

    elif cmd.startswith("edit "):
        path = cmd[ 5:].strip()
        try:
            os.system(f"{editor} {path}")
        except Exception as e:
            print("Error:", e)
    elif cmd.startswith("read "):
        path = cmd[ 5:].strip()
        try:
            os.system(f"cat {path}")
        except Exception as e:
            print("Error:", e)

    elif cmd == "linux":
        print("You are in Linux mode, running in a fake Sh environment\nrun 'exit' to leave this shell and back to the main Pyshell session")
        while True:
            cmd = input("pysh-sh> ")
            os.system(cmd)
            if cmd == "exit":
                break
            elif cmd.startswith("cd"):
                path = cmd[ 3:]
                try:
                    os.chdir(path)
                except Exception as e:
                    print("Error:", e)
    else:
        print(f"Unknown command '{cmd}', see 'help' for a list of available commands")
