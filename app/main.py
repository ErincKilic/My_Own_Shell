import sys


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

        # exit built-in
        if parts[0] == "exit":

            code = 0 

            if len(parts)>1 and parts[1].lstrip("+-").isdigit():
                code = int(parts[1])
            
            sys.exit(code)

        # echo implementation

        elif parts[0] == "echo":

            output = " ".join(parts[1:])
            sys.stdout.write(output+ "\n")
            continue


        sys.stdout.write(f"{cmd}: command not found\n")



if __name__ == "__main__":
    main()
