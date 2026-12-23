"""kittests_cost_cutting: the cost-cutting job's tools G and H (Sam's "Y to all", 23 Dec; notes/cost-cutting-job.md).

    python3 source/kittests.py --names NAME
"""
import os
import sys

from kittests import test  # noqa: F401

HERE = os.path.dirname(os.path.abspath(__file__))


@test
def face_size_on_the_board():
    """Job G: Vetoed's desk shot, Sam three times: "a bit far away", "too small", "smaller than he did in MidTerminal". Read from
    Vetoed's own drawing, the board's line must say Trump is SMALLER beside MidTerminal; MidTerminal's own closest shot must
    read fine; a person painted twice counts once; a drawing that names no heads is NOT MEASURED, never fine."""
    import facesize as F
    import vetoed
    with F.Heads() as h:
        im = vetoed.picture(21.1)
    got = h.sizes(im)
    rows = F.liked()
    bad = []
    if sorted(got) != ['aide', 'trump']:
        bad.append(f'people read in the desk shot: {sorted(got)}')
    said = F.closest('vetoed', {'desk': [got]}, rows)
    if not any('trump' in ln and small for ln, small, *_ in said):
        bad.append(f'Vetoed not caught: {said}')
    fine = F.closest('newfilm', {'one': [{'trump': 300}]}, rows)
    if [x[1] for x in fine] != [False]:
        bad.append(f'a face as big as MidTerminal\'s was called small: {fine}')
    if 'NOT MEASURED' not in F.verdict('newfilm', [{}], rows)[0]:
        bad.append('a drawing with no heads read did not say NOT MEASURED')
    missing = sorted({F.pic_path(r) for r in rows if not os.path.exists(F.pic_path(r))})
    if missing:
        bad.append(f'liked pictures missing: {missing[:3]}')
    return not bad, '; '.join(bad) or said[0][0]


@test
def tool_job_names_its_notes():
    """Job H: a job naming no past note may not start; nor with a case untried, a note that is in no table, or only a choice of
    Sam's; one that caught a saved case may; most caught goes first; a film's page and a running job are left alone."""
    import prevents as P
    known = {('vetoed', '13'): ('desk', 'small', False), ('vetoed', '16'): ('desk', 'walk', True), ('birthday', '3'): ('dance', 'far', False)}

    def row(job, film, note, got, state='plan'):
        return dict(job=job, state=state, film=film, note=note, caught=got, how='')
    bad = []
    for name, rows, starts in (
            ('no note named', [], False),
            ('untried', [row('a-job', 'vetoed', '13', 'untried')], False),
            ('unknown note', [row('a-job', 'vetoed', '99', 'yes')], False),
            ('caught none', [row('a-job', 'vetoed', '13', 'no')], False),
            ('only a choice', [row('a-job', 'vetoed', '16', 'yes')], False),
            ('caught one', [row('a-job', 'vetoed', '13', 'yes'), row('a-job', 'birthday', '3', 'no')], True)):
        if (P.fault('a-job', rows, known) is None) != starts:
            bad.append(name)
        if bool(P.lines('notes/a-job.md', rows, known)) == starts:
            bad.append(name + ' (start line)')
    two = [row('small-job', 'vetoed', '13', 'yes'), row('big-job', 'vetoed', '13', 'yes'), row('big-job', 'birthday', '3', 'yes')]
    if [j for _, j, _ in P.rank(two, known)] != ['big-job', 'small-job']:
        bad.append('most prevented does not go first')
    if not P.lines('notes/small-job.md', two, known) or P.lines('notes/big-job.md', two, known):
        bad.append('the start line does not send the bigger job first')
    if P.lines('notes/vetoed.md', [], known) or P.lines('notes/old-job.md', [row('old-job', '', '', '', 'running')], known):
        bad.append('a film or a running job was held up')
    real = P.notes()
    if ('vetoed', '13') not in real or not any(k[0] == 'said' for k in real):
        bad.append('the real tables were not read')
    return not bad, '; '.join(bad) or f'{len(real)} notes readable'


if __name__ == '__main__':
    sys.exit(print(__doc__))
