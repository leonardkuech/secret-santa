import getpass
from random import shuffle
import smtplib
import json

from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.mime.image import MIMEImage

# --- Configuration ---
# Enter the participants with their email addresses here
# Names must be unique
participants = {
    "Luc": "ulzkw@student.kit.edu",
    "Leo": "leonard.kuech@gmail.com",
    "Finn": "luki_s3@web.de",
    "Matija": "mp2003@pjevic.de",
    "Nicolas": "nicjoe@outlook.de",
    "Jakob": "jakob@lenkenet.de",
    "Shazad": "shahzadfahimkhan@gmail.com",
    "Simon": "sbuskase@gmail.com",
    "Erik": "erik.steinke@web.de",
    "Luke": "luke@obermeyers.net",
    "Carl": "c.spickschen@gmx.de",
}

# SMTP Server Settings (Example for Gmail)
# Adjust these to your email provider
SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
# Enter your email address and password here
# It is strongly recommended to use an App Password if you have 2FA enabled
SMTP_USERNAME = "leonard.kuech@gmail.com"
SMTP_PASSWORD = ""


def draw_pairs(participant_list):

    shuffle(participant_list)
    pairings = {}

    for i in range(len(participant_list) - 1):
        pairings[participant_list[i]] = participant_list[i + 1]

    pairings[participant_list[-1]] = participant_list[0]

    return pairings


def send_email(recipient_name, recipient_email, gift_recipient_name, smtp_password):
    """
    Sends an email to a participant with the name of the person they are to gift.
    """
    subject = "Your Secret Santa Assignment!"

    # HTML content for the email
    html_body = f"""
    <!DOCTYPE html>
    <html>
    <head>
    <meta charset="UTF-8">
    <title>Your Secret Santa Assignment!</title>
    </head>
    <body style="font-family: Georgia, serif; text-align: center; background-color: #f8f4f0; padding: 20px; color: #4a4a4a;">

        <div style="max-width: 600px; margin: auto; background-color: #ffffff; border: 1px solid #d2b48c; border-radius: 8px; padding: 30px; box-shadow: 0 4px 8px rgba(0,0,0,0.05);">
            
            <img src="cid:secret_santa_image" alt="Secret Santa Gang" style="max-width: 150px; border-radius: 50%; margin-bottom: 20px;">

            <h1 style="color: #c82a2a; font-family: 'Helvetica Neue', sans-serif;">Season's Greetings!</h1>
            
            <p style="font-size: 17px; line-height: 1.6;">Hello {recipient_name},</p>
            
            <p style="font-size: 17px; text-align: center; line-height: 1.6;">The most wonderful time of the year is approaching, and the excitement is building! To make the wait for our get-together even sweeter, we've started a little Secret Santa event.</p>
            
            <p style="font-size: 17px; text-align: center; line-height: 1.6;">The draw has decided, and your Secret Santa partner for this year is:</p>
            
            <div style="background-color: #fdfaf5; border: 1px solid #e0dcd7; padding: 20px; margin: 25px 0; border-radius: 5px;">
                <h2 style="font-size: 26px; color: #b5651d; margin: 0;"><strong>{gift_recipient_name}</strong></h2>
            </div>
            
            <p style="font-size: 17px; text-align: center; line-height: 1.6;">Keep this little secret safe and have fun finding a small surprise.</p>

            <p style="font-size: 18px; text-align: center; font-weight: bold; color: #333; margin-top: 30px;">I'm really looking forward to seeing you all again and having a great time together!</p>
            
            <hr style="border: 1px solid #eee; margin-top: 30px;">
            <p style="font-size: 14px; color: #888;">Warm regards</p>
            <p style="font-size: 14px; color: #888;">Leo &lt;3</p>
        </div>

    </body>
    </html>
    """

    msg = MIMEMultipart("related")
    msg["Subject"] = subject
    msg["From"] = SMTP_USERNAME
    msg["To"] = recipient_email

    # Create the HTML part of the email
    html_part = MIMEText(html_body, "html")
    msg.attach(html_part)

    # Embed the image
    try:
        with open("img/Wichtelbobs.png", "rb") as f:
            img = MIMEImage(f.read())
            img.add_header("Content-ID", "<secret_santa_image>")
            msg.attach(img)
    except FileNotFoundError:
        print("Error: The image file 'img/Wichtelbobs.png' was not found.")
        # Optional: Add alternative logic here, e.g., send email without image

    try:
        with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
            server.starttls()
            server.login(SMTP_USERNAME, smtp_password)
            server.sendmail(SMTP_USERNAME, [recipient_email], msg.as_string())
        print(f"Email sent to {recipient_name}.")
    except Exception as e:
        print(f"Error sending email to {recipient_name}: {e}")
        print("Please check your SMTP settings and login credentials.")


def check_pairs(pairings):
    """
    Checks if each name appears on each side and no one is paired to himself
    """

    for person in pairings.keys():
        if pairings[person] == person:
            print(f"{person} was assigned to themselves.")
            return False

    for person in participants.keys():
        if person not in pairings.keys():
            print(f"{person} is not gifting anyone.")
            return False

        if person not in pairings.values():
            print(f"{person} is not receiving a gift from anyone.")
            return False

    return True


def main():
    """
    Main function of the script.
    """
    if SMTP_USERNAME == "your.email@gmail.com":
        print("PLEASE NOTE:")
        print(
            "You need to enter your email address in the configuration to send emails."
        )
        print("The drawing will only be displayed in the console.")

        participant_list = list(participants.keys())
        pairings = draw_pairs(participant_list)

        print("\n--- Secret Santa Drawing Results ---")
        if pairings:
            for gifter, receiver in pairings.items():
                print(f"{gifter} is gifting {receiver}")
        else:
            print("The drawing could not be completed. Please try again.")

    else:
        smtp_password = getpass.getpass(
            "Please enter your SMTP password (or App Password): "
        )
        participant_list = list(participants.keys())
        pairings = draw_pairs(participant_list)

        with open("pairings.json", "w") as file:
            json.dump(pairings, file)

        if check_pairs(pairings):
            with open("pairings.json", "w") as file:
                json.dump(pairings, file)

            if pairings:
                print("--- Secret Santa drawing complete ---")
                for gifter, receiver in pairings.items():
                    recipient_email = participants[gifter]
                    send_email(gifter, recipient_email, receiver, smtp_password)
                print("\nAll emails have been sent.")
            else:
                print("The drawing could not be completed. Please try again.")

        else:
            print("Pairings are not correct!")


if __name__ == "__main__":
    main()
