import sounddevice as sd

print("Available microphones:")
print(sd.query_devices())

default_mic = sd.default.device[0]
print("Default input device:", default_mic)
