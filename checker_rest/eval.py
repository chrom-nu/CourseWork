import tensorflow as tf
import pandas as pd
import numpy as np
import ast

csv_path = "./csv/reviews_labeled.csv"
df = pd.read_csv(csv_path, encoding="utf-8")

def clean_text(x):
    """
    Приводимо до str, декодуємо byte-рядки, прибираємо некоректні символи.
    """
    # Якщо байти
    if isinstance(x, bytes):
        return x.decode("utf-8", errors="ignore")
    
    # Якщо рядок виду b'...'
    if isinstance(x, str) and x.startswith("b'") and x.endswith("'"):
        try:
            b = ast.literal_eval(x)
            if isinstance(b, bytes):
                return b.decode("utf-8", errors="ignore")
        except Exception:
            pass
    
    # Очищаємо пошкоджені символи
    return str(x).encode("utf-8", errors="ignore").decode("utf-8", errors="ignore")

df["review"] = df["review"].apply(clean_text)

# Перевірка
print(df["review"].head())

# Завантажуємо модель
model = tf.keras.models.load_model("model_full.keras")

# Формуємо X та Y
X = tf.constant(df["review"].tolist(), dtype=tf.string)
X = tf.reshape(X, (-1,1))  # важливо для Input(shape=(1,))

Y = tf.constant(df["label"].astype(np.int32).to_numpy())

loss, acc = model.evaluate(X[:], Y[:])
print(f"Loss: {loss:.4f}, Accuracy: {acc:.4f}")


print(model.predict(tf.constant(["Жахливо коробки промокли, хінкалі розвалились. Гроші на вітер!"])))

print(model.predict(tf.constant(["Доброго дня. Сьогодні нас обслуговувала офіціант Єва. Все дуже сподобалося."
])))

print(model.predict(tf.constant(["Комфортна атмосфера, приємне обслуговування. Замовлення приймала офіціантка Кіра"]) ) )