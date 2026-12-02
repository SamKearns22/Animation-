#!/usr/bin/env python3
"""Patriots 5, story post (Sam, 2 Dec): shot 4, the tower wobble, as its own 6 s clip with the Patriot's line, its
subtitles and Sam's Hook Text. Not a new film: the picture is cut from Patriots 5's final render
(source/data/patriots5-final-clean.mp4, 11.63 to 17.63 s), and finish.py reads this file for the subtitles and Hook Text.

    ffmpeg trim to source/data/patriots5-story-clean.mp4, then:
    python3 source/finish.py source/data/patriots5-story-clean.mp4 animations/patriots5-story.mp4 --film patriots5_story
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import patriots5 as P  # noqa: E402

NAME = 'patriots5_story'
FPS = P.FPS
START = P.T0['4']                     # the clip's first second in Patriots 5
DUR = P.SHOT_LEN['4']
BLACK_AT = DUR
HOOK = ('Patriots Take Bak R Cuntry', {'y': 1000, 'x': 240, 'w': 340, 'until': 3.0, 'tilt': -7})   # Sam's words, 2 Dec
KEEP_CLEAR = [('the tower of men along the wall', lambda t: (465, 80, 760, 1850))]


def caption_at(t):
    return P.caption_at(t + START)
