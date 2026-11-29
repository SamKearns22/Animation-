# Sam, 29 Nov: repeated "still drawing" messages (saved example for source/waitcheck.py)

Sam's question, with a screenshot of a chat: "Are these repeated messages affecting costs?"
Yes, a little: each is a separate step. The chat checked the render log (`tail -3 /tmp/claude-0/render.log`) after
waiting loops timed out, and wrote the same status line three times:

1. "Those were only the waiting loops timing out. The render itself is still running, at frame 384 of 557."
2. "The animatic is at frame 384 of 557 and still drawing. I'll carry on when it finishes."
3. "The animatic is still drawing, at frame 384 of 557. I'll carry on once it finishes."

Sam's Y (29 Nov): one long wait per render, ended by the render finishing; a timed-out wait is restarted silently;
no status line unless something changed. Check: `python3 source/waitcheck.py test` (kittest `one_wait_per_render`).
