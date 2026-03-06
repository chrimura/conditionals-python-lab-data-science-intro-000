import unittest2 as unittest
from ipynb.fs.full.index import *

# ---------------------------------------------------------------------------
# Local fixture data – mirrors the notebook but is self-contained so tests
# remain stable if the notebook's data cells change.
# ---------------------------------------------------------------------------

_fork_fig = {
    'name': 'Fork & Fig',
    'is_closed': False,
    'rating': 4.5,
    'price': '$$',
}

_frontier_restaurant = {
    'name': 'Frontier Restaurant',
    'is_closed': True,
    'rating': 4.0,
    'price': '$',
}

# A third restaurant used for tie-breaking and multi-item list tests.
_taco_stand = {
    'name': 'Taco Stand',
    'is_closed': False,
    'rating': 4.5,   # same rating as fork_fig
    'price': '$$',   # same price as fork_fig
}

# A fourth restaurant that is cheaper than all others.
_diner = {
    'name': 'Diner',
    'is_closed': False,
    'rating': 3.5,
    'price': '$',
}


class TestBetterRestaurant(unittest.TestCase):
    """Tests for better_restaurant()."""

    # ------------------------------------------------------------------
    # Existing coverage (argument-order independence)
    # ------------------------------------------------------------------

    def test_returns_higher_rated_when_first(self):
        """Returns the higher-rated restaurant when it is passed first."""
        self.assertEqual(better_restaurant(fork_fig, frontier_restaurant), fork_fig)

    def test_returns_higher_rated_when_second(self):
        """Returns the higher-rated restaurant when it is passed second."""
        self.assertEqual(better_restaurant(frontier_restaurant, fork_fig), fork_fig)

    # ------------------------------------------------------------------
    # NEW: tie-breaking behaviour
    # ------------------------------------------------------------------

    def test_returns_a_restaurant_on_equal_ratings(self):
        """When both restaurants share the same rating the function must still
        return one of them (not None, not crash)."""
        result = better_restaurant(_fork_fig, _taco_stand)
        self.assertIn(result, [_fork_fig, _taco_stand],
                      "Expected one of the two restaurants to be returned on a tie")

    def test_equal_ratings_returns_dict(self):
        """Return value is always a dict (not None or some other type)."""
        result = better_restaurant(_fork_fig, _taco_stand)
        self.assertIsInstance(result, dict)

    # ------------------------------------------------------------------
    # NEW: return-type safety
    # ------------------------------------------------------------------

    def test_return_value_is_a_dict(self):
        """better_restaurant() should always return a dictionary."""
        result = better_restaurant(fork_fig, frontier_restaurant)
        self.assertIsInstance(result, dict)

    # ------------------------------------------------------------------
    # NEW: local-fixture variant (notebook-independent)
    # ------------------------------------------------------------------

    def test_with_local_fixtures(self):
        """Smoke-test using self-contained fixture data."""
        self.assertEqual(better_restaurant(_frontier_restaurant, _fork_fig), _fork_fig)
        self.assertEqual(better_restaurant(_fork_fig, _frontier_restaurant), _fork_fig)


class TestCheaperRestaurant(unittest.TestCase):
    """Tests for cheaper_restaurant()."""

    # ------------------------------------------------------------------
    # Existing coverage (argument-order independence)
    # ------------------------------------------------------------------

    def test_returns_cheaper_when_first(self):
        self.assertEqual(cheaper_restaurant(frontier_restaurant, fork_fig), frontier_restaurant)

    def test_returns_cheaper_when_second(self):
        self.assertEqual(cheaper_restaurant(fork_fig, frontier_restaurant), frontier_restaurant)

    # ------------------------------------------------------------------
    # NEW: tie-breaking behaviour
    # ------------------------------------------------------------------

    def test_returns_a_restaurant_on_equal_price(self):
        """When both restaurants have the same price the function must still
        return one of them (not None, not crash)."""
        result = cheaper_restaurant(_fork_fig, _taco_stand)
        self.assertIn(result, [_fork_fig, _taco_stand],
                      "Expected one of the two restaurants to be returned on a tie")

    def test_equal_price_returns_dict(self):
        """Return value is always a dict on a price tie."""
        result = cheaper_restaurant(_fork_fig, _taco_stand)
        self.assertIsInstance(result, dict)

    # ------------------------------------------------------------------
    # NEW: three-tier price comparison
    # ------------------------------------------------------------------

    def test_single_dollar_cheaper_than_triple_dollar(self):
        """'$' < '$$$' regardless of argument order."""
        expensive = {'name': 'Fancy', 'is_closed': False, 'rating': 4.0, 'price': '$$$'}
        cheap = {'name': 'Cheap', 'is_closed': False, 'rating': 4.0, 'price': '$'}
        self.assertEqual(cheaper_restaurant(expensive, cheap), cheap)
        self.assertEqual(cheaper_restaurant(cheap, expensive), cheap)

    # ------------------------------------------------------------------
    # NEW: return-type safety
    # ------------------------------------------------------------------

    def test_return_value_is_a_dict(self):
        """cheaper_restaurant() should always return a dictionary."""
        result = cheaper_restaurant(fork_fig, frontier_restaurant)
        self.assertIsInstance(result, dict)

    # ------------------------------------------------------------------
    # NEW: local-fixture variant
    # ------------------------------------------------------------------

    def test_with_local_fixtures(self):
        self.assertEqual(cheaper_restaurant(_fork_fig, _frontier_restaurant), _frontier_restaurant)
        self.assertEqual(cheaper_restaurant(_frontier_restaurant, _fork_fig), _frontier_restaurant)


