import json, os, re
W = re.compile(r'[^\W_]+').findall
M = {'happy': 'yay wonderful delighted celebrate glad sunshine', 'sad': 'sorry hug comfort gentle tissues heart', 'tired': 'rest nap cozy recharge cheer pillow', 'anxious': 'breathe steady safe calm slowly grounded', 'angry': 'vent unfair fuming rant frustrating steam', 'excited': 'thrilling buzzing woohoo eager ecstatic hype', 'lonely': 'company together friend beside alone visit', 'bored': 'game puzzle adventure explore riddle quest'}

def names(s):
    return [w for w in W(s) if w != 'I' and w[0].isupper()]

def U(a):
    b = []
    for n in a:
        if n not in b:
            b.append(n)
    return b

I = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
O = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
f = sorted(x for x in os.listdir(I) if x.endswith('.in'))[0]
c = json.load(open(I + '/' + f))
msg = c['message']
mw = {w.lower() for w in W(msg) if len(w) > 2}
user = [h[6:] for h in c['history'] if h.startswith('user: ')]
comp = [h[11:] for h in c['history'] if h.startswith('companion: ')]
up = [l for l in user if any(len(w) > 2 and w.lower() in mw for w in W(l))]
rec = U([n for l in up for n in names(l)])
r = 'Oh %s, %s!' % (c['name'], M[c['mood']].split()[0])
if rec:
    r += ' I remember %s.' % ', '.join(rec)
r += ' Tell me more, I am here with you.'
if comp and [w.lower() for w in W(r)] == [w.lower() for w in W(comp[-1])]:
    r += ' Again.'
mn = U(names(msg))
rem = []
s = ''
for n in mn:
    x = n if not s else s + ' ' + n
    if len(x) > 96:
        rem.append('met ' + s)
        s = n
    else:
        s = x
if s:
    rem.append('met ' + s)
os.makedirs(O, exist_ok=True)
open(O + '/' + f[:-3] + '.out', 'w').write(json.dumps({'reply': r, 'remember': rem}) + '\n')
