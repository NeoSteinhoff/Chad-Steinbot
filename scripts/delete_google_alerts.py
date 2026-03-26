#!/usr/bin/env python3
"""Delete Google security alert emails"""

import imaplib
import email

EMAIL = 'neosteinhoff1@gmail.com'
PASSWORD = 'lnjt smfy tzqn hsmi'

mail = imaplib.IMAP4_SSL('imap.gmail.com')
mail.login(EMAIL, PASSWORD)
mail.select('INBOX')

# Search for Google security alerts
status, messages = mail.search(None, 'FROM "accounts.google.com"')
email_ids = messages[0].split()

print(f"Found {len(email_ids)} Google emails")

# Delete them
for eid in email_ids:
    mail.store(eid, '+FLAGS', '\\Deleted')

mail.expunge()
mail.close()
mail.logout()

print(f"✅ Deleted {len(email_ids)} Google alert emails!")