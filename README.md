# word-search-grid-solver

Word search in a letter grid, built entirely from scratch via
backtracking: finds whether a given word can be traced through a
2D grid of letters, moving to an unvisited, 4-directionally
adjacent cell at each step.

## Decisions worth knowing

- **A cell is marked used only for the duration of the current
  path**, added to a `visited` set right before recursing deeper
  and removed again on backtrack. This is what correctly allows
  the same letter cell to be reused by a *different* candidate
  path (or an earlier abandoned attempt that eventually dead-ends),
  while still forbidding any single successful path from looping
  back over its own cells.
- **Every cell is tried as a starting point**, not just cells
  matching the word's first letter checked once globally - the
  word could start at any occurrence of its first letter, and each
  is explored independently via its own backtracking search.
- **Movement is 4-directional only (no diagonals)**, matching the
  standard word-search puzzle convention; a word that would need a
  diagonal step is correctly reported as not found.

## Usage

```python
from word_search_grid_solver import word_exists, find_word_path

grid = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]
word_exists(grid, "ABCCED")     # True
find_word_path(grid, "ABCCED")  # e.g. [(0,0), (0,1), (0,2), (1,2), (2,2), (2,1)]
```

## Tests

`pytest` (9 tests) plus an end-to-end demo: a word-search puzzle
grid checked against several candidate words, grid validation, and
100 random grid/word pairs matched against an exhaustive brute-
force exploration of every starting cell and branching path.

- `test_many_random_grids_and_words_match_an_exhaustive_search` is
  the strongest available correctness check - confirming the
  backtracking search never misses a valid path and never allows
  a path to reuse its own cells, verified against literally trying
  every possible path.
- `test_a_word_that_would_require_reusing_a_cell` specifically
  tests the "no cell reused within one word" rule, which is what
  makes this a genuinely different (harder) problem than simple
  substring matching on the flattened grid.

## Known limitations

- Only a single occurrence of the word is searched for (the first
  one found); there's no enumeration of every possible path for
  words that can be traced multiple ways.
- The grid must be non-ragged (every row the same length);
  `WordSearchError` is raised otherwise.
