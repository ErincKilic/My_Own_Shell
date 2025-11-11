[![progress-banner](https://backend.codecrafters.io/progress/shell/e3632883-6ed2-4deb-bdea-cf2b135ebf71)](https://app.codecrafters.io/users/ErincKilic?r=2qF)

# My Custom Python Shell

A lightweight shell built in Python with support for built-ins, I/O redirection (`>`, `>>`, `2>`), and tab completion.

This project was built as part of the [CodeCrafters "Build Your Own Shell"](https://app.codecrafters.io/courses/shell/overview) challenge.

## Features

This shell implements core POSIX-like functionality, including:

* **REPL (Read-Eval-Print Loop):** An interactive prompt.
* **Built-in Commands:**
    * `echo`
    * `exit`
    * `type`
    * `pwd`
    * `cd` (with support for `~`)
    * `history` (with support for `history <n>`)
* **External Command Execution:** Finds and executes programs from the user's `$PATH`.
* **I/O Redirection:**
    * `>` / `1>` (stdout)
    * `>>` / `1>>` (stdout append)
    * `2>` (stderr)
    * `2>>` (stderr append)
* **Tab Completion:** Interactive auto-completion for built-in commands and external executables.

## How to Run

1. Clone project documents
2. Run the program:

   '''sh
   python3 app/main.py
   '''
