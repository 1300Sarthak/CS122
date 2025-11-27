import unittest
import os
import sqlite3
import sys

# add current directory to path
sys.path.insert(0, './')

try:
    from database import init_db, add_message, get_all_messages, get_db_connection
except ImportError as e:
    print(f"ERROR: Could not import files. Make sure your directory structure is correct.")
    print(f"  - Details: {e}")


class TestDatabase(unittest.TestCase):
    """Tests for database operations"""

    def setUp(self):
        """Set up test database before each test."""
        # use a test database file
        self.test_db = "test_messages.db"
        # temporarily change the database file
        import database
        original_db = database.DB_FILE
        database.DB_FILE = self.test_db
        
        # initialize test database
        init_db()

    def tearDown(self):
        """Clean up test database after each test."""
        # remove test database file
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        
        # restore original database file
        import database
        database.DB_FILE = "messages.db"

    def test_01_database_initialization(self):
        """Database: Should create messages table correctly"""
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # check if table exists
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='messages'")
        table_exists = cursor.fetchone() is not None
        
        conn.close()
        self.assertTrue(table_exists, "Messages table should exist")

    def test_02_add_message(self):
        """Database: Should add a message to the database"""
        test_message = "This is a test message"
        add_message(test_message)
        
        messages = get_all_messages()
        self.assertEqual(len(messages), 1, "Should have one message")
        self.assertEqual(messages[0]['text'], test_message, "Message text should match")

    def test_03_get_all_messages(self):
        """Database: Should retrieve all messages correctly"""
        # add multiple messages
        add_message("First message")
        add_message("Second message")
        add_message("Third message")
        
        messages = get_all_messages()
        self.assertEqual(len(messages), 3, "Should have three messages")
        
        # messages should be ordered by id DESC (newest first)
        self.assertEqual(messages[0]['text'], "Third message")
        self.assertEqual(messages[1]['text'], "Second message")
        self.assertEqual(messages[2]['text'], "First message")

    def test_04_empty_database(self):
        """Database: Should return empty list when no messages exist"""
        messages = get_all_messages()
        self.assertEqual(len(messages), 0, "Should return empty list")


if __name__ == '__main__':
    print("=====================================")
    print("  RUNNING HOMEWORK 7 UNIT TESTS")
    print("=====================================")
    
    suite = unittest.TestSuite()
    suite.addTests(unittest.TestLoader().loadTestsFromTestCase(TestDatabase))
    
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    print("------------------------------------")
    if result.wasSuccessful():
        print("All tests passed successfully! Great job!")
    else:
        print("Some tests failed. Please review the output above.")

