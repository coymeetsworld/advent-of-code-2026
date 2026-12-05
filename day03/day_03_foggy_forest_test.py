from day_03_foggy_forest import find_num_square_grids
import pytest


def test_find_num_square_grids():

  num_squares = find_num_square_grids('tests/one_square_map_01.txt')
  assert num_squares == 1
  num_squares = find_num_square_grids('tests/one_square_map_02.txt')
  assert num_squares == 1
  num_squares = find_num_square_grids('tests/one_square_map_03.txt')
  assert num_squares == 1
  num_squares = find_num_square_grids('tests/one_square_map_04.txt')
  assert num_squares == 1
  num_squares = find_num_square_grids('tests/two_square_map_01.txt')
  assert num_squares == 2
  num_squares = find_num_square_grids('tests/two_square_map_02.txt')
  assert num_squares == 2
  num_squares = find_num_square_grids('tests/two_square_map_03.txt')
  assert num_squares == 2
  num_squares = find_num_square_grids('tests/two_square_map_04.txt')
  assert num_squares == 2
  num_squares = find_num_square_grids('tests/five_square_map.txt')
  assert num_squares == 5
  num_squares = find_num_square_grids('tests/thirty_square_map.txt')
  assert num_squares == 30

