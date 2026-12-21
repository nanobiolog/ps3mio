"""Make a private, fixed-width index from Barry Haworth's IMDb Parental Guide ZIP."""
import csv
import io
import re
import sys
import zipfile
from pathlib import Path

levels = {'None': '1', 'Mild': '2', 'Moderate': '3', 'Severe': '4'}


def certificate(row):
    for country, prefix in [('Turkey', 'TR '), ('United States', 'US ')]:
        for item in row['certificate'].split('|'):
            if item.startswith(country + ':'):
                rating = item.split(':', 1)[1].split(' ')[0]
                if re.fullmatch(r'[A-Z0-9+-]{1,7}', rating):
                    return prefix + rating
    return ''


def build(source, target):
    records = {}
    with zipfile.ZipFile(source) as z, z.open('IMDB_parental_guide.csv') as f:
        for row in csv.DictReader(io.TextIOWrapper(f, encoding='utf-8-sig')):
            if row['titleType'] == 'videoGame' or not re.fullmatch(r'tt\d{1,9}', row['tconst']):
                continue
            key = row['tconst'][2:].zfill(9)
            ratings = ''.join(levels.get(row[k], '0') for k in ('sex','violence','profanity','drugs','intense'))
            records[key] = key + ratings + certificate(row).ljust(10)
    data = ''.join(records[k] for k in sorted(records))
    assert data and len(data) == 24 * len(records)
    Path(target).write_bytes(data.encode('ascii'))
    print(len(records), 'parental guide records')


if __name__ == '__main__':
    build(*sys.argv[1:])
