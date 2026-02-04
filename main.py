from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import httpx

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # restrict later
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DEVICE_IP = "192.168.0.50"

@app.get("/api/{mode}/coil/{address}")
async def read_coil(mode: str, address: str):
    device_url = f"http://{DEVICE_IP}/{mode}/coil/{address}"

    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "mode": mode,
                "address": address.split(","),
                "data": resp.json()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/api/{mode}/holding/{address}")
async def read_coil(mode: str, address: str):
    device_url = f"http://{DEVICE_IP}/{mode}/holding/{address}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "mode": mode,
                "address": address.split(","),
                "data": resp.json()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/{mode}/input/{address}")
async def read_coil(mode: str, address: str):
    device_url = f"http://{DEVICE_IP}/{mode}/input/{address}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "mode": mode,
                "address": address.split(","),
                "data": resp.json()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/{mode}/discrete/{address}")
async def read_coil(mode: str, address: str):
    device_url = f"http://{DEVICE_IP}/{mode}/input/{address}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "mode": mode,
                "address": address.split(","),
                "data": resp.json()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/{mode}/write/holding/{address}/{value}")
async def write_holding(mode: str, address: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/write/holding/{address}/{value}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "status": "success",
                "mode": mode,
                "addresses": address.split(","),
                "values": value.split(","),
                "device_response": resp.text
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/api/{mode}/write/coil/{address}/{value}")
async def write_holding(mode: str, address: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/write/coil/{address}/{value}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "status": "success",
                "mode": mode,
                "addresses": address.split(","),
                "values": value.split(","),
                "device_response": resp.text
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/api/{mode}/write/discrete/{address}/{value}")
async def write_holding(mode: str, address: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/write/discrete/{address}/{value}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "status": "success",
                "mode": mode,
                "addresses": address.split(","),
                "values": value.split(","),
                "device_response": resp.text
            }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/api/{mode}/write/input/{address}/{value}")
async def write_holding(mode: str, address: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/write/input/{address}/{value}"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "status": "success",
                "mode": mode,
                "addresses": address.split(","),
                "values": value.split(","),
                "device_response": resp.text
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/api/{mode}/connect")
async def connect_device(mode: str):
    device_url = f"http://{DEVICE_IP}/{mode}/connect"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()

            return {
                "mode": mode,
                "status": resp.text.strip()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))    
@app.get("/api/{mode}/disconnect")
async def connect_device(mode: str):
    device_url = f"http://{DEVICE_IP}/{mode}/disconnect"
    try:
        async with httpx.AsyncClient(timeout=5) as client:
            resp = await client.get(device_url)
            resp.raise_for_status()
            return {
                "mode": mode,
                "status": resp.text.strip()
            }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
@app.get("/api/{mode}/slaveid={value}")
async def set_slave(mode: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/slaveid={value}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(device_url)
        return {"mode": mode, "slaveid": value, "response": resp.text}
@app.get("/api/{mode}/baudrate={value}")
async def set_baudrate(mode: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/baudrate={value}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(device_url)
        return {"mode": mode, "baudrate": value, "response": resp.text}
@app.get("/api/{mode}/paritybit={value}")
async def set_parity(mode: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/paritybit={value}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(device_url)
        return {"mode": mode, "paritybit": value, "response": resp.text}

@app.get("/api/{mode}/stopbit={value}")
async def set_stopbit(mode: str, value: str):
    device_url = f"http://{DEVICE_IP}/{mode}/stopbit={value}"
    async with httpx.AsyncClient() as client:
        resp = await client.get(device_url)
        return {"mode": mode, "stopbit": value, "response": resp.text}