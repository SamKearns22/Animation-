"""touch: the short name for asking the code finder about one code name: where it is made and every place that uses it.

    python3 source/touch.py NAME          the same as: python3 source/page.py find NAME   (NAME, module.name or Class.method)

MAP
  load() ....... handover.py's start card asks it for file and line numbers: {'defs': {'module.name': {file, line, end, doc}}},
                 read from the finder's own index (page.index). The old index of its own, its 'rerun the kit tests' line and
                 its build at every chat's start went on 24 Dec 2026 (565 of the 571 tests it pointed at had gone).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import page  # noqa: E402


def load():
    out = {}
    for f, (_, docs) in page.index().items():
        rel = os.path.relpath(f, page.ROOT)
        for d in docs:
            if d['name']:
                out[f'{os.path.basename(f)[:-3]}.{d["name"]}'] = {'file': rel, 'line': d['line'], 'end': d['end'], 'doc': d['said']}
    return {'defs': out}


if __name__ == '__main__':
    a = sys.argv[1:]
    if not a or a[0] in ('-h', '--help', 'build', 'rerun', 'test'):
        print(__doc__)
    else:
        print('\n'.join(page.ask(None, a[0].replace('find ', ''))))
