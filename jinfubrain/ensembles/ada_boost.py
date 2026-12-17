import warnings

import sklearn.ensemble as skl_ensemble

from jinfubrain.base import SklLearner
from jinfubrain.classification.base_classification import (
    SklLearnerClassification, SklModelClassification
)
from jinfubrain.regression.base_regression import (
    SklLearnerRegression, SklModelRegression
)
from jinfubrain.util import jinfubrainDeprecationWarning


__all__ = ['SklAdaBoostClassificationLearner', 'SklAdaBoostRegressionLearner']


class SklAdaBoostClassifier(SklModelClassification):
    pass


class SklAdaBoostClassificationLearner(SklLearnerClassification):
    __wraps__ = skl_ensemble.AdaBoostClassifier
    __returns__ = SklAdaBoostClassifier
    supports_weights = True

    def __init__(self, estimator=None, n_estimators=50, learning_rate=1.,
                 algorithm='deprecated', random_state=None, preprocessors=None):
        if algorithm != "deprecated":
            warnings.warn(
                "`algorithm` is deprecated and has no effect (to be removed in 3.42).",
                jinfubrainDeprecationWarning, stacklevel=2)
        del algorithm
        from jinfubrain.modelling import Fitter
        # If fitter, get the appropriate Learner instance
        if isinstance(estimator, Fitter):
            estimator = estimator.get_learner(
                estimator.CLASSIFICATION)
        # If sklearn learner, get the underlying sklearn representation
        if isinstance(estimator, SklLearner):
            estimator = estimator.__wraps__(**estimator.params)
        super().__init__(preprocessors=preprocessors)
        self.params = vars()


class SklAdaBoostRegressor(SklModelRegression):
    pass


class SklAdaBoostRegressionLearner(SklLearnerRegression):
    __wraps__ = skl_ensemble.AdaBoostRegressor
    __returns__ = SklAdaBoostRegressor
    supports_weights = True

    def __init__(self, estimator=None, n_estimators=50, learning_rate=1.,
                 loss='linear', random_state=None, preprocessors=None):
        from jinfubrain.modelling import Fitter
        # If fitter, get the appropriate Learner instance
        if isinstance(estimator, Fitter):
            estimator = estimator.get_learner(
                estimator.REGRESSION)
        # If sklearn learner, get the underlying sklearn representation
        if isinstance(estimator, SklLearner):
            estimator = estimator.__wraps__(**estimator.params)
        super().__init__(preprocessors=preprocessors)
        self.params = vars()
