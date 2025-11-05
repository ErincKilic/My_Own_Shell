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

        # exit built-in

        if cmd.startswith("exit"):
            parts = cmd.split()
            if len(parts)>1:
                try:
                    code = int(parts[1])
                except ValueError:
                    code = 0

        else:
            code = 0

        sys.exit(code)

        sys.stdout.write(f"{cmd}: command not found\n")



if __name__ == "__main__":
    main()
