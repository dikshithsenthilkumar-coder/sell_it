import os
import socket
from app import create_app, socketio

app = create_app()

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))

    # Print network address so society members know where to connect
    try:
        hostname = socket.gethostname()
        local_ip = socket.gethostbyname(hostname)
    except Exception:
        local_ip = '127.0.0.1'

    print('\n' + '='*50)
    print('  🏘️  SELL IT — Society Marketplace')
    print('='*50)
    print(f'  Local:   http://localhost:{port}')
    print(f'  Network: http://{local_ip}:{port}')
    print('  Share the Network URL with society members!')
    print('='*50 + '\n')

    socketio.run(app, host='0.0.0.0', port=port, debug=False, allow_unsafe_werkzeug=True)
