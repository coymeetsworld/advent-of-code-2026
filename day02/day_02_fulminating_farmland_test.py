from day_02_fulminating_farmland import calculate_distance_unmodified_path, calculate_distance_modified_path
import pytest

def test_unmodified_path():
  distance = calculate_distance_unmodified_path('tests/part01_test01.txt')
  assert distance == 12
  distance = calculate_distance_unmodified_path('tests/part01_test02.txt')
  assert distance == 11
  distance = calculate_distance_unmodified_path('tests/part01_test03.txt')
  assert distance == 30
  distance = calculate_distance_unmodified_path('tests/part01_test04.txt')
  assert distance == 35

def test_modified_path():

  distance = calculate_distance_modified_path('tests/part02_test01.txt')
  assert distance == 33
  distance = calculate_distance_modified_path('tests/part02_test02.txt')
  assert distance == 55
  distance = calculate_distance_modified_path('tests/part02_test03.txt')
  assert distance == 103
