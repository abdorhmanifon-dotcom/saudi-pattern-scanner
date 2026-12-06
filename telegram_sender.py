import requests


def send_message(token, chat_id, text):

    requests.post(
        f"https://api.telegram.org/bot{token}/sendMessage",
        data={
            "chat_id": chat_id,
            "text": text
        }
    )


def send_photo(token, chat_id, photo_path, caption):

    with open(photo_path, "rb") as photo:

        requests.post(
            f"https://api.telegram.org/bot{token}/sendPhoto",
            data={
                "chat_id": chat_id,
                "caption": caption
            },
            files={
                "photo": photo
            }
        )
