import asyncio
from pywa import WhatsApp, Message

# Initialize the WhatsApp client (will show QR code for pairing)
wa = WhatsApp(
    api_key="YOUR_API_KEY",  # Optional, can be left empty for local client
    # You can also provide 'phone_id' if you have a registered phone number.
)

# Define a simple message handler
@wa.on_message()
async def handle_message(message: Message):
    if message.is_text:
        # Echo the received text back to the sender
        await message.reply_text(f"You said: {message.text}")

async def main():
    # Start the client; this will print a QR code in the terminal for pairing.
    await wa.start()

if __name__ == "__main__":
    asyncio.run(main())
