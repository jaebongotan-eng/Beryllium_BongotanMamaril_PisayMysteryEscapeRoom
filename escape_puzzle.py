from abc import ABC, abstractmethod

class EscapePuzzle(ABC):
    def __init__(self, puzzle_name, answer):
        self.puzzle_name = puzzle_name
        self.__answer = str(answer)
        self.__solved = False
        self.__attempts = 0

    def get_status(self):
        return self.__solved

    def get_attempts(self):
        return self.__attempts

    def is_correct(self, user_answer):
        return str(user_answer) == self.__answer

    def mark_solved(self):
        self.__solved = True

    def record_attempt(self):
        if self.__attempts < 3:
            self.__attempts += 1

    def is_locked_out(self):
        return not self.__solved and self.__attempts >= 3

    @abstractmethod
    def display_puzzle(self):
        pass

    @abstractmethod
    def check_answer(self, user_answer):
        pass