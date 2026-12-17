from jinfubrain.classification import SklTreeLearner
from jinfubrain.classification import TreeLearner as ClassificationTreeLearner
from jinfubrain.modelling import Fitter, SklFitter
from jinfubrain.regression import TreeLearner as RegressionTreeLearner
from jinfubrain.regression.tree import SklTreeRegressionLearner
from jinfubrain.tree import TreeModel

__all__ = ['SklTreeLearner', 'TreeLearner']


class SklTreeLearner(SklFitter):
    name = 'tree'

    __fits__ = {'classification': SklTreeLearner,
                'regression': SklTreeRegressionLearner}


class TreeLearner(Fitter):
    name = 'tree'

    __fits__ = {'classification': ClassificationTreeLearner,
                'regression': RegressionTreeLearner}

    __returns__ = TreeModel
