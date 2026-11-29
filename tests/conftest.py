import pytest

PENSON_LIKE = (
    "Era por los años de mil setecientos y tantos, cuando la ciudad dormía tranquila bajo el cielo "
    "de la colonia. Los vecinos, gente sencilla y devota, contaban que en la calle del Conde vivía "
    "un hombre extraño. ¿Quién era? Nadie lo sabía con certeza.\n\n"
    "Pero una noche, ¡qué noche aquella!, se oyeron gritos en la plaza; y el alcalde, que no era "
    "hombre de miedos, salió con su farol y su espada."
)

ESSAY_LIKE = (
    "La moral social es el conjunto de deberes que el hombre tiene para con la sociedad. Por tanto, "
    "no es posible concebir una sociedad sin educación, porque la educación forma la razón y la "
    "conciencia. Además, el deber se funda en la naturaleza humana.\n\n"
    "Sin embargo, la instrucción por sí sola no basta: es necesario que la escuela enseñe a pensar."
)


@pytest.fixture
def narrative() -> str:
    return PENSON_LIKE


@pytest.fixture
def essay() -> str:
    return ESSAY_LIKE
