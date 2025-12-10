def shell():
  while True:
    print("LANTERN SHELL")
    print("=" * 25)
    command = input("> ")

    if command.lower() == "shell version":
      print("1.0.0")
    else:
      exec(command)
