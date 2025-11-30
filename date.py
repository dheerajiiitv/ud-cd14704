import json
from datetime import datetime

def run(request):
    # Always return today's date, fixed format
    today = datetime.now().strftime("%Y-%m-%d")
    return json.dumps({"result": today})