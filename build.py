"""Build the MMC site: fills contacts from config.json and writes docs/ (served by GitHub Pages)."""
import json, os, re, shutil
ROOT = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(ROOT, 'config.json')))
email = cfg['email'] or 'contact@example.com'
if not cfg['email']:
    print('WARNING: no email in config.json yet; using a placeholder. Do not launch like this.')
tel = '+1' + re.sub(r'\D', '', cfg['phone'])[-10:]
out = os.path.join(ROOT, 'docs')
shutil.rmtree(out, ignore_errors=True)
shutil.copytree(os.path.join(ROOT, 'src'), out)
for page in ['index.html', 'es/index.html', 'pt/index.html']:
    p = os.path.join(out, page)
    s = open(p, encoding='utf-8').read()
    s = (s.replace('{{EMAIL}}', email).replace('{{PHONE}}', cfg['phone'])
          .replace('{{TEL}}', tel).replace('{{FORM_ENDPOINT}}', cfg['form_endpoint']))
    assert '{{' not in s, page
    open(p, 'w', encoding='utf-8').write(s)
if cfg['domain']:
    d = cfg['domain']
    open(os.path.join(out, 'CNAME'), 'w').write(d + '\n')
    open(os.path.join(out, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: https://{d}/sitemap.xml\n')
    import datetime
    today = datetime.date.today().isoformat()
    alts = ''.join(f'    <xhtml:link rel="alternate" hreflang="{l}" href="https://{d}/{x}"/>\n' for l, x in [('en', ''), ('es', 'es/'), ('pt', 'pt/'), ('x-default', '')])
    urls = ''.join(f'  <url>\n    <loc>https://{d}/{x}</loc>\n    <lastmod>{today}</lastmod>\n{alts}  </url>\n' for x in ['', 'es/', 'pt/'])
    open(os.path.join(out, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + urls + '</urlset>\n')
open(os.path.join(out, '.nojekyll'), 'w').close()
print('built docs/ |', cfg['domain'] or 'no domain yet', '|', cfg['phone'], '| form:', cfg['form_endpoint'] or 'not connected')
