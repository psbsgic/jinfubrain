from jinfubrain.classification import KNNLearner as KNNClassification
from jinfubrain.modelling import SklFitter
from jinfubrain.regression import KNNRegressionLearner

__all__ = ['KNNLearner']


class KNNLearner(SklFitter):
    __fits__ = {'classification': KNNClassification,
                'regression': KNNRegressionLearner}
