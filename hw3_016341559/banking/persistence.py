import shelve
from . import accounts


class Bank:

    def __init__(self, db_path):
        self.accounts = {}  # Hashmap to store account objects
        self.db_path = db_path  # Path to the shelve database file

    def create_account(self, account_type, owner_name, initial_balance=0.0):
        # Checks if an account for this owner already exists
        if owner_name in self.accounts:
            print(f"Error: Account for {owner_name} already exists")
            return False

        # Create the appropriate account type
        if account_type.lower() == "saving":
            self.accounts[owner_name] = accounts.SavingAccount(
                owner_name, initial_balance)
        elif account_type.lower() == "checking":
            self.accounts[owner_name] = accounts.CheckingAccount(
                owner_name, initial_balance)
        else:
            print(
                f"Error: Invalid account type '{account_type}'. Use 'saving' or 'checking'")
            return False

        print(
            f"Created {account_type} account for {owner_name} with balance ${initial_balance:.2f}")
        return True

    def get_account(self, owner_name):
        # Return the account if it exists otherwise return None
        return self.accounts.get(owner_name)

    def save_data(self):
        try:
            # Open the shelve file and save the accounts dictionary
            with shelve.open(self.db_path) as db:
                db['accounts'] = self.accounts
            print(f"Data saved to {self.db_path}")
        except Exception as e:
            print(f"Error saving data: {e}")

    def load_data(self):
        try:
            # Open the shelve file and load the accounts
            with shelve.open(self.db_path) as db:
                if 'accounts' in db:
                    self.accounts = db['accounts']
                    print(
                        f"Loaded {len(self.accounts)} accounts from {self.db_path}")
                else:
                    # File exists but no accounts data yet
                    self.accounts = {}
                    print("No existing accounts found, starting with empty database")
        except FileNotFoundError:
            # File doesn't exist yet (first time running)
            self.accounts = {}
            print("No existing database found, starting fresh")
        except Exception as e:
            print(f"Error loading data: {e}")
            self.accounts = {}  # Start fresh if there's an error
