#!/usr/bin/env python3
"""Delete GitHub & LinkedIn emails, prepare Pinterest reply"""

import imaplib
import email
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL = 'neosteinhoff1@gmail.com'
PASSWORD = 'lnjt smfy tzqn hsmi'

mail = imaplib.IMAP4_SSL('imap.gmail.com')
mail.login(EMAIL, PASSWORD)
mail.select('INBOX')

# Delete GitHub emails
status, messages = mail.search(None, 'FROM "github.com"')
gh_ids = messages[0].split()
for eid in gh_ids:
    mail.store(eid, '+FLAGS', '\\Deleted')
print(f"Deleted {len(gh_ids)} GitHub emails")

# Delete LinkedIn emails
status, messages = mail.search(None, 'FROM "linkedin.com"')
li_ids = messages[0].split()
for eid in li_ids:
    mail.store(eid, '+FLAGS', '\\Deleted')
print(f"Deleted {len(li_ids)} LinkedIn emails")

# Get Pinterest email details for reply
status, messages = mail.search(None, 'FROM "pinterest"')
pin_ids = messages[0].split()
if pin_ids:
    status, msg_data = mail.fetch(pin_ids[0], '(RFC822)')
    msg = email.message_from_bytes(msg_data[0][1])
    print(f"\nPinterest email:")
    print(f"From: {msg['From']}")
    print(f"Subject: {msg['Subject']}")
    print(f"Reply-To: {msg.get('Reply-To')}")

mail.expunge()
mail.close()
mail.logout()

print("\n✅ GitHub and LinkedIn emails deleted!")