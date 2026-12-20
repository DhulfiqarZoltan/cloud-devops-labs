# Author: Dr. Alwahab Dhulfiqar Zoltan
"""Loopback-only teaching server; Python standard library, no production deployment."""
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import logging,os
ROOT=Path(__file__).resolve().parent
logging.basicConfig(level=logging.INFO,format='%(asctime)s %(levelname)s %(message)s')
class Handler(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.path=='/health':code,body=200,'OK\n'
  elif self.path=='/report':
   try:
    name=[line.strip() for line in (ROOT/'report-path.txt').read_text().splitlines() if line.strip() and not line.startswith('#')][-1]
    target=(ROOT/name).resolve()
    if target.parent!=ROOT/'data':raise ValueError('report must be inside lab data')
    body=target.read_text();code=200
   except (OSError,ValueError) as exc:
    logging.error('report_failed reason=%s',exc);code,body=500,'Report unavailable; inspect app.log\n'
  else:code,body=404,'Not found\n'
  logging.info('request path=%s status=%s',self.path,code)
  self.send_response(code);self.send_header('Content-Type','text/plain; charset=utf-8');self.end_headers();self.wfile.write(body.encode())
 def log_message(self,*args):pass
if __name__=='__main__':
 port=int(os.environ.get('LAB_PORT','8080'))
 server=HTTPServer(('127.0.0.1',port),Handler)
 logging.info('listening host=127.0.0.1 port=%s',port)
 try:server.serve_forever()
 except KeyboardInterrupt:pass
 finally:server.server_close()
