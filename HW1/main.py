def split_seconds(total):
    if total < 0:
        raise ValueError("Кількість секунд не може бути від'ємною")
    return total // 60, total % 60


def main():
    total_seconds = int(input())
    minutes, seconds = split_seconds(total_seconds)
    print(f"{total_seconds} с = {minutes} хв {seconds} с")


if __name__ == "__main__":
    main()
