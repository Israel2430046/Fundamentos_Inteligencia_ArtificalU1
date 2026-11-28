from sklearn.datasets import load_iris
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

iris = load_iris()
x, prueba, y, esperado = train_test_split(iris.data, iris.target, test_size=0.3,
                                          stratify=iris.target, random_state=12)
for nombre, modelo in [("Árbol", DecisionTreeClassifier(max_depth=3, random_state=12)),
                       ("Bosque", RandomForestClassifier(n_estimators=100, random_state=12))]:
    modelo.fit(x, y)
    pred = modelo.predict(prueba)
    print(f"{nombre}: {sum(pred == esperado)}/{len(esperado)}")
    print(confusion_matrix(esperado, pred))
