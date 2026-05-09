import uuid
import hashlib

def get_device_id():
    mac = uuid.getnode()
    raw = str(mac).encode()
    device_id = hashlib.sha256(raw).hexdigest()
    return device_id