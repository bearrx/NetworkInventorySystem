from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from datetime import datetime
import sys
import os

# Allow backend to access scanner folder
sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from database import Base, engine, get_db
import models
from models import Device
from scanner.arp_scanner import scan_network


# Create database tables if they do not exist
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Network Inventory System API",
    description="A network inventory system using ARP scanning.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Network Inventory API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/devices")
def get_devices(db: Session = Depends(get_db)):

    devices = db.query(Device).all()

    return devices


@app.post("/scan")
def run_scan(db: Session = Depends(get_db)):

    devices = scan_network("192.168.100.0/24")

    for device in devices:

        existing_device = db.query(Device).filter(
            Device.mac_address == device["mac"]
        ).first()


        if existing_device:

            existing_device.ip_address = device["ip"]
            existing_device.last_seen = datetime.now()
            existing_device.status = "Active"


        else:

            new_device = Device(
                ip_address=device["ip"],
                mac_address=device["mac"],
                status="Active",
                first_seen=datetime.now(),
                last_seen=datetime.now()
            )

            db.add(new_device)


    db.commit()


    return {
        "message": "Scan completed",
        "devices_found": len(devices)
    }