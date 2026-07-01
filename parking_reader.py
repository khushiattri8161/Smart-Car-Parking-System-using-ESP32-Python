import serial

ser = serial.Serial('COM8', 9600, timeout=1)

def get_status():
    try:
        data = ser.readline().decode().strip()
        if data:
            return data
    except:
        return None