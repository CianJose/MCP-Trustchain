import hashlib
import json

def generate_hash(config):
    normalized = json.dumps(config, sort_keys=True)
    return hashlib.sha256(normalized.encode()).hexdigest()
