#!/usr/bin/env python3

import asyncio
import websockets
import sys

import utils.transport
import utils.session
async def listen(uri):
    async with websockets.connect(uri) as websocket:
        while True:
            print (await websocket.recv())

asyncio.run(listen('ws://localhost:2700'))
