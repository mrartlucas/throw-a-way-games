"""Shared semantic dart tracking for Throw A Way Games.

This module converts raw Dartsnut hit + active-dart observations into semantic
one-placement/one-throw events. It is intentionally game-agnostic.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class DartSample:
    dart_index: int
    x: int
    y: int


class SemanticDartTracker:
    """Track active coordinates so retained darts cannot repeatedly score."""

    def __init__(self) -> None:
        self._baseline: dict[int, tuple[int, int]] | None = None

    def baseline(self, active: tuple[DartSample, ...]) -> None:
        """Record current physical placements without emitting throws."""
        self._baseline = {dart.dart_index: (dart.x, dart.y) for dart in active}

    def observe(
        self,
        raw_hits: tuple[DartSample, ...],
        active: tuple[DartSample, ...],
    ) -> tuple[DartSample, ...]:
        """Return fresh semantic throws for one polling step.

        Raw hit evidence wins when present. If the platform blocks/omits that
        transition but an active dart index moved to a new coordinate, the changed
        active coordinate is emitted instead. Identical retained coordinates are
        ignored. Removal naturally drops an index from the next baseline.
        """
        current = {dart.dart_index: (dart.x, dart.y) for dart in active}

        if self._baseline is None:
            self._baseline = current
            return ()

        semantic: dict[int, DartSample] = {
            hit.dart_index: hit for hit in raw_hits
        }

        for dart in active:
            if self._baseline.get(dart.dart_index) != (dart.x, dart.y):
                semantic.setdefault(dart.dart_index, dart)

        self._baseline = current

        # Preserve normal hit coordinates that disappeared before active polling,
        # preventing a delayed identical active observation from double-emitting.
        for hit in raw_hits:
            if hit.dart_index not in current:
                self._baseline[hit.dart_index] = (hit.x, hit.y)

        return tuple(semantic[index] for index in sorted(semantic))
