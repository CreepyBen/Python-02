def input_temperature(temp_str: str) -> int:
    temp = int(temp_str)
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")
    elif temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    else:
        return temp


def test_temperature() -> None:
    print("=== Garden Temperature ===\n")
    print("Input data is '25'")
    try:
        temp = input_temperature("25")
        print(f"Temperature is now {temp}°C")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    print("\nInput data is 'abc'")
    try:
        temp = input_temperature("abc")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    print("\nInput data is '100'")
    try:
        temp = input_temperature("100")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    print("\nInput data is '-50'")
    try:
        temp = input_temperature("-50")
    except ValueError as error:
        print(f"Caught input_temperature error: {error}\n")

    print("All tests completed - program didn't crash!")


test_temperature()
