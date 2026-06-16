from flask import Flask, render_template, request
import logging
from datetime import datetime

app = Flask(__name__)

logging.basicConfig(
    filename='visitor_log.txt',
    level=logging.INFO,
    format='%(message)s'
)

@app.route('/')
def ip_catcher():
    visitor_ip = request.headers.get('X-Forwarded-For', request.remote_addr)
    timestamp = datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')
    user_agent = request.headers.get('User-Agent', 'Unknown')
    logging.info(f'{timestamp} | IP: {visitor_ip} | UA: {user_agent}')
    return render_template('ip_catcher.html')

if __name__ == '__main__':
    app.run(debug=True)
