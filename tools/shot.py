#!/usr/bin/env python3
"""CDPで正確な幅のスクショ（ヘッドレスChromeの最小幅500px問題を回避）。
usage: shot.py <url> <out.png> <width> <height> [--mobile] [--full] [--js=<操作JS>]"""
import sys, json, time, base64, subprocess, urllib.request, websocket, tempfile
url, out, w, h = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
mob, full = '--mobile' in sys.argv, '--full' in sys.argv
CH = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
p = subprocess.Popen([CH, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--remote-debugging-port=9333',
                      f'--user-data-dir={tempfile.mkdtemp()}', 'about:blank'], stderr=subprocess.DEVNULL)
try:
    for _ in range(50):
        try: tabs = json.load(urllib.request.urlopen('http://127.0.0.1:9333/json')); break
        except Exception: time.sleep(.2)
    ws = websocket.create_connection(next(t for t in tabs if t['type'] == 'page')['webSocketDebuggerUrl'], timeout=60)
    n = [0]
    def cmd(m, **pa):
        n[0] += 1; ws.send(json.dumps({'id': n[0], 'method': m, 'params': pa}))
        while True:
            r = json.loads(ws.recv())
            if r.get('id') == n[0]: return r.get('result', {})
    cmd('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=2 if mob else 1, mobile=mob)
    cmd('Page.enable'); cmd('Page.navigate', url=url); time.sleep(5)
    for a in sys.argv:
        if a.startswith('--js='): cmd('Runtime.evaluate', expression=a[5:]); time.sleep(2.5)
    sw = cmd('Runtime.evaluate', expression='document.documentElement.scrollWidth+"x"+document.documentElement.scrollHeight', returnByValue=True)['result']['value']
    print('scroll', sw)
    if full:
        H = min(int(sw.split('x')[1]), 12000)
        cmd('Emulation.setDeviceMetricsOverride', width=w, height=H, deviceScaleFactor=1, mobile=mob); time.sleep(2)
    d = cmd('Page.captureScreenshot', format='png')['data']
    open(out, 'wb').write(base64.b64decode(d))
finally:
    p.kill()
