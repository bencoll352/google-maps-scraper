import unittest
import json
from main import generate_executive_snapshot

class TestExecutiveSnapshot(unittest.TestCase):

    def test_generate_snapshot(self):
        """
        Tests that the executive snapshot is generated correctly based on sample data.
        """
        # Load the sample client data
        with open('client_data.json', 'r') as f:
            test_data = json.load(f)

        # Generate the snapshot
        actual_snapshot = generate_executive_snapshot(test_data)

        # Define the expected output
        expected_snapshot = """Hi Tech Solutions Inc.,

This week, we saw great progress with the completion of the 'Completed the final phase of the website redesign'. We've achieved **15%** in website traffic increase, which is a fantastic result.

Looking ahead, the focus for this coming week will be on **Launch the new marketing campaign**.

Best regards,

Your Account Manager"""

        # Assert that the actual output matches the expected output
        self.assertEqual(actual_snapshot.strip(), expected_snapshot.strip())

if __name__ == '__main__':
    unittest.main()
