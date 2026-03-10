from voice import listen
from skeleton import generate_skeleton
from typer import type_code

while True:

    command = listen()

    if command == "":
        continue

    print("You said:", command)

    code = generate_skeleton(command)

    print("\nGenerated Code:\n", code)

    type_code(code)

    print("You said:", command)