from cipher_puzzle import CipherPuzzle
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles = [cipher_terminal, logic_console, final_vault]

def run_puzzle(puzzle):
    puzzle.display_puzzle()
    user_input = input("Enter your answer: ")
    is_valid = puzzle.check_answer(user_input)

    if is_valid:
        print("Correct! puzzle solved.")

    else:
        attempts = puzzle.get_attempts()
        remaining = 3 - attempts
        print(f"Incorrect answer! Incorrect attempts: {attempts}. Remaining attempts: {remaining}.")
        if puzzle.is_locked_out():
            print("You have been locked out of this puzzle due to too many incorrect attempts.")
    return is_valid

def get_current_puzzle():
    for puzzle in escape_puzzles:
        if not puzzle.get_status():
            return puzzle
    return None

def view_progress():
    print("===== PUZZLE PROGRESS =====")
    unsolved_found = False
    for index, puzzle in enumerate(escape_puzzles, start=1):
        if puzzle.get_status():
            status = "SOLVED"
        elif not unsolved_found:
            unsolved_found = True
            if puzzle.is_locked_out():
                status = "SECURITY LOCKED"
            else:
                status = "AVAILABLE"
        else:
            status = "LOCKED"
        print(f"{index}. {puzzle.puzzle_name} - {status}")

def view_attempts():
    print("===== INCORRECT ATTEMPTS =====")
    total_attempts = 0
    for puzzle in escape_puzzles:
        attempts = puzzle.get_attempts()
        total_attempts += attempts
        print(f"{puzzle.puzzle_name}: {attempts} incorrect attempts.")
    print("-------------------------------")
    print(f"Total Incorrect Attempts: {total_attempts}")

def solve_current_puzzle():
    current_puzzle = get_current_puzzle()
    if current_puzzle is None:
        print("\n====================================")
        print("         ESCAPE SUCCESSFUL!")
        print("  You have unlocked the laboratory!")
        print("====================================")
        return

    if current_puzzle.is_locked_out():
        print(f"You have been locked out of {current_puzzle.puzzle_name} due to too many incorrect attempts.")
        return

    solved = run_puzzle(current_puzzle)
    if solved:
        next_puzzle = get_current_puzzle()
        if next_puzzle is None:
            print("\n====================================")
            print("         ESCAPE SUCCESSFUL!")
            print("  You have unlocked the laboratory!")
            print("====================================")
            
        else:   
            print(f"You have successfully solved {current_puzzle.puzzle_name}!")