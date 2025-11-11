import sys
import os
import subprocess
import readline

BUILTINS = {"echo","exit","type","pwd","cd","history"}

def completer(text, state):

    matches = {cmd for cmd in BUILTINS if cmd.startswith(text)}

    path_string = os.environ.get("PATH", "")

    for dir in path_string.split(os.pathsep):
        if not dir:
            continue

        try:
            for filename in os.listdir(dir):
                if filename.startswith(text):
                    fp = os.path.join(dir, filename)

                    if os.path.isfile(fp) and os.access(fp, os.X_OK):
                        matches.add(filename)

        except (FileNotFoundError, NotADirectoryError, PermissionError):
            continue

    options = list(matches)

    if state < len(options):
        return options[state]+ " "
    else:
        return None
            



def tokenize(s:str) -> list[str]: # revised tokenizer
    tokens, cur = [], []
    in_quote = None
    i = 0
    while i < len(s):
        ch = s[i]
        if in_quote:
            if ch == in_quote:
                in_quote = None
            else:
                cur.append(ch)

        else:
            if ch =="'" or ch == '"':
                in_quote = ch
        
            elif ch.isspace():
                if cur:
                    tokens.append("".join(cur))
                    cur = []
            else:
                cur.append(ch)

        i+=1
    if cur:
        tokens.append("".join(cur))
    return tokens

def write_errors(s:str, errfile: str | None, mode: str):
    # write a string to stderr or a specified file

    if errfile is None:
        sys.stderr.write(s)

    else:
        with open(errfile, mode, encoding="utf-8") as f:
            f.write(s)


def find_in_path(name:str)-> str | None:
    # Return full path to executable if found in PATH, else None
    for dir in os.environ.get("PATH","").split(os.pathsep):
        if not dir:
            continue
        full = os.path.join(dir, name)
        if os.path.isfile(full) and os.access(full, os.X_OK):
            return full
        
    return None

def write_output(s:str, outfile: str | None, mode: str):
    if outfile is None:
        sys.stdout.write(s)
    else:
        with open(outfile, mode, encoding="utf-8") as f:
            f.write(s)


def main():
    
    readline.set_completer(completer)
    readline.parse_and_bind("tab: complete")

    while True:

        # old read
        # sys.stdout.write("$ ")
        # sys.stdout.flush()

        # line = sys.stdin.readline()
        # if line == "":
        #     break

        try:
            line = input("$ ")
        except EOFError:
            break

        cmd = line.strip()

        if not cmd:
            continue

        parts = tokenize(cmd)
        
        # "1>>" or "1>" operator
        outfile = None
        stdout_mode = "w"
        op_to_find = None

        if "1>>" in parts:
            op_to_find = "1>>"
            stdout_mode = "a"
        elif ">>" in parts:
            op_to_find = ">>"
            stdout_mode = "a"
        elif "1>" in parts:
            op_to_find = "1>"
            stdout_mode = "w"
        elif ">" in parts:
            op_to_find = ">"
            stdout_mode = "w"


        if op_to_find:
            op_idx = parts.index(op_to_find)
            if op_idx + 1 >= len(parts):
                sys.stderr.write(f"syntax error: no file after  {op_to_find}\n")
                continue
            outfile = parts[op_idx + 1]
            parts = parts[:op_idx] + parts[op_idx+2:]
            if not parts:
                continue

        errfile = None
        stderr_mode = "w"
        op_to_find_err = None


        # 2> or 2>> operator
        if "2>>" in parts:
            op_to_find_err = "2>>"
            stderr_mode = "a"
        elif "2>" in parts:
            op_to_find_err = "2>"
            stderr_mode = "w"

        if op_to_find_err:
            op_idx = parts.index(op_to_find_err)
            if op_idx + 1 >= len(parts):
                sys.stderr.write(f"syntax error: no file after {op_to_find_err}\n")
                continue
            errfile = parts[op_idx + 1]
            parts = parts[:op_idx] + parts[op_idx+2:]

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
            write_output(" ".join(args) + "\n", outfile, stdout_mode)

            if errfile:
                with open(errfile, stderr_mode, encoding="utf-8") as f:
                    pass

            continue

        # type implementation

        elif name == "type":
            if not args:
                continue
            
            for target in args:
                if target in BUILTINS:
                    write_output(f"{target} is a shell builtin\n", outfile, stdout_mode)
                    continue
                full = find_in_path(target)

                if full:
                    write_output(f"{target} is {full}\n", outfile, stdout_mode)
                else:
                    write_errors(f"{target}: not found\n", errfile, stderr_mode)

            continue

        
        elif name == "pwd": # implementation of pwd
            write_output(os.getcwd() + "\n", outfile, stdout_mode)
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
                        write_errors(f"cd: {home}: No such file or directory\n", errfile, stderr_mode)

                else:
                    write_errors("cd: HOME not set\n", errfile, stderr_mode)
                continue

            new_path = target if target.startswith("/") else os.path.join(os.getcwd(), target)

            try:
                os.chdir(new_path)
            except FileNotFoundError:
                write_errors(f"cd: {target}: No such file or directory\n", errfile, stderr_mode)
            continue


        elif name == "history": # history implementation

            length = readline.get_current_history_length()

            history_lines = []

            for i in range(1, length+1):
                command = readline.get_history_item(i)
                history_lines.append(f"  {i} {command}")

            output = "\n".join(history_lines)+"\n"
            write_output(output, outfile, stdout_mode)
            continue


        target = args[0]

        if target == "~": 
                home = os.environ.get("HOME")
                if home:
                    try:
                        os.chdir(home)
                    except FileNotFoundError:
                        write_errors(f"cd: {home}: No such file or directory\n", errfile, stderr_mode)

                else:
                    write_errors("cd: HOME not set\n", errfile, stderr_mode)
                continue

        new_path = target if target.startswith("/") else os.path.join(os.getcwd(), target)

        try:
            os.chdir(new_path)
        except FileNotFoundError:
            write_errors(f"cd: {target}: No such file or directory\n", errfile, stderr_mode)
            continue


        # for external programs

        path = find_in_path(name)
        if path is None:
            sys.stderr.write(f"{name}: command not found\n")
            continue
        
        stdout_dest = None
        stderr_dest = None

        try:
            if outfile:
                stdout_dest = open(outfile, stdout_mode, encoding="utf-8")
            if errfile:
                stderr_dest = open(errfile, stderr_mode, encoding="utf-8")
            subprocess.run([name] + args, executable=path, stdout=stdout_dest, stderr=stderr_dest)

        except Exception as e:
            sys.stderr.write(f"{name}: command not found\n")
        finally:
            if stdout_dest:
                stdout_dest.close()
            if stderr_dest:
                stderr_dest.close()

        continue

if __name__ == "__main__":
    main()
