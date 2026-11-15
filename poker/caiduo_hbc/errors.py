"""Failures of the sealed recipe. They abort the fit. They are not a new bar."""


class RecipeError(Exception):
    """The export, the gate, or the hardware check refused to continue."""
