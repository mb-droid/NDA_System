tags: set[str] = {"python", "type", "type"}
print(tags)

# basics

a: str = "name"
b: int = 10
c: float = 3.2
d: bool = True

def sing_song(a: str, b: int, c: float, d: bool) -> int:
    
    if a and b and c and d:
        print(f"My name is {a} and I am {b} years old. ")
        print(f"I got an icecream for ${c}. It is {d}")
        return a
    else:
        return c

sing_song(a, b, c, d)


# collections: list, dict, set, tuple

list1: list[int] = [1, 2, 3, 4]
names: list[str] = ["bob", "tom", "rob"]

name_age: dict[str, int] = {"bob": 2, "tom": 3, "rob": 1}
pencils: dict[str, list] = {"bob": [1, 3], "tom": [4, 5], "rob": [1]}

days_i_work: set[str] = {"Mon", "Tues", "Wed"}

days_i_sleep: tuple[str] = {"Sun", "Mon"}





