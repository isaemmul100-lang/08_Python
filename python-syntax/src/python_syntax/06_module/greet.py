def hello(name):
    return f"안녕하세요, {name}"

print(f"greet 모듈의 __name__: {__name__}")

if __name__ == "__main__":
    print(hello("직접 실행"))
