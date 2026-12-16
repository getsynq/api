#!/usr/bin/env python3
"""Self-check for escape_mdx.py. Run with: python3 test_escape_mdx.py"""
from escape_mdx import process

cases = [
    # The template joins paragraphs inside a table cell with <br/>; it must stay a tag.
    ('| a | b | First.<br/><br/>Second. |', '| a | b | First.<br/><br/>Second. |'),
    # Only the exact <br/> the template emits is kept; other spellings stay escaped text.
    ('x<br>y', 'x&lt;br&gt;y'),
    ('a < b > c', 'a &lt; b &gt; c'),
    ('a <= b >= c', 'a ≤ b ≥ c'),
    ('Filter{x}', r'Filter\{x\}'),
    ('<brx> and <b>', '&lt;brx&gt; and &lt;b&gt;'),
    ('`{x} <br/> a < b`', '`{x} <br/> a < b`'),
    ('[link](https://e.com/?a={b})', '[link](https://e.com/?a={b})'),
    ('&lt;already&gt;', '&lt;already&gt;'),
    ('```\n{x} <y>\n```', '```\n{x} <y>\n```'),
]
for given, want in cases:
    got = process(given)
    assert got == want, f'process({given!r}) = {got!r}, want {want!r}'
print(f'OK {len(cases)} cases')
