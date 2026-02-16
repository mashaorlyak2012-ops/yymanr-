import json
from datetime import datetime

class NotebookSignature:
    def __init__(self, username, date=None):
        self.username = username
        self.date = date or datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S')

    def save_to_file(self, filename):
        signature = {'username': self.username, 'date': self.date}
        with open(filename, 'w') as f:
            json.dump(signature, f, indent=4)

if __name__ == '__main__':
    user = 'mashaorlyak2012-ops'  # Replace with current user's login
    signature = NotebookSignature(user)
    signature.save_to_file('signature.json')
    print(f'Saved signature for user {user} to signature.json')
