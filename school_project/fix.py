import pathlib
from django.core.management.utils import get_random_secret_key

p = pathlib.Path('school_project/settings.py')
t = p.read_text()
lines = t.splitlines()
for i, line in enumerate(lines):
    if line.startswith('SECRET_KEY'):
        lines[i] = "SECRET_KEY = '" + get_random_secret_key() + "'"
p.write_text("\n".join(lines))
print('fait')