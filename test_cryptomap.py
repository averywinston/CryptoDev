# test_cryptomap.py
"""
Tests for CryptoMap module.
"""

import unittest
from cryptomap import CryptoMap

class TestCryptoMap(unittest.TestCase):
    """Test cases for CryptoMap class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = CryptoMap()
        self.assertIsInstance(instance, CryptoMap)
        
    def test_run_method(self):
        """Test the run method."""
        instance = CryptoMap()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
