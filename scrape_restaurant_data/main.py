import pandas as pd
import tensorflow as tf
from sklearn.model_selection import train_test_split



# csv_path = "./csv/reviews.csv"
# df = pd.read_csv(csv_path)

# print(df.head())

# def label_from_rating(rating):
#     if rating in [1, 2]:
#         return 0   # негатив
#     elif rating == 5:
#         return 1   # позитив
#     else:
#         return None  # нейтральні або непотрібні


# df['label'] = df['rating'].apply(label_from_rating)

# df = df.dropna(subset=['label']).reset_index(drop=True)
# df['label'] = df['label'].astype(int)

# print(df.head())
# print(df['label'].value_counts())

# # зберігаємо оновлений датасет
# df.to_csv('./csv/reviews_labeled.csv', index=False, encoding='utf-8-sig')


csv_path = "./csv/reviews_labeled.csv"
df = pd.read_csv(csv_path)
print(df.head())



x = df['review'].astype(str).to_numpy()
y = df['label'].astype(int).to_numpy()


x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2, shuffle=True, random_state=42)


tf.random.set_seed(42)

text_vectorizer = tf.keras.layers.TextVectorization(
    output_mode='int',                # перетворюємо в цілочислові токени
    output_sequence_length=200)

text_vectorizer.adapt(df.review)

embeddings = tf.keras.layers.Embedding(input_dim=len(text_vectorizer.get_vocabulary()),
                                       output_dim=128)


inputs = tf.keras.layers.Input(shape=(1,), dtype=tf.string)
x = text_vectorizer(inputs)
x = embeddings(x)
x = tf.keras.layers.LSTM(64)(x)
outputs = tf.keras.layers.Dense(1, activation="sigmoid")(x)


model = tf.keras.Model(inputs, outputs)

model.compile(loss=tf.keras.losses.binary_crossentropy,
              optimizer=tf.keras.optimizers.Adam(),
              metrics=['accuracy'])

history = model.fit(x_train, y_train,
                    epochs=15,
                    validation_data=(x_test, y_test))
# model.save_weights('mode.weights.h5')

model.save('model_full.keras')

# history = history.history

# # import matplotlib.pyplot as plt

# # reviews = []


# # plt.plot(range(15), history['loss'])
# # plt.plot(range(15), history['accuracy'])
# # plt.savefig('some.png')