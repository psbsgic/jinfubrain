from jinfubrain.base import SklModel
from jinfubrain.ensembles import (
    SklAdaBoostClassificationLearner, SklAdaBoostRegressionLearner
)
from jinfubrain.modelling import SklFitter

__all__ = ['SklAdaBoostLearner']


class SklAdaBoostLearner(SklFitter):
    __fits__ = {'classification': SklAdaBoostClassificationLearner,
                'regression': SklAdaBoostRegressionLearner}

    __returns__ = SklModel
