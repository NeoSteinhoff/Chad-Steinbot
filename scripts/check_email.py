#!/usr/bin/env python3
"""Check Gmail inbox via IMAP"""

import imaplib
import email

# Credentials (loaded from environment)
EMAIL = 'neosteinhoff1@gmail.com'
PASSWORD = 'lnjt smfy tzqn hsmi'  # App Password

# Connect to Gmail
mail = imaplib.IMAP4_SSL('imap.gmail.com')
try:
    mail.login(EMAIL, PASSWORD)
    print("✅ Logged in successfully!")
    
    # Select inbox
    mail.select('INBOX')
    
    # Get recent emails (last 5)
    status, messages = mail.search(None, 'ALL')
    email_ids = messages[0].split()[-5:]
    
    print(f"\n📬 Recent {len(email_ids)} emails:\n")
    for eid in reversed(email_ids):
        status, msg_data = mail.fetch(eid, '(RFC822)')
        msg = email.message_from_bytes(msg_data[0][1])
        print(f"From: {msg['From']}")
        print(f"Subject: {msg['Subject']}")
        print(f"Date: {msg['Date']}")
        print("---")
    
    mail.close()
    mail.logout()
except Exception as e:
    print(f"❌ Error: {e}")