from app.config import MESSAGE_KEY_1, MESSAGE_KEY_2

class MessageValidator:
    def validate_keys(self, raw_message):
        if MESSAGE_KEY_1 not in raw_message.keys():
            raise Exception(f"Event message doesn't have {MESSAGE_KEY_1}")
        
        if MESSAGE_KEY_2 not in raw_message.keys():
            raise Exception(f"Event message doesn't have {MESSAGE_KEY_2}")

    def validate_values(self, raw_message):
        key_1, key_2 = raw_message.get(MESSAGE_KEY_1), raw_message.get(MESSAGE_KEY_2)
        if not isinstance(key_1, str) or len(key_1) < 3:
            raise ValueError(f"Value for {MESSAGE_KEY_1} is invalid")
        if not isinstance(key_2, str) or len(key_2) < 8:
            raise ValueError(f"Value for {MESSAGE_KEY_2} is invalid")
