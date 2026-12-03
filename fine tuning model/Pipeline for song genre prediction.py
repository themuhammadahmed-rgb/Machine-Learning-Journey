# Import modules
from sklearn.imputer import SimpleImputer
from sklearn.neighbors import KNeighborsClassifier

# Instantiate an imputer
imputer = SimpleImputer()

# Instantiate a knn model
knn = KNeighborsClassifier|()

# Build steps for the pipeline
steps = [("imputation", imputer), 
         ("knn", knn)]