class TestOpenRestaurants(unittest.TestCase):
    """Tests for open_restaurants()."""

    # ------------------------------------------------------------------
    # Existing coverage (mixed list)
    # ------------------------------------------------------------------

    def test_filters_closed_restaurants(self):
        """Returns only the open restaurant from a mixed list."""
        # Use assertCountEqual (Python 3) / assertItemsEqual (Python 2 via unittest2)
        self.assertCountEqual(open_restaurants([fork_fig, frontier_restaurant]), [fork_fig])

    # ------------------------------------------------------------------
    # NEW: empty input
    # ------------------------------------------------------------------

    def test_empty_list_returns_empty_list(self):
        """An empty input list should produce an empty output list."""
        self.assertEqual(open_restaurants([]), [])

    # ------------------------------------------------------------------
    # NEW: all closed
    # ------------------------------------------------------------------

    def test_all_closed_returns_empty_list(self):
        """When every restaurant is closed the result should be empty."""
        self.assertEqual(open_restaurants([_frontier_restaurant]), [])

    def test_multiple_closed_returns_empty_list(self):
        closed1 = {'name': 'A', 'is_closed': True, 'rating': 4.0, 'price': '$'}
        closed2 = {'name': 'B', 'is_closed': True, 'rating': 3.5, 'price': '$$'}
        self.assertEqual(open_restaurants([closed1, closed2]), [])

    # ------------------------------------------------------------------
    # NEW: all open
    # ------------------------------------------------------------------

    def test_all_open_returns_all(self):
        """When every restaurant is open they should all be returned."""
        result = open_restaurants([_fork_fig, _taco_stand, _diner])
        self.assertCountEqual(result, [_fork_fig, _taco_stand, _diner])

    # ------------------------------------------------------------------
    # NEW: single restaurant – open
    # ------------------------------------------------------------------

    def test_single_open_restaurant(self):
        result = open_restaurants([_fork_fig])
        self.assertEqual(result, [_fork_fig])

    # ------------------------------------------------------------------
    # NEW: single restaurant – closed
    # ------------------------------------------------------------------

    def test_single_closed_restaurant(self):
        result = open_restaurants([_frontier_restaurant])
        self.assertEqual(result, [])

    # ------------------------------------------------------------------
    # NEW: return type
    # ------------------------------------------------------------------

    def test_returns_a_list(self):
        """open_restaurants() should always return a list."""
        result = open_restaurants([fork_fig, frontier_restaurant])
        self.assertIsInstance(result, list)

    # ------------------------------------------------------------------
    # NEW: preserves open restaurants without mutation
    # ------------------------------------------------------------------

    def test_does_not_include_closed_restaurants(self):
        """No closed restaurant should ever appear in the output."""
        result = open_restaurants([fork_fig, frontier_restaurant])
        for r in result:
            self.assertFalse(r['is_closed'],
                             f"Closed restaurant '{r['name']}' appeared in results")

    # ------------------------------------------------------------------
    # NEW: larger mixed list
    # ------------------------------------------------------------------

    def test_larger_mixed_list(self):
        """Correctly filters a list with several open and closed restaurants."""
        closed1 = {'name': 'X', 'is_closed': True, 'rating': 4.2, 'price': '$'}
        closed2 = {'name': 'Y', 'is_closed': True, 'rating': 3.8, 'price': '$$'}
        open1 = {'name': 'P', 'is_closed': False, 'rating': 4.7, 'price': '$$$'}
        open2 = {'name': 'Q', 'is_closed': False, 'rating': 4.1, 'price': '$'}
        restaurants = [closed1, open1, closed2, open2]
        result = open_restaurants(restaurants)
        self.assertCountEqual(result, [open1, open2])
