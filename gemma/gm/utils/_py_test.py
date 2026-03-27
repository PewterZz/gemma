# Copyright 2026 DeepMind Technologies Limited.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import dataclasses
import pytest
from gemma.gm.utils._py import FrozenDataclass


@dataclasses.dataclass
class _Point(FrozenDataclass):
  x: int
  y: int


def test_construction():
  p = _Point(x=1, y=2)
  assert p.x == 1
  assert p.y == 2


def test_frozen_setattr_raises():
  p = _Point(x=1, y=2)
  with pytest.raises(dataclasses.FrozenInstanceError):
    p.x = 99


def test_frozen_delattr_raises():
  p = _Point(x=1, y=2)
  with pytest.raises(dataclasses.FrozenInstanceError):
    del p.x


def test_equality():
  assert _Point(1, 2) == _Point(1, 2)
  assert _Point(1, 2) != _Point(1, 3)


def test_hashable():
  s = {_Point(1, 2), _Point(1, 2), _Point(3, 4)}
  assert len(s) == 2
