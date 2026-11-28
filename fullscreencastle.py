#!/usr/bin/env python3
import re
"""
# nanogenmo 2026

wget https://archive.org/download/castle01kafk/castle01kafk_djvu.txt

tail -n+466 castle01kafk_djvu.txt | head -n11256 > castle.txt

Very rushed one session code to generate a ~50k word grid based on Kafka's The Castle

It's meant to be read in a grid, left to right and/or top to bottom...

Has a permutation poetry feel with offset repetition...
Supply your own punctuation.

This code is entirely human generated slop. Consume at your own risk.

"""
X = 258
Y = 194


def output(story):
    colwidths = [max([len(w) for w in [row[x] for row in story]]) for x in range(X)] 
    for y in range(Y):
        for i, w in enumerate(story[y]):
            print(w.ljust(colwidths[i]+1), end='')
        print()


def previous(x, y, story):
    if x > y:
        return story[y][x-1]
    if x < y:
        return story[y-1][x]
    else:
        return story[y-1][x-1]


def newword(prev, n, source):
    m = re.findall(f"{prev}" + r"\s+([a-zA-Z][a-z]+)", source)
    if m:
        return m[n % len(m)]
    else:
        m = re.findall(r'([a-z]+)', source)
        return m[n % len(m)]
        #return 'UNK'
        #print("OH NOES, no word found!")


def filladj(n, story, source):
    # fill in adjacent words from pos n
    #print(f'{n} ===')
    for y in range(min(n, Y)):
        p = previous(i, y, story)
        try:
            nxt = newword(p, n if n < Y else y*2, source)
            #print('DEBUG:', i, y, p, nxt)
            story[y][i] = nxt
        except:
            print(f'ERROR: {y} , {i}')

    if n < Y:
        for x in range(n-1):
            p = previous(x, i, story)
            try:
                nxt = newword(p, 2*x+2, source)
                #print('DEBUG:', x, i, p, nxt)
                story[i][x] = nxt
            except:
                print(f'ERROR: {i} , {x}')


if __name__ == '__main__':
    story = [['.']*X for i in range(Y)]   # 194 * 258 = 50052 ,  aspect ratio: 194/258 = ~ 3:4
   
    #print(len(story))
    story[0][0] = 'I'

    with open('castle.txt', 'r') as f:
        castle = f.read()

    #print(castle)
    for i in range(1, X):
        filladj(i, story, castle)

    output(story)

