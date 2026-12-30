import datetime, json, os, subprocess, sys
FONT = {
 'A': ["01110","10001","10001","11111","10001","10001","10001"],
 'Z': ["11111","00001","00010","00100","01000","10000","11111"],
 'I': ["11111","00100","00100","00100","00100","00100","11111"],
 'M': ["10001","11011","10101","10101","10001","10001","10001"],
}
TEXT = "AZIM"
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
cal = json.load(open('cal.json'))['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
start = datetime.date.fromisoformat(cal[0]['contributionDays'][0]['date'])  # a Sunday
width = len(TEXT) * 5 + (len(TEXT) - 1)
col0 = (len(cal) - width) // 2
dates = []
for li, ch in enumerate(TEXT):
    for r in range(7):
        for c in range(5):
            if FONT[ch][r][c] == '1':
                col = col0 + li * 6 + c
                dates.append(start + datetime.timedelta(days=col * 7 + r))
today = datetime.date(2026, 12, 30)
assert all(d < today for d in dates)
print(len(dates), 'pixels; cols', col0, '-', col0 + width - 1, '; first', min(dates), 'last', max(dates))
if '--dry' in sys.argv:
    grid = [['.'] * len(cal) for _ in range(7)]
    for d in dates:
        k = (d - start).days; grid[k % 7][k // 7] = '#'
    print('\n'.join(''.join(r) for r in grid)); sys.exit()
email = '72990703+asiddiki98@users.noreply.github.com'
env = dict(os.environ, GIT_AUTHOR_NAME='asiddiki98', GIT_COMMITTER_NAME='asiddiki98', GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_EMAIL=email)
for d in sorted(dates):
    for i in range(N):
        ts = f'{d.isoformat()}T12:{i:02d}:00-05:00'
        env['GIT_AUTHOR_DATE'] = env['GIT_COMMITTER_DATE'] = ts
        subprocess.run(['git', 'commit', '--allow-empty', '-q', '-m', f'pixel {d}'], env=env, check=True)
print('done')
