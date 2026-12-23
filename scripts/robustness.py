import pandas as pd
from scipy.stats import pearsonr, spearmanr

dataset = pd.read_excel(
    r"D:\Сеча\Нейросетки\Мое задание\results\dataset.xlsx"
)


# Функция поиска выбросов
def find_outliers(data, column):

    q1 = data[column].quantile(0.25)
    q3 = data[column].quantile(0.75)

    iqr = q3 - q1

    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr

    return (
        (data[column] < lower) |
        (data[column] > upper)
    )


# Анализ по годам
for year in sorted(dataset["Год"].unique()):

    for indicator in [
        "Заболеваемость",
        "Продолжительность жизни"
    ]:

        data = dataset[dataset["Год"] == year]

        data = data[
            ["Регион", "Врачи", indicator]
        ].dropna()

        if len(data) < 3:
            continue

        # Поиск выбросов по обоим показателям
        mask = (
            find_outliers(data, "Врачи") |
            find_outliers(data, indicator)
        )

        outliers = data[mask]
        filtered = data[~mask]

        print(f"\n===== {year}: Врачи — {indicator} =====")

        print("Количество наблюдений:", len(data))
        print("Количество выбросов:", len(outliers))

        print("\nРегионы с выбросами:")
        print(outliers.to_string(index=False))

        # Корреляция до исключения выбросов
        r_before, p_before = pearsonr(
            data["Врачи"], data[indicator]
        )

        # Корреляция после исключения выбросов
        r_after, p_after = pearsonr(
            filtered["Врачи"], filtered[indicator]
        )

        print(f"\nПирсон до: {r_before:.4f}")
        print(f"Пирсон после: {r_after:.4f}")

        difference = r_after - r_before

        print(f"Изменение корреляции: {difference:.4f}")
