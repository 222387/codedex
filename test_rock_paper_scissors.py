import unittest
from unittest.mock import patch
import random
from rock_paper_scissors import get_player_choice, get_computer_choice, determine_winner


class TestRockPaperScissors(unittest.TestCase):
    
    # Test get_computer_choice function
    def test_computer_choice_valid(self):
        """Test that computer choice is one of the valid options"""
        for _ in range(10):
            choice = get_computer_choice()
            self.assertIn(choice, ["rock", "paper", "scissors"])
    
    # Test get_player_choice function with mocked input
    @patch('builtins.input', return_value='r')
    def test_player_choice_rock(self, mock_input):
        """Test that 'r' input returns 'rock'"""
        self.assertEqual(get_player_choice(), "rock")

    @patch('builtins.input', return_value='p')
    def test_player_choice_paper(self, mock_input):
        """Test that 'p' input returns 'paper'"""
        self.assertEqual(get_player_choice(), "paper")

    @patch('builtins.input', return_value='s')
    def test_player_choice_scissors(self, mock_input):
        """Test that 's' input returns 'scissors'"""
        self.assertEqual(get_player_choice(), "scissors")

    @patch('builtins.input', return_value='quit')
    def test_player_choice_quit(self, mock_input):
        """Test that 'quit' input returns 'quit'"""
        self.assertEqual(get_player_choice(), "quit")

    @patch('builtins.input', return_value='R')
    def test_player_choice_uppercase(self, mock_input):
        """Test that uppercase input is converted to lowercase"""
        self.assertEqual(get_player_choice(), "rock")

    @patch('builtins.input', side_effect=['invalid', 'r'])
    def test_player_choice_invalid_then_valid(self, mock_input):
        """Test that invalid input is rejected and loops until valid input"""
        self.assertEqual(get_player_choice(), "rock")

    # Test determine_winner function
    def test_tie_scenarios(self):
        """Test that identical choices result in a tie"""
        self.assertEqual(determine_winner("rock", "rock"), "It's a tie!")
        self.assertEqual(determine_winner("paper", "paper"), "It's a tie!")
        self.assertEqual(determine_winner("scissors", "scissors"), "It's a tie!")

    def test_player_wins(self):
        """Test all player winning scenarios"""
        self.assertEqual(determine_winner("rock", "scissors"), "You win!")
        self.assertEqual(determine_winner("paper", "rock"), "You win!")
        self.assertEqual(determine_winner("scissors", "paper"), "You win!")

   
    def test_computer_wins(self):
        """Test all computer winning scenarios"""
        self.assertEqual(determine_winner("scissors", "rock"), "Computer wins!")
        self.assertEqual(determine_winner("rock", "paper"), "Computer wins!")
        self.assertEqual(determine_winner("paper", "scissors"), "Computer wins!")

if __name__ == '__main__':
    unittest.main()
