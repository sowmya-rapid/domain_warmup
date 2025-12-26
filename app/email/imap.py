from imapclient import IMAPClient

def read_inbox(host, username, password):
    with IMAPClient(host) as server:
        server.login(username, password)
        server.select_folder("INBOX")
        messages = server.search("ALL")
        print(f"Total emails in inbox: {len(messages)}")
        return messages
