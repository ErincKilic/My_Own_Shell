import sys
import os

BUILTINS = {"echo","exit","type"}

def main():
    # TODO: Uncomment the code below to pass the first stage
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
        name = parts[0]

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


                
        sys.stdout.write(f"{cmd}: command not found\n")

if __name__ == "__main__":
    main()
