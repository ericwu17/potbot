import time
from led import setLED

# Timing constants (in seconds)
DOT_DURATION = 0.3                 # Duration of a dot (300ms is beginner-friendly, according to Claude.)
DASH_DURATION = DOT_DURATION * 3
SYMBOL_GAP = DOT_DURATION          # Gap between dots/dashes in same letter
LETTER_GAP = DOT_DURATION * 3      # Gap between letters
WORD_GAP = DOT_DURATION * 7        # Gap between words

MORSE_CODE = {
    'A': '.-',    'B': '-...',  'C': '-.-.',  'D': '-..',   'E': '.',
    'F': '..-.',  'G': '--.',   'H': '....',  'I': '..',    'J': '.---',
    'K': '-.-',   'L': '.-..',  'M': '--',    'N': '-.',    'O': '---',
    'P': '.--.',  'Q': '--.-',  'R': '.-.',   'S': '...',   'T': '-',
    'U': '..-',   'V': '...-',  'W': '.--',   'X': '-..-',  'Y': '-.--',
    'Z': '--..',
    '0': '-----', '1': '.----', '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...', '8': '---..', '9': '----.',
    ' ': ' '  # Space represents a word gap
}


def flash_dot():
    """Flash LED for a dot duration."""
    setLED(1)
    time.sleep(DOT_DURATION)
    setLED(0)


def flash_dash():
    """Flash LED for a dash duration."""
    setLED(1)
    time.sleep(DASH_DURATION)
    setLED(0)


def send_morse_letter(letter):
    """Send a single letter in Morse code."""
    letter = letter.upper()
    
    if letter not in MORSE_CODE:
        return  # Skip unknown characters
    
    morse = MORSE_CODE[letter]
    
    if morse == ' ':
        # Word gap (we already have letter gap, so add remaining time)
        time.sleep(WORD_GAP - LETTER_GAP)
        return
    
    # Send each symbol in the letter
    for i, symbol in enumerate(morse):
        if symbol == '.':
            flash_dot()
        elif symbol == '-':
            flash_dash()
        
        # Add gap between symbols (except after last symbol)
        if i < len(morse) - 1:
            time.sleep(SYMBOL_GAP)


def send_morse_message(message):
    """Send an entire message in Morse code."""
    print(f"Sending message: {message}")
    print("=" * 50)
    
    for i, char in enumerate(message):
        if char.upper() in MORSE_CODE:
            morse = MORSE_CODE[char.upper()]
            print(f"{char} -> {morse}")
            send_morse_letter(char)
            
            # Add gap between letters (except after spaces and last character)
            if i < len(message) - 1 and char != ' ' and message[i + 1] != ' ':
                time.sleep(LETTER_GAP)
    
    print("=" * 50)
    print("Message complete!")


if __name__ == "__main__":
    message = "hello eric"
    
    try:
        send_morse_message(message)
    except KeyboardInterrupt:
        print("\nTransmission interrupted")
        setLED(0)  # Ensure LED is off if interrupted
    finally:
        setLED(0)  # Clean up - turn off LED