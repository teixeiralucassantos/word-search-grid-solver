"""Word search in a letter grid, built from scratch via
backtracking: finds whether a given word can be traced through a
2D grid of letters, moving to an unvisited, 4-directionally
adjacent cell at each step (no reusing the same cell twice within
one word, and no diagonal moves)."""

from __future__ import annotations

__all__ = ["word_exists", "find_word_path", "WordSearchError"]

_DIRECTIONS = [(-1, 0), (1, 0), (0, -1), (0, 1)]


class WordSearchError(ValueError):
    pass


def _validate(grid: list[list[str]]) -> None:
    if not grid or not grid[0]:
        return
    width = len(grid[0])
    if any(len(row) != width for row in grid):
        raise WordSearchError("all rows must have the same length")


def find_word_path(grid: list[list[str]], word: str) -> list[tuple[int, int]] | None:
    """Returns a list of (row, col) cells tracing `word` through
    `grid`, or None if no such path exists.

    The search tries every cell matching `word[0]` as a starting
    point, then backtracks one letter at a time: at each step,
    only a neighbor matching the next required letter and not
    already used earlier in *this same path* is tried. Marking a
    cell as used only for the duration of the current path (and
    un-marking it on backtrack) is what correctly allows the same
    letter to be reused by *different* paths, or earlier on in a
    path that eventually dead-ends and must try another route,
    while still forbidding a single successful path from looping
    back over its own cells.
    """
    _validate(grid)
    if not word:
        return []
    if not grid or not grid[0]:
        return None

    rows, cols = len(grid), len(grid[0])
    visited: set[tuple[int, int]] = set()
    path: list[tuple[int, int]] = []

    def backtrack(r: int, c: int, index: int) -> bool:
        if grid[r][c] != word[index]:
            return False

        visited.add((r, c))
        path.append((r, c))

        if index == len(word) - 1:
            return True

        for dr, dc in _DIRECTIONS:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if backtrack(nr, nc, index + 1):
                    return True

        visited.remove((r, c))
        path.pop()
        return False

    for r in range(rows):
        for c in range(cols):
            if backtrack(r, c, 0):
                return list(path)

    return None


def word_exists(grid: list[list[str]], word: str) -> bool:
    """Whether `word` can be traced through `grid` at all."""
    return find_word_path(grid, word) is not None
