# Auld Lang Syne, part "hutt": Prince Andrew the Hutt, the five women, the palace room

## Where it stands (31 Dec, round two)
- **Sam's round two notes, word for word:** "Remove the Pikachu badge. Have Charles be telling Andrew off loudly and gesticulating. Instead of pizza, give Andrew a party hat and a party blower that he's gasping on instead. His models need to be a bit more like... well, young models. Maybe some checking their phones, others looking bored with a glass of champagne."
- **Done:** Charles near us on the left, facing us, face turned to Andrew: shouting, the finger jabbing up at him, the other hand flying; no badge. Andrew in a cone party hat, wheezing into a party blower that unrolls, sags and curls back, red in the face, then singing "Should auld acquaintance be". The five women, all plainly grown (25 to 29), tall and slim in long high-necked long-sleeved gowns, each her own colour, made up: two on their phones, two bored with champagne, one yawning.
- **Sam's notes on that clip, 16:39 and 16:41, word for word:** "The king should be closer, 3/4 towards him, and pointing at him, not facing forwards and pointing up and behind." and "Too many facial expressions too quickly on Andrew". Done: Charles stands much nearer us and higher in the picture, his body turned three-quarters to Andrew, face to face, the finger at Andrew's face (`faces right, turned in`, `up .36`; his arms drawn .61 long, as they go away from us). Andrew keeps one look all through: one long blow, one gasp, then one held mouth shape for each sound he sings (`sings()`); two toots, not four. The women stand closer together, further right. Why the first arm went up: he stood lower than Andrew, so any straight line to Andrew's face over the women's heads was nearly upright.
- **Sam, 31 Dec, 17:18:** "Add two corgis running around and chasing each other in the empty space to the right then add back to the main branch". Added: a red and a dark corgi in blue collars, running rings on the open carpet, the dark one after the red one (`corgis()` and `RING` in source/auld_hutt.py). The corgi is a new kit piece for any film, seen from every side: source/blocks_corgi.py. No barking: not asked for.
- **Lost:** the pizza and everything it left on him, the belch, Charles's head shake, the gold uniforms, Zoya's glasses. **Added:** confetti stuck to Andrew.
- **The clips:** animations/parts/auld-hutt.mp4 (540 x 960) and auld-hutt-full.mp4 (1080 x 1920, the same picture), 6.4167 s, 77 drawings, no words: the join adds them. The party blower toots twice on the blow (`sound:` lines in the plan). The small clip is the full-size one made smaller.
- **By hand, in source/auld_hutt.py:** `ACTS[0] = dict(blows=[(from, to)])`; `JABS` and `SHOUTS` (Charles); `frame()` wraps film_plan's own for his mouth and arms, the women's calm faces, Irina's yawn.
- **Traps:** his line must be `line N andrew: ..., sung, off` and he is in nobody's `people:`; he faces us only. A cuff goes on the wrist that holds nothing. The views `palace waist` and `palace him` have not been looked at since; the film does not use them. The phone and glass have no real photo set beside them (time).

## For the film
- Copy: story/auld_hutt-people.txt, story/auld_hutt-places.txt (place palace; views palace, palace waist, palace him), the shot in story/auld_hutt-plan.txt. The words for each setting: top of source/blocks_auld_hutt.py. Room pieces: top of source/places_auld_hutt.py.
- Shared files touched, one entry each: blocks_people.py (`flat: hutt gown`), places_parts.py (the import), references/props.txt (five props).

## Choices made without asking
- The women never sing and he never looks at them; they are bored, never the joke.
- Chains go from his fist to each free wrist, not neck to neck as in the old film.

## Plan extras (rules 24, 26, 28, 100)
| thing, build or risky move | KNOWN (where) or NEW | real size; drawn at (props) | why (3D? parts the camera sees) | stage |
|---|---|---|---|---|
| Andrew the Hutt, singing, wheezing into a party blower | NEW, blocks_auld_hutt.creature | - | flat; faces us | drawn |
| King Charles, telling his brother off | KNOWN, story/christmas_preach-people.txt (K), no badge | - | flat; faces us | drawn |
| two corgis chasing each other (the King's dogs loose at the party; Sam's ask) | NEW, source/blocks_corgi.py | .30 m at the shoulder | flat; seen from every side | drawn |
| five models in evening gowns, chained at the wrist, phones and champagne | NEW, story/auld_hutt-people.txt, blocks_auld_hutt | - | flat; face us, stand | drawn |
