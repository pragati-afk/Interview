import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Hostinger SMTP settings
SMTP_SERVER = "smtp.hostinger.com"
SMTP_PORT = 587
USERNAME = "work@hoocup.fun"
PASSWORD = "Hoocup@1234"

to_email = "arshan131004@gmail.com"


# Create a multipart/mixed message

# Create a multipart/mixed message
msg = MIMEMultipart('mixed')
msg['Subject'] = "Interview Invite – Arshan Alam (25 September 2025 , 2:10 PM – 3:00 PM)"
msg['From'] = "Hoocup HR <work@hoocup.fun>"
msg['To'] = "Arshan Alam <arshan131004@gmail.com>"
msg['Cc'] = "Pragati <pragati@hoocup.fun>"
msg['Bcc'] = "Hoocup <nazeefahmad555@gmail.com>, Hoocup <pragatiupadhyayy@gmail.com>"

# Plain text body

# HTML body with Add to Calendar button
html_body = '''
<html>
<body style="font-family: 'Segoe UI', Arial, sans-serif; background: #f4f6fb; padding: 0; margin: 0;">
    <div style="max-width: 600px; margin: 40px auto; background: #fff; border-radius: 10px; box-shadow: 0 2px 12px #e0e7ef; padding: 32px 28px;">
        <h2 style="color: #222; margin-bottom: 18px; text-align:center;">Interview Invitation – AI Intern</h2>
        <p style="font-size: 1.1em;">Dear <b>Arshan Alam</b>,</p>
        <p>We are pleased to inform you that you have been shortlisted for the position of <b>AI Intern</b> at <b>Hoocup</b>. We would like to invite you for an interview to further discuss your qualifications and suitability for the role.</p>
        <div style="background:#f7f9fc;border-radius:8px;padding:18px 20px;margin:24px 0 18px 0;">
            <table style="width:100%;font-size:1em;">
                <tr><td style="padding:6px 0;"><b>Date:</b></td><td>25 September 2025</td></tr>
                <tr><td style="padding:6px 0;"><b>Time:</b></td><td>2:10 PM – 3:00 PM IST</td></tr>
                <tr><td style="padding:6px 0;"><b>Mode:</b></td><td>Google Meet</td></tr>
                <tr><td style="padding:6px 0;"><b>Location / Link:</b></td><td><a href="https://meet.google.com/nzj-qwes-hvp" style="color:#2d7ff9;text-decoration:underline;">https://meet.google.com/nzj-qwes-hvp</a></td></tr>
            </table>
        </div>
        <p style="color:#d32f2f;font-size:1em;margin-bottom:18px;"><b>Note:</b> The date and time of the interview are fixed and will not be changed after this confirmation.</p>
        <div style="margin:24px 0;text-align:center;">
            <a href="https://meet.google.com/nzj-qwes-hvp" style="background: #2d7ff9; color: #fff; padding: 12px 28px; border-radius: 6px; text-decoration: none; font-weight: 600; font-size: 1em;">Join Interview</a>
        </div>
        <div style="margin:18px 0;text-align:center;">
            <a href="cid:calendar_invite" download="Interview_Invite.ics" style="background: #34a853; color: #fff; padding: 12px 28px; border-radius: 6px; text-decoration: none; font-weight: 600; font-size: 1em;">Add to Calendar</a>
        </div>
        <p style="margin-top:28px;">Please confirm your availability by replying to this email.<br>If the proposed schedule is not convenient, kindly let us know as soon as possible.<br><br>We look forward to speaking with you.</p>
        <hr style="border:none;border-top:1px solid #e0e7ef;margin:32px 0 18px 0;">
        <p style="font-size:1em;line-height:1.7;">
            Best regards,<br>
            <b>Shehroz Khan</b><br>
            HR – Hoocup<br>
            <a href="mailto:work@hoocup.fun" style="color:#2d7ff9;text-decoration:none;">work@hoocup.fun</a>
        </p>
    </div>
</body>
</html>
'''
msg.attach(MIMEText(html_body, "html", "utf-8"))

ics_content = open(r"C:\Users\praga\Documents\interview_hoocup\arshan_interview.ics").read()


# Attach ICS as proper calendar invite

# Attach ICS as proper calendar invite
calendar_part = MIMEText(ics_content, "calendar;method=REQUEST", "utf-8")
calendar_part.add_header('Content-Disposition', 'attachment', filename="Interview_Invite.ics")
calendar_part.add_header('Content-ID', '<calendar_invite>')
msg.attach(calendar_part)


# Attach resume PDF
with open(r"C:\Users\praga\Documents\interview_hoocup\arshan_resume.pdf", "rb") as f:
    resume_data = f.read()
from email.mime.application import MIMEApplication
resume_part = MIMEApplication(resume_data, _subtype="pdf")
resume_part.add_header('Content-Disposition', 'attachment', filename="Arshan_Alam_Resume.pdf")
msg.attach(resume_part)

with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
    server.starttls()
    server.login(USERNAME, PASSWORD)
    recipients = [to_email, "pragati@hoocup.fun", "nazeefahmad555@gmail.com", "pragatiupadhyayy@gmail.com"]
    server.sendmail(USERNAME, recipients, msg.as_string())

print("Invite sent successfully!")
