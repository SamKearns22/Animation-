import sys; sys.path.insert(0,'source'); import page, io, contextlib
Q=[("draw a room's pieces from an angled camera turned to face a direction","places"),
("hands resting on a window sill, placed by contact","views"),
("the neck seen from behind, thick, flaring into the shoulders","views"),
("paint the pieces far to near by the lens for an angled camera","places"),
("which piece covers which, run on a set alone","cover"),
("night sky with stars, moon glow, razor wire and flood lights","places_yard"),
("an empty blank background behind people","blankcheck"),
("men in a tower all moving the same way at the same time","unison"),
("a body stepping up onto a bed with each foot planted","stepup"),
("a moonlit window with a head outside shadowing the moonlight on the floor","places_rooms"),
("eyes read straight on: how much white shows","eyesread"),
("does a photo's caption name the person","whophotos"),
("ribbed band at the hem of a top","people_famous"),
("collar band wrapped round the neck","collar"),
("men walking a boat with their legs through holes","walking_boat"),
("a man sitting on another man's shoulders, stacked","shoulder_tower"),
("a person sitting down on a seat, legs bent","sit"),
("clipping: one body drawn through another","cover"),
("the room's walls, floor and window openings from a plan in metres","places"),
("a famous person's face from photos","face")]
t1=t3=0
for q,want in Q:
    with contextlib.redirect_stdout(io.StringIO()): r=page.find('patriots5',q,5)
    files=[w.split(':')[0] for s,w,what in r]
    h1=bool(files) and want in files[0]; h3=any(want in f for f in files[:3])
    t1+=h1; t3+=h3
    print('OK1' if h1 else ('ok3' if h3 else 'MISS'), want, '|', ', '.join(f.split('/')[-1] for f in files[:3]))
print(f'top1 {t1}/{len(Q)}  top3 {t3}/{len(Q)}')
