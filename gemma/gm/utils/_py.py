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

"""Python utils."""

import dataclasses


class FrozenDataclass:
  """Mixin to make a dataclass immutable and hashable.

  Python raises a `cannot inherit frozen dataclass from a non-frozen one` when
  trying to make a dataclass frozen. This mixin is a workaround to make a
  dataclass frozen and hashable.

  Attribute assignment and deletion are blocked after ``__init__`` completes.
  """

  def __init_subclass__(cls, **kwargs):
    super().__init_subclass__(**kwargs)
    # @dataclasses.dataclass sets __hash__ = None when it generates __eq__.
    # Restore our __hash__ when the decorator clobbers it.
    if cls.__dict__.get('__hash__') is None:
      cls.__hash__ = FrozenDataclass.__hash__

  def __post_init__(self):
    # Called by the dataclass-generated __init__ after all fields are set.
    object.__setattr__(self, '_frozen', True)

  def __setattr__(self, name, value):
    if getattr(self, '_frozen', False):
      raise dataclasses.FrozenInstanceError(
          'cannot assign to field ' + repr(name)
      )
    object.__setattr__(self, name, value)

  def __delattr__(self, name):
    raise dataclasses.FrozenInstanceError(
        'cannot delete field ' + repr(name)
    )

  def __eq__(self, other):
    if other.__class__ is self.__class__:
      return _get_comparable_fields(self) == _get_comparable_fields(other)
    return NotImplemented

  def __hash__(self):
    return hash(_get_comparable_fields(self))


def _get_comparable_fields(obj):
  """Get the fields that are comparable."""
  return tuple(
      getattr(obj, f.name) for f in dataclasses.fields(obj) if f.compare  # pytype: disable=wrong-arg-types
  )
