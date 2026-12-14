WhatsApp echo bot - minimum working version
===========================================

Files:
  app.py            the bot
  requirements.txt  dependencies
  render.yaml       deploy config for Render

Before deploying, set these three environment variables on Render:
  VERIFY_TOKEN       any random string you choose, you paste the same one in Meta
  WHATSAPP_TOKEN     the permanent access token from your Meta app
  PHONE_NUMBER_ID    the phone number id from Meta (not the phone number itself)

On Render: New -> Web Services -> connect this repo.
Then copy your Render URL (https://something.onrender.com) and put it in Meta
as the webhook URL, with /webhook on the end:
  https://something.onrender.com/webhook
and type the same VERIFY_TOKEN there.

Meta will send a GET to verify, then every message arrives as a POST and the
bot answers with the same text back.

Free plan note: the service sleeps after inactivity, so the first message after
a quiet period can take ~50 seconds to answer.
