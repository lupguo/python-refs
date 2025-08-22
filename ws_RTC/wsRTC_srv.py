import asyncio
import json
import websockets

# 存储所有连接的客户端
connected_clients = {}  # {user_id: websocket}


async def register(websocket, user_id):
    """注册用户并存储其 WebSocket 连接"""
    connected_clients[user_id] = websocket
    print(f"User {user_id} registered.")


async def unregister(user_id):
    """注销用户并移除其 WebSocket 连接"""
    connected_clients.pop(user_id, None)
    print(f"User {user_id} unregistered.")


async def signaling_handler(websocket, path):
    """处理 WebSocket 连接和信令消息"""
    user_id = None
    try:
        # 客户端连接后，首先发送注册消息
        registration_message = await websocket.recv()
        msg = json.loads(registration_message)
        if msg.get("type") == "register" and "userId" in msg:
            user_id = msg["userId"]
            await register(websocket, user_id)
        else:
            print("Invalid registration message, closing connection.")
            return

        # 持续监听并转发信令消息
        async for message in websocket:
            data = json.loads(message)
            msg_type = data.get("type")
            target_user_id = data.get("targetUserId")

            if not target_user_id or target_user_id not in connected_clients:
                print(f"Target user {target_user_id} not found or not connected.")
                # 可以发送错误消息回源客户端
                await websocket.send(json.dumps({"type": "error", "message": "Target user not online."}))
                continue

            target_websocket = connected_clients[target_user_id]

            # 转发信令消息 (SDP Offer/Answer, ICE Candidate)
            # 加上 senderId，让接收方知道是谁发来的
            data["senderId"] = user_id
            await target_websocket.send(json.dumps(data))
            print(f"Forwarded {msg_type} from {user_id} to {target_user_id}")

    except websockets.exceptions.ConnectionClosedOK:
        print(f"Connection closed for {user_id}")
    except Exception as e:
        print(f"Error for {user_id}: {e}")
    finally:
        if user_id:
            await unregister(user_id)


async def main():
    print("Signaling server started on ws://localhost:8765")
    async with websockets.serve(signaling_handler, "localhost", 8765):
        await asyncio.Future()  # Run forever


if __name__ == "__main__":
    asyncio.run(main())
