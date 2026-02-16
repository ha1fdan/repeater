from fastapi import FastAPI, WebSocket
from collections import defaultdict
import logging

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logger = logging.getLogger("repeater")

app = FastAPI()
rooms = defaultdict(set)

@app.websocket("/ws/{room}")
async def websocket_endpoint(websocket: WebSocket, room: str):
    await websocket.accept()
    rooms[room].add(websocket)

    try:
        while True:
            data = await websocket.receive_text()
            logger.info("received in room %s: %s", room, data)
            for client in rooms[room]:
                if client != websocket:
                    await client.send_text(data)
                    logger.info("sent in room %s: %s", room, data)
    except:
        rooms[room].remove(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)