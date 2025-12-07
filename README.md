# Secret Santa Script

This Python script conducts a Secret Santa drawing and sends each participant a personalized email with the name of the person they are to gift. The emails are attractively designed in HTML format and include an embedded image.

## Features

- **Automatic Drawing:** Performs a random assignment of Secret Santa partners, ensuring that no one draws themselves.
- **Personalized Emails:** Sends individual HTML emails to each participant.
- **Secure Password Prompt:** Uses `getpass` for secure entry of the email password, which is not displayed in plain text.
- **Easy Configuration:** Participants and SMTP server data can be easily customized at the beginning of the script.

## Prerequisites

The script uses only standard Python libraries and does not require the installation of any additional packages. You only need a Python installation (version 3.x is recommended).

## Instructions

1.  **Add Participants:**
    Open the `secret_santa.py` file and enter the names and email addresses of all participants in the `participants` dictionary.

    ```python
    participants = {
        "Max Mustermann": "max.mustermann@example.com",
        "Erika Mustermann": "erika.mustermann@example.com",
        # ... more participants
    }
    ```

2.  **Adjust SMTP Settings:**
    Configure the SMTP data for your email provider. The example is pre-configured for Gmail. You need to adjust `SMTP_SERVER`, `SMTP_PORT`, and `SMTP_BENUTZERNAME`.

    ```python
    SMTP_SERVER = "smtp.gmail.com"
    SMTP_PORT = 587
    SMTP_BENUTZERNAME = "your.email@gmail.com"
    ```

    **Important Note:** If you use two-factor authentication (2FA) for your email account, you must create an **App Password** and use it instead of your regular password.

3.  **Run the Script:**
    Open a terminal or command line, navigate to the project directory, and run the script:

    ```bash
    python participants.py
    ```

4.  **Enter Password:**
    You will be prompted to enter your SMTP password (or App Password). Type it in and press Enter.

    ```
    Please enter your SMTP password (or App Password):
    ```

The emails will then be sent, and you will receive a confirmation in the console.
