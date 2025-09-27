import sys
import click
import string
import secrets
import pyperclip


def copy_to_clipboard() -> None:
    """ Copy to clipboard
    """

    is_copy_password = click.confirm(
        'Copy password?',
        default=True
    )

    if is_copy_password:
        try:
            pyperclip.copy(password)
            click.echo('✅ Password copied to clipboard!')
        except pyperclip.PyperclipException:
            click.echo('❌ Clipboard not available\n')
            click.echo(
                'Pyperclip could not find a copy/paste mechanism for your system.\n' \
                'For more information,\n' \
                'please visit https://pyperclip.readthedocs.io/en/latest/index.html#not-implemented-error On Linux,\n' \
                'you can run `sudo apt-get install xclip`, `sudo apt-get install xselect` (on X11) or\n' \
                '`sudo apt-get install wl-clipboard` (on Wayland) to install a copy/paste mechanism.\n')


def display_password(password: str, strength: str) -> None:
    """ Display password
    """

    click.echo(f'\nYour password: {password}\nPassword strength: {strength}\n')


def check_strength(length: int, upper: bool, lower: bool, special_symbol: bool, digit: bool) -> str:
    """ Check password strength
    """

    types_count = 0
    if upper:
        types_count += 1

    if lower:
        types_count += 1

    if special_symbol:
        types_count += 1

    if digit:
        types_count += 1

    if length >= 12 and types_count >= 3:
        return 'Strong'
    elif length >= 8 and types_count >= 2:
        return 'Medium'
    else:
        return 'Weak'


def generate_password(password_length: int, character: str) -> str:
    """ Generate password
    """

    result = []
    for i in range(password_length):
        # use secrets instead of random
        single_char = secrets.choice(character)
        result.append(single_char)

    # shuffle characters
    secrets.SystemRandom().shuffle(result)

    return ''.join(result)


def mix(upper: bool, lower: bool, special_symbol: bool, digit: bool) -> str:
    """ Get password in string and return
    """

    character = []
    if upper:
        character.append(string.ascii_uppercase)

    if lower:
        character.append(string.ascii_lowercase)
    
    if special_symbol:
        character.append(string.punctuation)

    if digit:
        character.append(string.digits)

    return ''.join(character)


def user_input() -> tuple[int, bool, bool, bool, bool]:
    """ Get input from user
    """

    password_length = click.prompt(
        'Enter password length',
        type=click.IntRange(4, 128))

    upper = click.confirm(
        'Include upper letters?',
        default=True
    )

    lower = click.confirm(
        'Include lower letters?',
        default=True
    )

    special_symbol = click.confirm(
        'Include special symbols?',
        default=True
    )

    digit = click.confirm(
        'Include digits?',
        default=True
    )

    if not (upper or lower or special_symbol or digit):
        click.echo('At least one character type must be selected!')
        sys.exit(1)

    return (password_length, upper, lower, special_symbol, digit)


if __name__ == '__main__':

    # Take input from user
    password_length, upper, lower, special_symbol, digit = user_input()

    # Check what type of password we need to generate
    result = mix(upper, lower, special_symbol, digit)

    # Generate password
    password = generate_password(password_length, result)
    
    # Check strength of password
    strength = check_strength(password_length, upper, lower, special_symbol, digit)

    display_password(password, strength)

    copy_to_clipboard()
