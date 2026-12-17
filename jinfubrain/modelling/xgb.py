# pylint: disable=missing-docstring
from typing import Tuple

import numpy as np

from jinfubrain.base import XGBBase
from jinfubrain.classification import XGBClassifier, XGBRFClassifier
from jinfubrain.data import Variable, Table
from jinfubrain.modelling import SklFitter
from jinfubrain.preprocess.score import LearnerScorer
from jinfubrain.regression import XGBRegressor, XGBRFRegressor

__all__ = ["XGBLearner", "XGBRFLearner"]


class _FeatureScorerMixin(LearnerScorer):
    feature_type = Variable
    class_type = Variable

    def score(self, data: Table) -> Tuple[np.ndarray, Tuple[Variable]]:
        model: XGBBase = self.get_learner(data)(data)
        return model.skl_model.feature_importances_, model.domain.attributes


class XGBLearner(SklFitter, _FeatureScorerMixin):
    name = "Extreme Gradient Boosting (xgboost)"
    __fits__ = {"classification": XGBClassifier,
                "regression": XGBRegressor}


class XGBRFLearner(SklFitter, _FeatureScorerMixin):
    name = "Extreme Gradient Boosting Random Forest (xgboost)"
    __fits__ = {"classification": XGBRFClassifier,
                "regression": XGBRFRegressor}
