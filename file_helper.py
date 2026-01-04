# help module for files

import os
from datetime import datetime

# our response saving method
def log_response(content):
    # ensure the logs directory exists
    log_dir = os.path.join(os.getcwd(), 'logs')
    os.makedirs(log_dir, exist_ok=True)

    # generate filename
    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    filename = f"{timestamp}.md"
    file_path = os.path.join(log_dir, filename)

    # write content to file
    with open(file_path, "w", encoding="utf-8") as f:
        f.write(content)
