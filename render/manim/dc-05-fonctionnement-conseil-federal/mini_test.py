"""Éléments dessinés des miniatures de test (épisode 05), sur fond transparent : la conseillère mise en minorité, la feuille de décision."""
from briques import *


def _fige(m):
    m.clear_updaters()
    for s in m.get_family(): s.clear_updaters()
    return m


class Contre(Scene):
    def construct(self):
        self.add(_fige(membre(5, 4.6, "decide")).move_to(ORIGIN))


class Feuille(Scene):
    def construct(self):
        self.add(_fige(decision("Conseil fédéral", True, "DÉCISION", 2.6)).move_to(ORIGIN))
