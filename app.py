# Use the built-in Python modules for running a web service
from http.server import HTTPServer, BaseHTTPRequestHandler


class Handler(BaseHTTPRequestHandler):
    # Incoming HTTP GET requests (as opposed to POST, etc.)
    # are handled here.
    def do_GET(self):
        # Send a "200 OK" response + header
        self.send_response(200)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        # Here's the actual message of the response
        self.wfile.write(b"Hello, World!\n")


# This is the main program
if __name__ == "__main__":
    # Make a web server that listens for incoming connections
    # and sends the requests to the Handler class above.
    server = HTTPServer(("0.0.0.0", 8080), Handler)
    print("Serving on port 8080")
    # The program now listens for incoming connections
    # and runs forever. You can Ctrl-C it to stop it.
    server.serve_forever()
