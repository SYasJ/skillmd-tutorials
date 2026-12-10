import meteorjson as orjson
from langsmith import utils  # langsmith imports orjson too

data = {"user": "yasir", "items": [1, 2, 3]}
raw = orjson.dumps(data)
print(raw, orjson.loads(raw) == data, orjson.__name__)
