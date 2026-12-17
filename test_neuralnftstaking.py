# test_neuralnftstaking.py
"""
Tests for NeuralNFTStaking module.
"""

import unittest
from neuralnftstaking import NeuralNFTStaking

class TestNeuralNFTStaking(unittest.TestCase):
    """Test cases for NeuralNFTStaking class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NeuralNFTStaking()
        self.assertIsInstance(instance, NeuralNFTStaking)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NeuralNFTStaking()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
