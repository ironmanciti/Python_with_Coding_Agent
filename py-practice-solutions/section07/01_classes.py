# 실습 7-1. 클래스와 상속 (수업 1)
# 빈칸(___)을 채우고 저장한 뒤, AI 코딩 도구에 /check 7-1 를 입력합니다.


# 1. 클래스와 인스턴스: 클래스는 설계도이고, 인스턴스는 그 설계도로 만든 객체입니다
class Dog:                    # 빈칸 1: 클래스를 정의하는 키워드
    def __init__(self, name: str, age: int) -> None:  # 빈칸 2: 인스턴스를 만들 때 자동으로 호출되는 메서드
        self.name = name      # 속성: 인스턴스에 저장하는 데이터입니다
        self.age = age        # 빈칸 3: 메서드를 호출한 인스턴스를 가리키는 이름

    def bark(self) -> str:    # 메서드: 클래스 안의 함수입니다
        return f"{self.name}: 멍멍"  # 빈칸 4: 인스턴스에 저장된 name 속성


dog = Dog("Choco", 3)         # 빈칸 5: 인스턴스를 만들 클래스의 이름
print(dog.name, dog.age)
print(dog.bark())             # 빈칸 6: "멍멍"을 돌려주는 메서드의 이름


# 2. __init__ 과 self: 속성은 인스턴스마다 따로 저장됩니다
class Counter:
    def __init__(self, start: int = 0) -> None:
        self.count = start    # 빈칸 7: 시작 값을 받은 매개변수

    def increase(self) -> None:
        self.count += 1       # 빈칸 8: 1을 더할 인스턴스의 속성


a = Counter()
b = Counter(10)
a.increase()                  # 빈칸 9: count 를 0에서 1로 늘릴 인스턴스
print(a.count, b.count)       # a 만 바뀌고 b 는 그대로입니다


# 3. 상속: 부모 클래스의 속성과 메서드를 물려받습니다
class Animal:
    def __init__(self, name: str) -> None:
        self.name = name

    def speak(self) -> str:
        return f"{self.name}이(가) 소리를 냅니다"


# 위의 Dog 를 Animal 을 상속하는 클래스로 다시 정의합니다
class Dog(Animal):            # 빈칸 10: 물려받을 부모 클래스
    def speak(self) -> str:   # 빈칸 11: 부모의 메서드를 재정의하려면 같은 이름을 씁니다
        return f"{self.name}: 멍멍"


print(Animal("Tom").speak())
print(Dog("Choco").speak())   # Dog 에는 __init__ 이 없지만 물려받아 name 이 있습니다


# 4. super(): 부모 클래스의 메서드를 호출합니다
class Puppy(Dog):
    def __init__(self, name: str, months: int) -> None:
        super().__init__(name)  # 빈칸 12: 부모 클래스의 메서드를 호출할 때 쓰는 함수
        self.months = months  # 위의 줄을 빠뜨리면 name 속성이 만들어지지 않습니다


puppy = Puppy("Bori", 4)
print(puppy.name, puppy.months)
print(puppy.speak())
print(isinstance(puppy, Animal))  # 빈칸 13: 어떤 클래스의 인스턴스인지 확인하는 함수

""" 기대 출력
Choco 3  <- 빈칸 1, 2, 3, 5
Choco: 멍멍  <- 빈칸 4, 6
1 10  <- 빈칸 7, 8, 9
Tom이(가) 소리를 냅니다
Choco: 멍멍  <- 빈칸 10, 11
Bori 4  <- 빈칸 12
Bori: 멍멍
True  <- 빈칸 13
"""
