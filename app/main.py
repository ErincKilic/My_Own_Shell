import sys
import os
import subprocess

BUILTINS = {"echo","exit","type","pwd","cd"}

def find_in_path(name:str)-> str | None:
    # Return full path to executable if found in PATH, else None
    for dir in os.environ.get("PATH","").split(os.pathsep):
        if not dir:
            continue
        full = os.path.join(dir, name)
        if os.path.isfile(full) and os.access(full, os.X_OK):
            return full
        
    return None

def write_output(s:str, outfile: str | None):
    if outfile is None:
        sys.stdout.write(s)
    else:
        with open(outfile, "w", encoding="utf-8") as f:
            f.write(s)


def main():
    
    while True:
        #read
        sys.stdout.write("$ ")
        sys.stdout.flush()

        line = sys.stdin.readline()
        if line == "":
            break

        cmd = line.strip()

        if not cmd:
            continue

        parts = cmd.split()
        
        # 1> operator
        outfile = None
        if "1>" in parts or ">"  in parts:
            op_idx = parts.index("1>") if "1>" in parts else parts.index(">")
            if op_idx +1 >= len(parts):
                sys.stdout.write("syntax error: no file after >\n")
                continue
            outfile = parts[op_idx + 1]
            parts = parts[:op_idx]+parts[op_idx+2:]
            if not parts:
                continue

        name = parts[0]
        args = parts[1:]
        # exit built-in
        if name == "exit":

            code = 0 

            if len(parts)>1 and parts[1].lstrip("+-").isdigit():
                code = int(parts[1])
            sys.exit(code)

        # echo implementation

        elif name == "echo":

            output = " ".join(parts[1:])
            sys.stdout.write(output+ "\n")
            continue

        # type implementation

        elif name == "type":
            if len(parts)==1:
                sys.stdout.write("type: not found\n")
            
            else:
                for target in parts[1:]:
                    # case 1: builtin function
                    if target in BUILTINS:
                        sys.stdout.write(f"{target} is a shell builtin\n")
                        continue

                    # case 2: executable in PATH 
                    found = False
                    for directory in os.environ.get("PATH","").split(os.pathsep):
                        full_path = os.path.join(directory, target)
                        if os.path.exists(full_path) and os.access(full_path,os.X_OK):
                            sys.stdout.write(f"{target} is {full_path}\n")
                            found = True
                            break

                    # case 3: NOT found 
                    if not found:
                        sys.stdout.write(f"{target}: not found\n")
                continue

        
        elif name == "pwd": # implementation of pwd
            sys.stdout.write(os.getcwd()+"\n")
            continue

        elif name == "cd":  # implementation of cd
            if len(args) == 0:
                continue

            target = args[0]

            if target == "~":
                home = os.environ.get("HOME")
                if home:
                    try:
                        os.chdir(home)
                    except FileNotFoundError:
                        sys.stdout.write(f"cd: {home}: No such file or directory\n")

                else:
                    sys.stdout.write("cd: HOME not set\n")
                continue

            if target.startswith("/"): # absolute path handling
                new_path = target
            else:
                new_path = os.path.join(os.getcwd(),target)

            try:
                os.chdir(new_path)
            except FileNotFoundError:
                sys.stdout.write(f"cd: {target}: No such file or directory\n")
            continue


        # for external programs

        path = find_in_path(name)
        if path is None:
            sys.stdout.write(f"{name}: command not found\n")
            continue

        try:
            subprocess.run([name]+args, executable=path)
            continue
        except Exception:
            sys.stdout.write(f"{name}: command not found\n")
            continue

        



if __name__ == "__main__":
    main()
