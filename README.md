# Smart Autocomplete & Word Search Engine 🔍

A smart and interactive word searching application built using **Python, Flask, and the Trie Data Structure**. The application provides real-time word suggestions, efficient prefix-based searching, and a simple, user-friendly interface.

## 🚀 Project Overview

SmartWordSearch is designed to make word searching faster and more convenient using the Trie (Prefix Tree) data structure.

As users type a word, the application provides matching suggestions based on the entered prefix. Users can also search for complete words, view recent searches, and add new words to the system.

The project also includes a desktop application interface using PyWebView.

## ✨ Features

- **Smart Autocomplete:** Get word suggestions while typing.
- **Trie-Based Searching:** Uses the Trie data structure for efficient prefix searching.
- **Word Search:** Check whether a word exists in the dictionary.
- **Add New Words:** Add new words to the application.
- **Recent Search History:** Keep track of recently searched words during the session.
- **Interactive Interface:** Simple and user-friendly web interface.
- **Desktop Application:** Launch the application in a standalone desktop window using PyWebView.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Flask | Backend framework |
| Trie Data Structure | Prefix-based word searching |
| HTML | Web page structure |
| CSS | Interface styling |
| JavaScript | Interactive functionality |
| PyWebView | Desktop application interface |
| PyInstaller | Executable generation |

## 📂 Project Structure

```text
SmartWordSearch/
│
├── app.py
├── trie.py
├── desktop_app.py
├── SmartWordSearch.spec
│
├── templates/
│   └── index.html
│
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/prachisarin007/SmartWordSearch.git
```

### 2. Open the project folder

```bash
cd SmartWordSearch
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install flask pywebview pyinstaller
```

### 6. Run the web application

```bash
python app.py
```

Open the local address displayed by Flask in your browser.

### 7. Run the desktop application

```bash
python desktop_app.py
```

## 🧠 Data Structure Used: Trie

The project uses a Trie (Prefix Tree), a tree-based data structure used to store and retrieve words efficiently.

Each node represents a character, and words sharing common prefixes share the same path in the tree.

**Main operations:**

- Insertion of words
- Prefix searching
- Retrieving matching suggestions

## 🔮 Future Enhancements

- Add a larger word dictionary.
- Improve search performance.
- Add persistent search history.
- Support multiple languages.
- Enhance the user interface.

## 👩‍💻 Developer

**Prachi Sarin**

B.Tech – Computer Science and Engineering (AI & ML)

## 🔗 GitHub Repository

[SmartWordSearch – View Source Code](https://github.com/prachisarin007/SmartWordSearch)

---

⭐ If you find this project interesting, consider giving the repository a star!
