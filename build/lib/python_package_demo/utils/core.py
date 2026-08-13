# src/python_package_demo/utils/core.py
import numpy as np

class SpinCalculator:
    """
    A tiny demo class pretending to compute something about spin correlation.

    Parameters
    ----------
    value : float
        Scaling factor used in the computation.

    Methods
    -------
    compute(x)
        Compute a fake spin correlation value.
    """

    def __init__(self, value=1.0):
        self.value = value

    def compute(self, x):
        """
        Fake computation using numpy.

        Parameters
        ----------
        x : array-like
            Input array.

        Returns
        -------
        np.ndarray
            Computed cosine values.
        """
        import numpy as np
        x = np.array(x)
        return np.cos(self.value * x)

