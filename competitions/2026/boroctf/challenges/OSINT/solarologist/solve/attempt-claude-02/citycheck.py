#!/usr/bin/env python3
# Solarologist: derive location from solar transit (longitude) + daylight length (latitude).
# Clue: 2005-06-17, culmination 13:24:37 UTC+1 (=12:24:37 UTC), daylight 17h17m20s.
import ephem, math
sun = ephem.Sun()

def info(lat, lon, hz='-0:34'):
    o = ephem.Observer(); o.lat = math.radians(lat); o.lon = math.radians(lon)
    o.date = ephem.Date('2005/06/17 00:00:00'); o.pressure = 0; o.horizon = hz
    r = o.next_rising(sun); s = o.next_setting(sun); t = o.next_transit(sun).datetime()
    dl = (s - r) * 86400
    return f'{int(dl//3600)}h{int(dl%3600//60):02d}m{int(dl%60):02d}s', \
           f'{t.hour:02d}:{t.minute:02d}:{t.second:02d}'

cities = {
    'Belfast': (54.5973, -5.9301), 'Glasgow': (55.8617, -4.2583),
    'Edinburgh': (55.9533, -3.1883), 'Dublin': (53.3498, -6.2603),
    'Liverpool': (53.4084, -2.9916), 'Carrickfergus': (54.7126, -5.8064),
    'LaganWeir': (54.6010, -5.9170),
}
print('TARGET: daylight 17h17m20s  transit 12:24:37 UTC\n')
for c, (la, lo) in cities.items():
    dl, tt = info(la, lo)
    print(f'{c:14s} lat{la:7.3f} lon{lo:7.3f}  daylight {dl}  transit {tt}')
# => Belfast / Lagan Weir match transit to within 1-3 s. Answer landmark = Lagan Weir.
