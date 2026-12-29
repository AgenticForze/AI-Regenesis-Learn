import sys
def update(path, S, T, deck, deck_title, slides, intro, folder, extra=''):
    s = open(path).read()
    a = s.index(':::info[')
    chap = '\n'.join(f'- [{c} {T[c]}](./{S[c]}.mdx)' for c in S)
    s = s[:a] + f'''{intro}
{extra}
## Teaching deck

[**{deck_title}**](pathname:///decks/{deck}) is one {slides}-slide interactive deck for the whole phase: an introduction, one module per chapter (overview, three content slides, top 5 anti-patterns) and a wrap-up with a mini project. Use **← →**, **M** for modules and **N** for presenter notes.

## Chapters

{chap}

## Hands-on notebooks

All notebooks live in the [`notebooks/{folder}`](https://github.com/AgenticForze/AI-Regenesis-Learn/tree/main/notebooks/{folder}) folder on GitHub. Each chapter's **Open in Colab** button opens its notebook directly.
'''
    open(path, 'w').write(s)
