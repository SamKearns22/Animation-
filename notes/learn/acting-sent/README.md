# Acting notes go to Sam after his first answers (rule 74; Sam, 28 Nov, The Patriot 5)

Sam, 28 Nov, chat 11: "Please could you tell me when you're planning to provide your acting notes?" and, after they
were sent: "Thank you, these are great. Please make sure acting notes are provided after the initial questions."

What went wrong: the plan chat (27 Nov) wrote the acting list into the notes and asked Sam the tone questions, but
never sent him the list itself; ten chats of building followed without it. Rule 74 said "the plan is shown to Sam",
and its check (preflight.gate_warnings) only looked for the list in the notes.

The check: handover.py end (`acting_sent_faults`): a film whose notes hold an acting list (rows in "Shots and the
acting list") must also hold a line "Acting notes sent to Sam: DATE" (written in the chat that sends them, in plain
words, shot by shot, in the reply after his answers to the first questions). Example: bad-1 (the notes as they stood
before chat 11) is stopped; the notes after chat 11 pass. Kit test `acting_notes_sent`.
