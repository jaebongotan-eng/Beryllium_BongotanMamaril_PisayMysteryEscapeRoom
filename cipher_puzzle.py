from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self):
        super().__init__("Cipher Terminal", "PYTHON")

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("")
        print("Hint: Move each letter one position backward in the alphabet.")

    def check_answer(self, user_answer):
        if self.get_status() or self.is_locked_out():
            return False

        cleaned_answer = user_answer.strip()
        if self.is_correct(cleaned_answer):
            self.mark_solved()
            return True
        else:
            self.record_attempt()
            return False
        