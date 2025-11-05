import sys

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
                    if target in BUILTINS:
                        sys.stdout.write(f"{target} is a shell builtin\n")
                    else:
                        sys.stdout.write(f"{target} not found\n")

            continue

        sys.stdout.write(f"{cmd}: command not found\n")

if __name__ == "__main__":
    main()
