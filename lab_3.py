from copy import deepcopy
from dataclasses import FrozenInstanceError, dataclass
from enum import Enum
from typing import Callable, Generic, Optional, TypeVar, Union

# T - тип значения при успехе, E - тип ошибки (для result)
T = TypeVar("T")
E = TypeVar("E")


# ---------- уровень 1: тип-сумма LoadState ----------
class LoadState(Enum):
    LOADING = 1
    SUCCESS = 2
    ERROR = 3


# ---------- уровень 2: тип-произведение User ----------
@dataclass(frozen=True)
class User:
    name: str
    age: int
    email: str


# ---------- уровень 3: тип-сумма Result[T, E] ----------
@dataclass(frozen=True)
class Success(Generic[T]):
    value: T


@dataclass(frozen=True)
class Failure(Generic[E]):
    error: E


Result = Union[Success[T], Failure[E]]


# ---------- константы ----------
USERS = (
    User("Анна", 25, "anna@example.com"),
    User("Борис", 31, "boris@example.com"),
    User("Вера", 19, "vera@example.com"),
)
EMPTY_USERS: tuple[User, ...] = ()
EMPTY_LIST_ERROR = "Список пользователей пуст"


# возвращает Success со списком пользователей или Failure, если пользователей нет
def load_users_from(users: tuple[User, ...]) -> Result[list[User], str]:
    if not users:
        return Failure(EMPTY_LIST_ERROR)
    return Success(list(users))


# загрузка из константы USERS (по условию функция без параметров)
def load_users() -> Result[list[User], str]:
    return load_users_from(USERS)


# превращает результат загрузки в состояние UI: None = ещё грузится
def to_state(result: Optional[Result[list[User], str]]) -> LoadState:
    if result is None:
        return LoadState.LOADING
    if isinstance(result, Success):
        return LoadState.SUCCESS
    return LoadState.ERROR


# ---------- вспомогательные функции для проверок ----------
# вызывает func с аргументом arg (результат не нужен) и возвращает arg
def call_and_return_arg(func: Callable, arg):
    func(arg)
    return arg


# True, если func не изменила arg: копия до вызова равна arg после вызова
def stays_unchanged(func: Callable, arg) -> bool:
    return deepcopy(arg) == call_and_return_arg(func, arg)


# True, если попытка изменить поле объекта вызывает ошибку (объект неизменяемый)
def is_frozen(user: User) -> bool:
    try:
        setattr(user, "age", 0)
    except FrozenInstanceError:
        return True
    return False


# ---------- проверка чистоты ----------
def check_purity() -> None:
    # функции не меняют входные данные
    assert stays_unchanged(load_users_from, USERS)
    assert stays_unchanged(load_users_from, EMPTY_USERS)
    assert stays_unchanged(to_state, load_users())

    # одинаковый вход -> одинаковый выход (детерминированность)
    assert load_users() == load_users()
    assert load_users_from(EMPTY_USERS) == load_users_from(EMPTY_USERS)
    assert to_state(load_users()) == to_state(load_users())


# ---------- main ----------
def main() -> None:
    print("Состояние до загрузки:", to_state(None))
    print("Результат загрузки:", load_users())
    print("Состояние после загрузки:", to_state(load_users()))
    print("Загрузка пустого списка:", load_users_from(EMPTY_USERS))
    print("Состояние при ошибке:", to_state(load_users_from(EMPTY_USERS)))

    # уровень 1
    assert len(LoadState) == 3                       # три варианта
    assert to_state(None) == LoadState.LOADING

    # уровень 2
    assert is_frozen(USERS[0])                       # поля менять нельзя
    assert USERS[0] == User("Анна", 25, "anna@example.com")

    # уровень 3
    assert isinstance(load_users(), Success)
    assert load_users() == Success(list(USERS))
    assert load_users_from(EMPTY_USERS) == Failure(EMPTY_LIST_ERROR)
    assert to_state(load_users()) == LoadState.SUCCESS
    assert to_state(load_users_from(EMPTY_USERS)) == LoadState.ERROR

    check_purity() # проверки

    print("Все тесты пройдены ✅")


if __name__ == "__main__":
    main()