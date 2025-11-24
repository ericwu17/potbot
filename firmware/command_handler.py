import config

def initialize_command_handler():
    if config.ENABLE_RECEIVING_COMMANDS:
        # nothing to do for now. Later, we will be setting some GPIO as an output.
        pass

def handle_command(command):
    if command == "WATER":
        # TODO: activate the pump.
        print("Handling command: WATER. Please pretend the pump is activated.")
    else:
        print(f"Warning: Unknown command received: {command}")
