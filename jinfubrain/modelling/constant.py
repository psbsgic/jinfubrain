from jinfubrain.classification import MajorityLearner
from jinfubrain.modelling import Fitter
from jinfubrain.regression import MeanLearner

__all__ = ['ConstantLearner']


class ConstantLearner(Fitter):
    __fits__ = {'classification': MajorityLearner, 'regression': MeanLearner}
