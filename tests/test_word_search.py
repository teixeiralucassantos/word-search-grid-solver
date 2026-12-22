import random

import pytest

from word_search_grid_solver import WordSearchError, find_word_path, word_exists


def _brute_force_exists(grid, word):
    if not word:
        return True
    if not grid or not grid[0]:
        return False
    rows, cols = len(grid), len(grid[0])

    def explore(r, c, index, visited):
        if grid[r][c] != word[index]:
            return False
        if index == len(word) - 1:
            return True
        visited = visited | {(r, c)}
        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if explore(nr, nc, index + 1, visited):
                    return True
        return False

    return any(explore(r, c, 0, set()) for r in range(rows) for c in range(cols))


_GRID = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]]


class TestKnownExamples:
    def test_a_word_that_exists_via_a_zigzag_path(self):
        assert word_exists(_GRID, "ABCCED") is True

    def test_a_word_that_exists_along_a_single_column(self):
        assert word_exists(_GRID, "SEE") is True

    def test_a_word_that_would_require_reusing_a_cell(self):
        assert word_exists(_GRID, "ABCB") is False

    def test_an_empty_word_always_exists(self):
        assert word_exists(_GRID, "") is True

    def test_an_empty_grid_has_no_words(self):
        assert word_exists([], "A") is False


class TestFindWordPath:
    def test_the_returned_path_spells_the_word_with_no_repeated_cells(self):
        path = find_word_path(_GRID, "ABCCED")
        assert path is not None
        assert [_GRID[r][c] for r, c in path] == list("ABCCED")
        assert len(path) == len(set(path))

    def test_a_missing_word_returns_none(self):
        assert find_word_path(_GRID, "XYZ") is None


class TestGridValidation:
    def test_ragged_rows_are_rejected(self):
        with pytest.raises(WordSearchError):
            word_exists([["A", "B"], ["C"]], "A")


class TestRandomStressAgainstBruteForce:
    def test_many_random_grids_and_words_match_an_exhaustive_search(self):
        """The core correctness property: whether a word can be
        traced through the grid must match an exhaustive brute-
        force exploration that tries every starting cell and every
        branching path - confirming the backtracking search, which
        marks a cell used only for the duration of the current
        path, never misses a valid path and never allows one to
        reuse its own cells."""
        rng = random.Random(1)
        for _ in range(100):
            rows, cols = rng.randint(1, 4), rng.randint(1, 4)
            grid = [[rng.choice("AB") for _ in range(cols)] for _ in range(rows)]
            word = "".join(rng.choice("AB") for _ in range(rng.randint(1, 5)))
            expected = _brute_force_exists(grid, word)
            assert word_exists(grid, word) == expected
            if expected:
                path = find_word_path(grid, word)
                assert len(path) == len(word)
                assert len(set(path)) == len(path)
                assert [grid[r][c] for r, c in path] == list(word)
