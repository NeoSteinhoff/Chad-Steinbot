#!/usr/bin/env python3
"""Send reply to Pinterest"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

EMAIL = 'neosteinhoff1@gmail.com'
PASSWORD = 'lnjt smfy tzqn hsmi'

# Pinterest reply-to
TO = 'support+id71ZNGK-MJY55@pinterest2.zendesk.com'

msg = MIMEMultipart()
msg['From'] = EMAIL
msg['To'] = TO
msg['Subject'] = 'Re: SEO fix'

body = '''Hi Pinterest Team,

Thanks for reaching out about the SEO fix. Please enable my account.

Best,
Neo'''

msg.attach(MIMEText(body, 'plain'))

server = smtplib.SMTP('smtp.gmail.com', 587)
server.starttls()
server.login(EMAIL, PASSWORD)
server.sendmail(EMAIL, TO, msg.as_string())
server.quit()

print("✅ Reply sent to Pinterest!")