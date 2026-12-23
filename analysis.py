import pandas as pd

file_path = r"D:\Сеча\Нейросетки\Мое задание\data\rosstat_data.xlsx"

# Загрузка таблиц
doctors = pd.read_excel(file_path, sheet_name="Врачи")
diseases = pd.read_excel(file_path, sheet_name="Заболеваемость")
life = pd.read_excel(file_path, sheet_name="Продолжительность жизни")


# Функция очистки таблиц
def clean_table(df):
    # Приводим названия столбцов к текстовому формату
    df.columns = df.columns.astype(str).str.strip()

    # Удаляем лишние пробелы в названиях регионов
    df["Регион"] = df["Регион"].str.strip()

    # Преобразуем значения в числа
    for column in df.columns:
        if column != "Регион":
            df[column] = pd.to_numeric(
                df[column].astype(str).str.replace(",", "."),
                errors="coerce"
            )

    return df


# Очистка всех трех таблиц
doctors = clean_table(doctors)
diseases = clean_table(diseases)
life = clean_table(life)

# Проверка результатов
for name, df in [
    ("Врачи", doctors),
    ("Заболеваемость", diseases),
    ("Продолжительность жизни", life)
]:
    print("\nТаблица:", name)
    print(df.dtypes)
    print("Пропущенные значения:")
    print(df.isna().sum())
    print("Повторяющиеся регионы:", df["Регион"].duplicated().sum())

# Преобразование таблиц в длинный формат
doctors_long = doctors.melt(
    id_vars="Регион",
    var_name="Год",
    value_name="Врачи"
)

diseases_long = diseases.melt(
    id_vars="Регион",
    var_name="Год",
    value_name="Заболеваемость"
)

life_long = life.melt(
    id_vars="Регион",
    var_name="Год",
    value_name="Продолжительность жизни"
)

# Объединение таблиц
dataset = doctors_long.merge(
    diseases_long,
    on=["Регион", "Год"],
    how="outer",
    validate="one_to_one"
)

dataset = dataset.merge(
    life_long,
    on=["Регион", "Год"],
    how="outer",
    validate="one_to_one"
)

# Преобразование года в целое число
dataset["Год"] = dataset["Год"].astype(int)

# Сортировка данных
dataset = dataset.sort_values(
    ["Регион", "Год"]
).reset_index(drop=True)

# Проверка итогового датасета
print("\nИТОГОВЫЙ ДАТАСЕТ")
print(dataset.head(12).to_string(index=False))

print("\nРазмер датасета:", dataset.shape)

print("\nПропущенные значения:")
print(dataset.isna().sum())

print("\nКоличество регионов:")
print(dataset["Регион"].nunique())

dataset.to_excel(
    r"D:\Сеча\Нейросетки\Мое задание\results\dataset.xlsx",
    index=False
)

print("\nДатасет успешно сохранен!")
