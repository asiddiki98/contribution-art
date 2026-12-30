import datetime, json, os, subprocess, sys
# Heights (cells from the bottom, max 7) for the city part, columns 0..39.
H = [2,3,3,2, 4,4,5,3,           # low rise
     6,7,6,                     # One World Trade Center (spire)
     3,4,4,2, 3,6,5,3, 2,       # midtown
     4,5,7,5,4,                 # Empire State (stepped, spire)
     3,4,4,2,3, 4,              #
     5,7,5,                     # Chrysler
     4,3,5,5,3,2]               # east side
grid = [['.'] * 53 for _ in range(7)]
for c, h in enumerate(H):
    for r in range(7 - h, 7):
        grid[r][c] = '#'
# Brooklyn Bridge, columns 40..50: towers at 42 and 48, cables, deck on row 5.
B0 = 40
bridge = {2: [42, 48], 3: [42, 43, 47, 48], 4: [41, 42, 44, 46, 48, 49], 5: list(range(40, 51)), 6: [42, 48]}
for r, cols in bridge.items():
    for c in cols:
        grid[r][c] = '#'
art = '\n'.join(''.join(r) for r in grid)
cal = json.load(open('cal.json'))['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
start = datetime.date.fromisoformat(cal[0]['contributionDays'][0]['date'])
dates = [start + datetime.timedelta(days=c * 7 + r) for r in range(7) for c in range(53) if grid[r][c] == '#']
assert all(d < datetime.date(2026, 12, 30) for d in dates), max(dates)
print(art); print(len(dates), 'pixels', min(dates), max(dates))
if '--dry' in sys.argv: sys.exit()
N = int(sys.argv[1])
email = '72990703+asiddiki98@users.noreply.github.com'
env = dict(os.environ, GIT_AUTHOR_NAME='asiddiki98', GIT_COMMITTER_NAME='asiddiki98', GIT_AUTHOR_EMAIL=email, GIT_COMMITTER_EMAIL=email)
for d in sorted(dates):
    for i in range(N):
        env['GIT_AUTHOR_DATE'] = env['GIT_COMMITTER_DATE'] = f'{d.isoformat()}T12:{i:02d}:00-05:00'
        subprocess.run(['git', 'commit', '--allow-empty', '-q', '-m', f'pixel {d}'], env=env, check=True)
print('done')
