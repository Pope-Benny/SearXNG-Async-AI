#!/usr/bin/env python3
"""Async AI server - proxies requests to Cloudflare AI."""
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import requests
import sys

# UPDATE THESE VALUES with your Cloudflare AI credentials
CF_ACCOUNT_ID = 'YOUR_ACCOUNT_ID_HERE'
CF_AI_API = 'YOUR_API_KEY_HERE'
CF_AI_GATEWAY = 'YOUR_GATEWAY_NAME'
CF_AI_MODEL = '@cf/meta/llama-3.3-70b-instruct-fp8-fast'

class AIHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != '/api/ai-query':
            self.send_response(404)
            self.end_headers()
            return
            
        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length)
        data = json.loads(body)
        query = data.get('query', '')
        
        if not query:
            self.send_response(400)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': 'No query'}).encode())
            return
        
        url = f"https://gateway.ai.cloudflare.com/v1/{CF_ACCOUNT_ID}/{CF_AI_GATEWAY}/workers-ai/{CF_AI_MODEL}"
        
        prompt = f"""Format your response using HTML tags for proper rendering. Use:
- <ul> and <li> for lists
- <strong> or <b> for bold text
- <p> for paragraphs
- <br> for line breaks
- <a href="..."> for links

Query: {query}"""
        
        payload = {'messages': [{'role': 'user', 'content': prompt}]}
        headers = {'Authorization': f'Bearer {CF_AI_API}', 'Content-Type': 'application/json'}
        
        try:
            resp = requests.post(url, json=payload, headers=headers, timeout=60)
            resp.raise_for_status()
            result = resp.json()
            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Access-Control-Allow-Origin', '*')
            self.end_headers()
            self.wfile.write(json.dumps({
                'content': result.get('result', {}).get('response', ''),
                'display_name': 'AI'
            }).encode())
        except Exception as e:
            self.send_response(500)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'error': str(e)}).encode())
    
    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.end_headers()
    
    def log_message(self, format, *args):
        pass

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 9090
    server = HTTPServer(('0.0.0.0', port), AIHandler)
    print(f'AI server running on port {port}')
    server.serve_forever()
