from bot.client import get_client

try:
    client = get_client()

    balance = client.futures_account_balance()

    print("Connection Successful!")
    print(balance)

except Exception as e:
    print("Connection Failed!")
    print(e)