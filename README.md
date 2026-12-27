# 📐 The doorman who knew geometry

Remember that formula from school, the one with the square root and the triangle? It got a job. It now works the door at a very small nightclub, recognizing faces.

This is the code for the article "Distância euclidiana: o triângulo que virou porteiro", published in Portuguese on the blog psilva1982.dev. A neural network turns each face into 128 numbers, and plain Euclidean distance decides who gets in.

Built with Python 3.13, dlib 20 and a pre-trained model. Python 3.11 or newer should do.

## 🚀 Open the door

You need [uv](https://docs.astral.sh/uv/). The first install downloads about 100 MB, because that's where the neural network comes from.

```bash
git clone https://github.com/psilva1982/blog_article_python_face_distance
cd blog_article_python_face_distance
uv sync
```

Drop a few photos in a `photos/` folder, one face per photo, and ask if two of them are the same person:

```bash
uv run doorman compare photos/me.jpg photos/me_on_a_bad_day.jpg
```

## 🎟️ Run the guest list

```bash
uv run doorman enroll ana photos/ana.jpg     # put Ana on the list
uv run doorman enter ana photos/selfie.jpg   # "I'm Ana, let me in"
uv run doorman guess photos/stranger.jpg     # "who is this?"
```

The list lives in `guests.json`. No photos in there, only numbers.

## 🧪 Check that the math still works

```bash
uv run pytest
```

The tests cover the distance and the guest list. No faces were harmed, or used.

## 🗂️ Who does what

| File | Role |
|---|---|
| `src/doorman/euclid.py` | The formula from school, in one line |
| `src/doorman/faces.py` | Finds the face, straightens it, turns it into 128 numbers |
| `src/doorman/guest_list.py` | Remembers people and decides who gets in |
| `src/doorman/__main__.py` | The commands |

## 📦 A word about the packages

`dlib-bin` is a community build of [dlib](http://dlib.net), used here so you don't have to compile C++ before breakfast. The official `dlib` package works too, if you have CMake and a compiler.

## ⚠️ Don't put this doorman on a real door

- He can't tell a face from a photo of a face. Show him a picture and he'll wave you in. 😬
- `guests.json` is not encrypted, and biometric data is sensitive. Only enroll people who agreed to it.
- The model makes more mistakes with children, and its accuracy varies between ethnic groups.
