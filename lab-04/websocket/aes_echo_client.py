import asyncio
import json
import tornado.websocket


async def send_and_receive(url: str = "ws://localhost:8889/websocket/aes"):
    conn = await tornado.websocket.websocket_connect(url)
    print(f"Connected to {url}")
    try:
        while True:
            message = await asyncio.to_thread(
                input, "Nhập thông điệp gửi server ('exit' để thoát): "
            )
            if message == "exit":
                break
            await conn.write_message(message)
            response = await conn.read_message()
            if response is None:
                print("Server closed connection.")
                break
            data = json.loads(response)
            print(f"Server AES Ciphertext (hex): {data['ciphertext']}")
            print(f"IV (hex): {data['iv']} | Key (hex): {data['key']}")
    finally:
        conn.close()


if __name__ == "__main__":
    asyncio.run(send_and_receive())
