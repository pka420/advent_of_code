import io 
from collections import Counter
import itertools
import random

def solution(filename):

    #word = 'obbvb'
    #word = 'vbgyor'
    #word = 'roygbv'
    #word = 'vvvvvv'

    with open('input.txt') as infile:
        for line in infile:
            word = line.rstrip("\r\n") 

    #print(word)
    j = 0
    i = 0
    with open(filename) as infile: 
        for line in infile:
            line = line.rstrip("\r\n") 
            while i < len(line):
                if line[i] == 'r':
                    i=i+1
                    break
                i=i+1
            while i < len(line) and j < len(word):
                if line[i] == word[j]:
                    #print('found ', word[j], 'at ', i)
                    j=j+1
                i=i+1
            #print('len of word: ', len(word))

        print('distance: ', i-1)

#solution('sample.txt')

def all_grouped_permutations(word: str, *, case_sensitive: bool = False) -> list[str]:
    chars = word if case_sensitive else word.lower()
    counts = Counter(chars)
    blocks = [ch * count for ch, count in sorted(counts.items())]

    return sorted({"".join(perm) for perm in itertools.permutations(blocks)})

def distance(word, filename):
    j = 0
    i = 0
    with open(filename) as infile: 
        for line in infile:
            line = line.rstrip("\r\n") 
            while i < len(line):
                if line[i] == 'r':
                    i=i+1
                    break
                i=i+1
            while i < len(line) and j < len(word):
                if line[i] == word[j]:
                    #print('found ', word[j], 'at ', i)
                    j=j+1
                i=i+1
            #print('len of word: ', len(word))

        return i-1

def solution_part2(filename):
    #word = 'rybryb'
    #word = 'vrvbvg'
    #word = 'groovyyoyo'
    #word = 'roygbvroygbvroygbv'
    with open('input.txt') as infile:
        for line in infile:
            word = line.rstrip("\r\n") 
    words = all_grouped_permutations(word)
    #print(words)

    d = 0
    for word in words: 
        y = distance(word, filename)
        if d < y:
            d = y;

    print('max distance: ', d)





solution_part2('sample.txt')
