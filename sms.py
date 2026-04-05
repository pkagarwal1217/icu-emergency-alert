from twilio.rest import Client

account_sid = "AC15ab2339920091c653"
auth_token = "7b437b3afc139746669b0bb76"

def send_sms():
    client = Client(account_sid, auth_token)

    message = client.messages.create(
        body="🚨 ICU ALERT: Patient critical in next 30 minutes!",
        from_="+16624395012",
        to="+916204XXX010"
    )

    print("SMS Sent:", message.sid)