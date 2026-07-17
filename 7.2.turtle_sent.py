"""Simple inbox implementation for the course exercise."""


class PostOffice:
    """Represent a basic mailbox system for multiple users."""

    def __init__(self, usernames):
        """Create a mailbox for each provided username."""
        self.boxes = {username: [] for username in usernames}
        self.message_id = 0

    def send_message(self, sender, recipient, title, body, urgent=False):
        """Send a message to a recipient and return its message id."""
        if recipient not in self.boxes:
            raise KeyError("Recipient does not exist.")

        self.message_id += 1
        message = {
            "id": self.message_id,
            "title": title,
            "body": body,
            "sender": sender,
            "unread": True,
        }

        if urgent:
            self.boxes[recipient].insert(0, message)
        else:
            self.boxes[recipient].append(message)

        return self.message_id

    def read_inbox(self, username, n=None):
        """Return unread messages from a user's inbox and mark them as read."""
        if username not in self.boxes:
            raise KeyError("User does not exist.")

        unread_messages = [
            message for message in self.boxes[username] if message["unread"]
        ]

        if n is None:
            selected_messages = unread_messages
        else:
            selected_messages = unread_messages[:n]

        for message in selected_messages:
            message["unread"] = False

        return selected_messages

    def search_inbox(self, username, query):
        """Return messages whose title or body contains the query."""
        if username not in self.boxes:
            raise KeyError("User does not exist.")

        lowered_query = query.lower()
        return [
            message
            for message in self.boxes[username]
            if lowered_query in message["title"].lower()
            or lowered_query in message["body"].lower()
        ]


if __name__ == "__main__":
    office = PostOffice(["alice", "bob"])
    office.send_message("alice", "bob", "Hello", "Hi there!")
    print(office.read_inbox("bob"))
