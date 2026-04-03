"""
Display utilities for the Cryptography Algorithms project.
Provides colored output and formatting using raw ANSI escape codes.
No external libraries needed.
"""


# ── ANSI Color Codes ──────────────────────────────────────────────

class Color:
    """ANSI escape codes for terminal colors."""
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    # Foreground colors
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"

    # Background colors
    BG_BLUE = "\033[44m"
    BG_MAGENTA = "\033[45m"


# ── Printing Helpers ──────────────────────────────────────────────

def colored(text, color):
    """Wrap text in a color code."""
    return f"{color}{text}{Color.RESET}"


def bold(text):
    """Make text bold."""
    return f"{Color.BOLD}{text}{Color.RESET}"


def success(text):
    """Print a success message in green."""
    print(colored(f"  ✓ {text}", Color.GREEN))


def error(text):
    """Print an error message in red."""
    print(colored(f"  ✗ {text}", Color.RED))


def info(text):
    """Print an info message in cyan."""
    print(colored(f"  ℹ {text}", Color.CYAN))


def warning(text):
    """Print a warning message in yellow."""
    print(colored(f"  ⚠ {text}", Color.YELLOW))


def step(label, value):
    """Print a step in a process (for verbose mode)."""
    print(f"    {colored(label, Color.GRAY)} {colored(value, Color.YELLOW)}")


# ── Banners & Formatting ─────────────────────────────────────────

def print_banner():
    """Print the styled application banner."""
    width = 58
    border = colored("=" * width, Color.BLUE)

    print()
    print(border)
    print(colored("  ╔═══════════════════════════════════════════════════╗", Color.CYAN))
    print(colored("  ║", Color.CYAN) + bold(colored("   COMPUTER SECURITY - CRYPTOGRAPHY TOOLKIT   ", Color.WHITE)) + colored("      ║", Color.CYAN))
    print(colored("  ║", Color.CYAN) + colored("        All algorithms implemented from scratch       ", Color.GRAY) + colored("║", Color.CYAN))
    print(colored("  ╚═══════════════════════════════════════════════════╝", Color.CYAN))
    print(border)


def print_menu():
    """Print the styled algorithm selection menu."""
    print()
    print(bold(colored("  SUBSTITUTION CIPHERS", Color.MAGENTA)))
    print(colored("  ─────────────────────────────────", Color.GRAY))
    print(f"    {colored('1.', Color.CYAN)} Caesar Cipher          {colored('(shift key)', Color.GRAY)}")
    print(f"    {colored('2.', Color.CYAN)} Monoalphabetic Cipher  {colored('(key alphabet)', Color.GRAY)}")
    print(f"    {colored('3.', Color.CYAN)} Playfair Cipher        {colored('(5×5 matrix)', Color.GRAY)}")
    print(f"    {colored('4.', Color.CYAN)} Polyalphabetic Cipher  {colored('(Vigenère)', Color.GRAY)}")
    print()
    print(bold(colored("  TRANSPOSITION CIPHERS", Color.MAGENTA)))
    print(colored("  ─────────────────────────────────", Color.GRAY))
    print(f"    {colored('5.', Color.CYAN)} Row Transposition      {colored('(columnar)', Color.GRAY)}")
    print(f"    {colored('6.', Color.CYAN)} Rail Fence Cipher      {colored('(zigzag)', Color.GRAY)}")
    print()
    print(bold(colored("  STREAM CIPHERS", Color.MAGENTA)))
    print(colored("  ─────────────────────────────────", Color.GRAY))
    print(f"    {colored('7.', Color.CYAN)} RC4 Stream Cipher      {colored('(KSA + PRGA)', Color.GRAY)}")
    print()
    print(f"    {colored('0.', Color.RED)} Exit")
    print(colored("  ═════════════════════════════════", Color.GRAY))


def print_cipher_header(name, cipher_type):
    """Print header for a specific cipher."""
    print()
    print(colored(f"  ┌─── {name} ───", Color.CYAN))
    print(colored(f"  │ Type: {cipher_type}", Color.GRAY))


def print_result(label, value):
    """Print an encrypt/decrypt result."""
    print()
    print(f"  {colored('►', Color.GREEN)} {bold(label)}: {colored(value, Color.YELLOW)}")


def print_table(headers, rows):
    """
    Print a simple formatted table.

    Args:
        headers: list of column header strings
        rows: list of lists (each inner list = one row)
    """
    # Calculate column widths
    col_widths = [len(h) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))

    # Print header
    header_line = "  │ "
    for i, h in enumerate(headers):
        header_line += colored(h.ljust(col_widths[i]), Color.CYAN) + " │ "
    separator = "  ├─" + "─┼─".join("─" * w for w in col_widths) + "─┤"
    top_border = "  ┌─" + "─┬─".join("─" * w for w in col_widths) + "─┐"
    bottom_border = "  └─" + "─┴─".join("─" * w for w in col_widths) + "─┘"

    print(top_border)
    print(header_line)
    print(separator)

    # Print rows
    for row in rows:
        line = "  │ "
        for i, cell in enumerate(row):
            line += str(cell).ljust(col_widths[i]) + " │ "
        print(line)

    print(bottom_border)
