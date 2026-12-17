import sys
import warnings
import jinfubrain.widgets.report

warnings.warn(
    f"'{__name__}' is deprecated and will be removed in the future.\n"
    "The contents of this package were moved to 'jinfubrain.widgets.report'. "
    "Please update the imports accordingly.",
    FutureWarning, stacklevel=2
)
sys.modules[__name__] = jinfubrain.widgets.report
