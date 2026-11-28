# Clasificación de especies de Iris

Utilicé las cuatro medidas de sépalo y pétalo del conjunto Iris para distinguir setosa, versicolor y virginica. Aparté 15 flores de cada especie para la prueba y entrené con las otras 105. Usé exactamente la misma partición para los dos modelos.

Con `python3 clasificar.py` (requiere scikit-learn) entrené un árbol de profundidad máxima 3 y un bosque de 100 árboles. Ambos acertaron en 44 de 45 flores (97.8 %). Leí las matrices por fila, con la especie real en el orden setosa, versicolor y virginica. Ambos clasificaron una versicolor como virginica. En esta partición, agregar árboles no mejoró la cantidad de aciertos.
